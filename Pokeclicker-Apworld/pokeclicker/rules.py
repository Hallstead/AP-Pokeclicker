from __future__ import annotations

import dataclasses
from collections.abc import Callable
from functools import cached_property
from typing import TYPE_CHECKING, ClassVar

from rule_builder.rules import Has, HasAll, HasGroup, HasGroupUnique, Rule, CanReachLocation, False_, True_

from worlds.AutoWorld import World
from BaseClasses import CollectionState
from NetUtils import JSONMessagePart

from .Helpers import is_category_enabled, is_option_enabled
from .misc_functions import functionify

if TYPE_CHECKING:
    from .world import PokeclickerWorld


@dataclasses.dataclass
class AttackRule(Rule["PokeclickerWorld"], game="Pokeclicker"):
    attack: int
    region: str = "Kanto"
    time: int = 30

    def _instantiate(self, world: "PokeclickerWorld") -> Rule.Resolved:
        key = (self.attack, self.region, self.time)
        if key in world.attack_rule_cache:
            return world.attack_rule_cache[key]

        if self.region not in world.attack_dependency_cache:
            dependencies = set()

            # All Pokemon and badges affect the attack calculation.
            for group in ("Pokemon", "Badges", f"{self.region} Pokemon"):
                dependencies.update(world.item_name_groups.get(group, ()))

            # Region unlocks affect the regional attack multiplier.
            dependencies.update([
                "Kanto", "Johto", "Hoenn", "Sinnoh",
                "Unova", "Kalos", "Alola", "Galar",
            ])

            # Click attack modifiers and clicker upgrades.
            dependencies.update([
                "Shiny-Charmer Code",
                "Rocky Helmet",
                "Black Flute",
                "X Click",
                "Enhanced Auto Clicker Script",
                "Progressive Auto Clicker Script",
                "Mystery Egg",
            ])
            world.attack_dependency_cache[self.region] = tuple(sorted(dependencies))

        resolved = self.Resolved(
            attack=self.attack,
            region=self.region,
            time=self.time,
            dependency_items=world.attack_dependency_cache[self.region],
            regional_attack_debuff=world.options.regional_attack_debuff.value,
            no_click_attack=world.options.no_click_attack.value,
            no_oak_items=world.options.no_oak_items.value,
            include_scripts_as_items=world.options.include_scripts_as_items.value,
            clicks_per_second=world.options.clicks_per_second.value,
            auto_clicker_num_intervals = world.options.auto_clicker_num_intervals.value,
            auto_clicker_interval_size = world.options.auto_clicker_interval_size.value,
            player=world.player,
            caching_enabled=world.rule_caching_enabled,
        )
        world.attack_rule_cache[key] = resolved
        return resolved

    class Resolved(Rule.Resolved):
        attack: int
        region: str
        time: int
        dependency_items: tuple[str, ...]
        regional_attack_debuff: bool
        no_click_attack: bool
        no_oak_items: bool
        include_scripts_as_items: bool
        clicks_per_second: int
        auto_clicker_num_intervals: int
        auto_clicker_interval_size: int

        def item_dependencies(self) -> dict[str, set[int]]:
            return {
                item: {id(self)}
                for item in self.dependency_items
            }

        def _evaluate(self, state: CollectionState) -> bool:
            player = self.player

            # Pokemon and badges
            num_pokemon = state.count_group("Pokemon", player)
            count_region = state.count_group(f"{self.region} Pokemon", player)
            count_other_region = num_pokemon - count_region

            num_badges = state.count_group("Badges", player)

            # Regional multiplier
            num_regions = sum(
                state.has(region, player)
                for region in [
                    "Kanto", "Johto", "Hoenn", "Sinnoh",
                    "Unova", "Kalos", "Alola", "Galar",
                ]
            ) - 1

            avg_base_attack = 80 + 4.2 * num_badges
            avg_level = min(100, 20 + 10 * num_badges)
            base = avg_base_attack * (avg_level / 100)

            other_region_multiplier = (
                max(0.2, 0.1 + (num_regions / 10))
                if self.regional_attack_debuff
                else 1
            )

            party_attack = (
                count_region * base
                + count_other_region * base * other_region_multiplier
            )

            # Click attack
            click_attack = 0

            if not self.no_click_attack:
                # Approximation: distribute the game's total 1125% achievement bonus
                # evenly across 130 badges. Actual achievement rewards vary.
                achievement_bonus = 0.10
                num_shiny = state.count_group("Shiny Pokemon", player) or int(state.has("Shiny-Charmer Code", player))
                num_resistant = 0
                num_purified = 0

                click_attack = (
                    (1 + achievement_bonus)
                    * ((num_pokemon + num_shiny + num_resistant + num_purified + 1) ** 1.4)
                )

                if state.has("Rocky Helmet", player) and not self.no_oak_items:
                    click_attack *= 1.5

                if state.has("Black Flute", player):
                    click_attack *= float(
                        round(.02 * (achievement_bonus + 1) + 1, 4)
                    )

                if state.has("X Click", player):
                    click_attack *= 1.5

            # Click speed
            auto_clicker_count = state.count(
                "Enhanced Auto Clicker Script", player
            )

            progressive_clicker_count = state.count(
                "Progressive Auto Clicker Script",
                player,
            )

            if progressive_clicker_count > 0 and not self.include_scripts_as_items:
                auto_clicker_count = 1
                progressive_clicker_count = 0
            elif progressive_clicker_count > 0:
                auto_clicker_count = 0

            clicks_per_second = max(
                self.clicks_per_second,
                auto_clicker_count * self.auto_clicker_num_intervals * self.auto_clicker_interval_size,
                progressive_clicker_count * self.auto_clicker_interval_size,
            )

            total_attack = (
                party_attack + click_attack * clicks_per_second
            ) * self.time

            can_breed = (
                num_badges >= 8
                and state.has("Mystery Egg", player)
            )

            return can_breed or total_attack >= self.attack


@dataclasses.dataclass
class DungeonAttackRule(Rule["PokeclickerWorld"], game="Pokeclicker"):
    minion_attack: int
    special_boss_attack: int
    complete_dungeon: bool
    region: str = "Kanto"

    def _instantiate(self, world: "PokeclickerWorld") -> Rule.Resolved:
        key = (
            self.minion_attack,
            self.special_boss_attack,
            self.complete_dungeon,
            self.region,
        )
        if key in world.dungeon_attack_rule_cache:
            return world.dungeon_attack_rule_cache[key]

        boss_attack = 0

        if self.complete_dungeon:
            boss_attack = (
                self.special_boss_attack or self.minion_attack * 5
            )

        final_pokemon_attack = boss_attack or self.minion_attack

        attack_list = [
            final_pokemon_attack,
            self.minion_attack * 6 + final_pokemon_attack,
            self.minion_attack * 13 + boss_attack,
        ]

        required_attack = attack_list[world.options.dungeon_logic.value]

        rule = Has("Dungeon Ticket") & AttackRule(
            required_attack,
            self.region,
            60
        )

        resolved = rule.resolve(world)
        world.dungeon_attack_rule_cache[key] = resolved
        return resolved


def has_attack(attack: int, region: str = "Kanto", time: int = 60):
    return AttackRule(attack, region, time)


def dungeon_attack_needed(
    minion_attack: int,
    special_boss_attack: int,
    complete_dungeon: bool,
    region: str = "Kanto",
):
    return DungeonAttackRule(
        minion_attack,
        special_boss_attack,
        complete_dungeon,
        region,
    )

@dataclasses.dataclass(init=False)
class WorldOptionRule(Rule["PokeclickerWorld"], game="Pokeclicker"):
    func: Callable[[World], Rule]

    def __init__(self, func):
        super().__init__()
        self.func = func

    def _instantiate(self, world: "PokeclickerWorld") -> Rule.Resolved:
        rule = self.func(world)

        if not isinstance(rule, Rule):
            raise TypeError(
                f"WorldOptionRule must return a Rule, got {type(rule)}"
            )

        return rule.resolve(world)


class _RuleDependencies:
    def __init__(self, rule: Rule.Resolved):
        self.rule = rule

    # Resolved rules are globally interned, so identical children can share their dependency cache.
    def __hash__(self) -> int:
        return id(self.rule)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, _RuleDependencies):
            return NotImplemented
        return self.rule is other.rule

    @cached_property
    def items(self) -> dict[str, set[int]]:
        return self.rule.item_dependencies()

    @cached_property
    def regions(self) -> dict[str, set[int]]:
        return self.rule.region_dependencies()

    @cached_property
    def locations(self) -> dict[str, set[int]]:
        return self.rule.location_dependencies()

    @cached_property
    def entrances(self) -> dict[str, set[int]]:
        return self.rule.entrance_dependencies()


@dataclasses.dataclass
class DependencyCachedRule(Rule["PokeclickerWorld"], game="Pokeclicker"):
    rule: Rule

    def _instantiate(self, world: "PokeclickerWorld") -> Rule.Resolved:
        return self.Resolved(
            dependencies=_RuleDependencies(self.rule.resolve(world)),
            player=world.player,
            caching_enabled=world.rule_caching_enabled,
        )

    class Resolved(Rule.Resolved):
        dependencies: _RuleDependencies

        def __post_init__(self) -> None:
            object.__setattr__(
                self, "force_recalculate", self.force_recalculate or self.dependencies.rule.force_recalculate
            )
            super().__post_init__()

        def _with_self(self, dependencies: dict[str, set[int]]) -> dict[str, set[int]]:
            return {name: rule_ids | {id(self)} for name, rule_ids in dependencies.items()}

        def item_dependencies(self) -> dict[str, set[int]]:
            return self._with_self(self.dependencies.items)

        def region_dependencies(self) -> dict[str, set[int]]:
            return self._with_self(self.dependencies.regions)

        def location_dependencies(self) -> dict[str, set[int]]:
            return self._with_self(self.dependencies.locations)

        def entrance_dependencies(self) -> dict[str, set[int]]:
            return self._with_self(self.dependencies.entrances)

        def _evaluate(self, state: CollectionState) -> bool:
            return self.dependencies.rule(state)

        def explain_json(self, state: CollectionState | None = None) -> list[JSONMessagePart]:
            return self.dependencies.rule.explain_json(state)

        def explain_str(self, state: CollectionState | None = None) -> str:
            return self.dependencies.rule.explain_str(state)

        def __str__(self) -> str:
            return str(self.dependencies.rule)


@dataclasses.dataclass
class BerryRule(Rule["PokeclickerWorld"], game="Pokeclicker"):
    berry: str

    def _instantiate(self, world: "PokeclickerWorld") -> Rule.Resolved:
        if self.berry not in world.berry_rule_cache:
            rule = can_get_item(self.berry) & Has(f"{self.berry} Berry Unlock")
            world.berry_rule_cache[self.berry] = DependencyCachedRule(rule).resolve(world)
        return world.berry_rule_cache[self.berry]


@dataclasses.dataclass
class WandererRule(Rule["PokeclickerWorld"], game="Pokeclicker"):
    berries: tuple[str, ...]

    def _instantiate(self, world: "PokeclickerWorld") -> Rule.Resolved:
        if not world.options.wanderers_in_logic.value:
            return False_().resolve(world)
        if self.berries not in world.wanderer_rule_cache:
            berry_rule = False_()
            for berry in self.berries:
                berry_rule |= has_berry(berry.replace(" Berry", ""))
            rule = can_wander() & berry_rule
            world.wanderer_rule_cache[self.berries] = DependencyCachedRule(rule).resolve(world)
        return world.wanderer_rule_cache[self.berries]


def make_pokemon_rule(
    name,
    allow_breed=True,
    allow_wandering=True,
    allow_evolution=True,
):
    # Import here to avoid the rules <-> pokemon_data module import cycle.
    from .pokemon_data import POKEMON_RULES
    from .dungeon_data import DUNGEON_RULES

    pokemon = POKEMON_RULES.get(name)
    if not pokemon:
        raise ValueError(f"No data exists for Pokémon: {name}")
    
    region = pokemon.get("native_region", None)
    
    access_rule = None

    def add_or(rule_part):
        nonlocal access_rule
        if rule_part is None:
            return
        access_rule = rule_part if access_rule is None else (access_rule | rule_part)

    # Routes
    routes = pokemon.get("routes", ())
    if routes:
        add_or(route_rules(routes))

    # Dungeons
    dungeon_rule = dungeon_rules(pokemon, DUNGEON_RULES)
    if dungeon_rule is not None:
        add_or(dungeon_rule)

    # Evolution
    if allow_evolution:
        for data_dict in pokemon.get("evolution", []):
            add_or((Has(region) if region is not None else True_()) & evolution_rule(data_dict))

    # Safari Zones
    for region in pokemon.get("safari zone", ()):
        add_or(region_safari(region))

    # Farm Wandering
    berries = pokemon.get("farm wandering", ())
    if allow_wandering and berries:
        add_or(WandererRule(tuple(berries)))

    # Temporary Battles
    for battle in pokemon.get("temporary battle", ()):
        if battle in globals():
            battle = globals()[battle]
            add_or(battle)

    # Trades
    for trade in pokemon.get("trades", ()):
        location, item_list = trade[:2]
        if location not in globals():
            continue
        rule = globals()[location]
        for item in item_list:
            rule = rule & can_get_item(item)
        if len(trade) > 2:
            rule = rule & trade[2]
        add_or(rule & Has(region))

    # Shops
    for location, currency in pokemon.get("shops", ()):
        if location not in globals():
            continue
        rule = globals()[location] & can_get_item(currency)
        add_or(rule)

    # Shadow Pokemon
    for location in pokemon.get("shadow pokemon", ()):
        if location in globals():
            add_or(globals()[location])

    # Quest Rewards
    for quest in pokemon.get("quest rewards", ()):
        if quest in globals():
            add_or(globals()[quest])

    # Dream Orbs
    # for location in pokemon.get("dream orbs", ()):
    #     pass

    # Roamer
    for region in pokemon.get("roamer", ()):
        if region not in ROAMER_REGIONS:
            continue
        add_or(ROAMER_REGIONS[region])

    # Starter
    for region in pokemon.get("starter", ()):
        add_or(WorldOptionRule(
            lambda world:
                Has(region) if world.options.starter_logic.value else False_()
            )
        )

    #Discord
    for region in pokemon.get("discord", ()):
        add_or(discord_pokemon(name, region))

    # Special
    for s in pokemon.get("special", ()):
        rule = handle_special_list(s, DUNGEON_RULES)
        if rule is not None:
            add_or(rule)

    if allow_breed:
        # Egg
        if pokemon.get("egg", None) is not None:
            egg = pokemon.get("egg")
            add_or((Has(region) if region is not None else True_()) & can_get_egg(egg))

        # Breeding Other Pokemon (for babys)
        for mon in pokemon.get("breeding", ()):
            add_or((Has(region) if region is not None else True_()) & Has(mon) & HasGroup("Badges", 8) & Has("Mystery Egg"))

        # Self Breeding
        add_or(WorldOptionRule(
            lambda world:
                False_() if not world.options.self_breeding_in_logic.value else (
                    Has(name) & HasGroup("Badges", 8) & Has("Mystery Egg")
                )
            )
        )

    return access_rule if access_rule is not None else False_()

def make_shiny_pokemon_rule(name):
    def rule_for_world(world):
        if world.options.shiny_pokemon_require_hatchery.value:
            return (
                (Has(name) | Has(f"Shiny {name}"))
                & HasGroup("Badges", 8)
                & Has("Mystery Egg")
                & (True_() if not world.options.shiny_pokemon_require_shiny_charm.value else Has("Shiny Charm"))
            )

        rule = make_pokemon_rule(name, allow_evolution=False)

        if world.options.real_evolution.value:
            from .pokemon_data import POKEMON_RULES

            pokemon = POKEMON_RULES[name]
            region = pokemon.get("native_region")

            for evolution in pokemon.get("evolution", []):
                prev = evolution.get("prev")
                shiny_evolution = {**evolution, "prev": f"{prev}"}
                region_rule = Has(region) if region is not None else True_()
                rule |= region_rule & evolution_rule(shiny_evolution, base_allowed=False)

        return rule & (True_() if not world.options.shiny_pokemon_require_shiny_charm.value else Has("Shiny Charm"))


    return WorldOptionRule(rule_for_world)

def make_multi_pokemon_rule(names, allow_breed=True, allow_wandering=False):
    access_rule = None
    for name in names:
        rule = make_pokemon_rule(
            name,
            allow_breed=allow_breed,
            allow_wandering=allow_wandering,
        )
        if rule is not None:
            access_rule = rule if access_rule is None else (access_rule | rule)
    return access_rule if access_rule is not None else False_()

def route_rules(routes: dict):
    if not routes:
        return None

    access_rule = None

    def add_or(rule_part):
        nonlocal access_rule
        if rule_part is None:
            return
        access_rule = rule_part if access_rule is None else (access_rule | rule_part)

    land = routes.get("land", ())
    if land:
        for location in land:
            location = globals().get(location, None)
            if location is not None:
                add_or(location)
    water = routes.get("water", ())
    if water:
        for location in water:
            location = globals().get(location, None)
            if location is not None:
                add_or((Has("Super Rod") & location))
    headbutt = routes.get("headbutt", ())
    if headbutt:
        for location in headbutt:
            location = globals().get(location, None)
            if location is not None:
                add_or(location)

    return access_rule

def dungeon_rules(pokemon, DUNGEON_RULES):
    dungeons = pokemon.get("dungeons", ())
    dungeon_bosses = pokemon.get("dungeon boss", ())
    dungeon_chests = pokemon.get("dungeon chest", ())
    access_rule = None

    def add_or(rule_part):
        nonlocal access_rule
        if rule_part is None:
            return
        access_rule = rule_part if access_rule is None else (access_rule | rule_part)

    for dungeon in dungeons:
        rule = DUNGEON_RULES.get(dungeon, {}).get('entry', None)
        if rule is not None:
            add_or(rule)
    for dungeon, attack in dungeon_bosses:
        dungeon_data = DUNGEON_RULES.get(dungeon, {})
        rule = dungeon_data.get('access', None)
        if rule is not None:
            rule = rule & dungeon_attack_needed(
                dungeon_data['minion_attack'],
                attack,
                True,
                dungeon_data['region']
            )
            add_or(rule)
    for dungeon in dungeon_chests:
        rule = DUNGEON_RULES.get(dungeon, {}).get('entry', None)
        if rule is not None:
            add_or(rule)

    return access_rule

def evolution_rule(evolution_data: dict, base_allowed = True):
    if not evolution_data:
        return False_()

    def add_and(rule_part):
        nonlocal evolution_rule
        if rule_part is None:
            return
        evolution_rule = rule_part if evolution_rule is None else (evolution_rule & rule_part)

    prev = evolution_data.get("prev", None)
    level = evolution_data.get("level", None)
    item = evolution_data.get("item", None)
    questline = evolution_data.get("questline", None)
    dungeon_evolution = evolution_data.get("dungeon_evolution", None)
    environment = evolution_data.get("environment", None)
    event = evolution_data.get("event", None)

    evolution_rule = None
            
    if prev is not None:
        add_and((Has(prev) | Has(f"Shiny {prev}")) if base_allowed else Has(f"Shiny {prev}"))
    if level is not None:
        if level <= 0:
            badge_count = 0
        else:
            badge_count = -(-(level - 20) // 10)
        add_and(HasGroup("Badges", badge_count))
    if item is not None:
        add_and(can_get_item(item))
    if questline is not None:
        if questline in globals():
            questline = globals()[questline]
            add_and(questline)
    # if dungeon_evolution is not None:
    #     if dungeon_evolution in globals():
    #         dungeon_evolution = globals()[dungeon_evolution]
    #         add_and(dungeon_evolution)
    # if environment is not None:
    #     add_and(make_rule(can_access_environment, environment))
    if event is not None:
        add_and(has_seasonal_events)
    rule = evolution_rule if evolution_rule is not None else False_()

    return rule

def handle_special_list(special_list, DUNGEON_RULES):
    rule = None
    for rule_tuple in special_list:
        if isinstance(rule_tuple, Rule):
            rule_part = rule_tuple
            if rule_part is not None:
                rule = rule_part if rule is None else (rule & rule_part)
            continue
        reference = rule_tuple[0]
        if reference not in globals():
            return None
        if callable(globals()[reference]):
            rule_part = globals()[reference](*rule_tuple[1:])
        else:
            if reference in DUNGEON_RULES:
                dungeon = DUNGEON_RULES[reference]
                if len(rule_tuple) == 1:
                    rule_part = dungeon.get('clear', False_())
                elif len(rule_tuple) == 2:
                    if rule_tuple[1] == False:
                        rule_part = dungeon.get('entry', False_())
                    else:
                        rule_part = dungeon.get('clear', False_())
                else:
                    rule_part = dungeon.get('access', False_())
                    if rule_part != False_():
                        rule_part = rule_part & dungeon_attack_needed(dungeon['minion_attack'], rule_tuple[2], rule_tuple[1], dungeon['region'])
            else:
                rule_part = globals()[reference]
        if rule_part is not None:
            rule = rule_part if rule is None else (rule & rule_part)
    return rule

def set_all_rules(world: PokeclickerWorld) -> None:
    # In order for AP to generate an item layout that is actually possible for the player to complete,
    # we need to define rules for our Entrances and Locations.
    # Note: Regions do not have rules, the Entrances connecting them do!
    # We'll do entrances first, then locations, and then finally we set our victory condition.

    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)
    if world.debug:
        print(world.options)
            


def set_all_entrance_rules(world: PokeclickerWorld) -> None:
    # First, we need to actually grab our entrances. Luckily, there is a helper method for this.
    # overworld_to_bottom_right_room = world.get_entrance("Overworld to Bottom Right Room")

    # Now, let's make some rules!
    # First, let's handle the transition from the overworld to the bottom right room,
    # which requires slashing a bush with the Sword.
    # For this, we need a rule that says "player has a Sword".
    # We can use a "Has"-type rule from the rule_builder module for this.
    # can_destroy_bush = Has("Sword")

    # Now we can set our "can_destroy_bush" rule to the entrance which requires slashing a bush to clear the path.
    # The easiest way to do this is by calling world.set_rule, which works for both Locations and Entrances.
    
    # world.set_rule(route1_to_kanto, Has("Town Map"))
    # world.set_rule(kanto_to_sevii_islands_123, Has("Volcano Badge"))
    # world.set_rule(kanto_to_indigo_plateau, has_all_kanto_badges)

    # Conditions can also depend on event items.
    # button_pressed = Has("Top Left Room Button Pressed")
    # world.set_rule(right_room_to_final_boss_room, button_pressed)

    # Some entrance rules may only apply if the player enabled certain options.
    # In our case, if the hammer option is enabled, we need to add the Hammer requirement to the Entrance from
    # Overworld to the Top Middle Room.
    # if world.options.hammer:
    #     overworld_to_top_middle_room = world.get_entrance("Overworld to Top Middle Room")
    #     can_smash_brick = Has("Hammer")
    #     world.set_rule(overworld_to_top_middle_room, can_smash_brick)

    # So far, we've been using "Has" from the Rule Builder to make our rules.
    # There is another way to make rules that you will see in a lot of older worlds.
    # A rule can just be a function that takes a "state" argument and returns a bool.
    # As a demonstration of what that looks like, let's do it with our final Entrance rule:
    # world.set_rule(overworld_to_top_left_room, lambda state: state.has("Key", world.player))
    # This style is not really recommended anymore, though.
    # Notice how you have to explicitly capture world.player here so that the rule applies to the correct player?
    # Well, Rule Builder does this part for you, inside of world.set_rule.
    # This doesn't just result in shorter code, it also means you can define rules statically (at the module level).
    # APQuest opts to create its Rule objects locally, but just to show what this would look like,
    # we'll re-set the "Overworld to Top Left Room" rule to a constant defined at the top of this file:
    # world.set_rule(overworld_to_top_left_room, HAS_KEY)

    # Beyond these structural advantages,
    # Rule Builder also allows the core AP code to do a lot of under-the-hood optimizations.
    # Rule Builder is quite comprehensive, and even if you have really esoteric rules,
    # you can make custom rules by subclassing CustomRule.
    pass

def set_all_location_rules(world: PokeclickerWorld) -> None:
        
    for name, location_data_entry in world.location_data.items():
        if location_data_entry.rule is None:
            continue
        if not location_data_entry.inclusion:
            continue

        location = world.get_location(name)
        if location is None:
            continue

        world.set_rule(location, location_data_entry.rule)


def set_completion_condition(world: PokeclickerWorld) -> None:
    world.set_completion_rule(Has("Victory!"))


# One final comment about rules:
# If your world exclusively uses Rule Builder rules (like APQuest), it's worth trying CachedRuleBuilderWorld.
# CachedRuleBuilderWorld is a subclass of World that has a bunch of caching magic to make rules faster.
# Just have your world class subclass CachedRuleBuilderWorld instead of World:
#   class APQuestWorld(CachedRuleBuilderWorld): ...
# This may speed up your world, or it may make it slower.
# The exact factors are complex and not well understood, but there is no harm in trying it.
# Generate a few seeds and see if there is a noticeable difference!
# If you're wondering, author has checked: APQuest is too simple to see any benefits, so we'll stick with "World".
 
def can_breed(pokemon: str):
    """Checks if the pokemon has been received and can be hatched."""
    return Has(pokemon) & HasGroup("Badges", 8) & Has("Mystery Egg")

dexsanity_enabled = WorldOptionRule(lambda world: True_() if world.options.dexsanity.value > 0 else False_())
dexsanity_disabled = WorldOptionRule(lambda world: True_() if world.options.dexsanity.value == 0 else False_())
require_complete_pokedex = WorldOptionRule(lambda world: True_() if world.options.require_complete_pokedex.value else False_())
optional_complete_pokedex = WorldOptionRule(lambda world: True_() if not world.options.require_complete_pokedex.value else False_())
need_safari_script = WorldOptionRule(
    lambda world:
        True_() if not world.options.safari_zone_logic.value
        else (has_script("Auto Safari Zone Script") | has_script("Progressive Auto Safari Zone Script"))
)

def has_script(script_name: str):
    """Require the script unless scripts or this specific script are disabled."""
    if not script_name.endswith(" Script"):
        script_name += " Script"
    return WorldOptionRule(
        lambda world, script_name=script_name:
            True_() if not world.options.use_scripts.value
            or script_name in world.options.disable_scripts_by_name.value
            else Has(script_name)
    )

def can_wander():
    """Checks if wanderer pokemon are in logic."""
    return WorldOptionRule(
        lambda world:
            False_() if not world.options.wanderers_in_logic.value
            else Has("Wailmer Pail") & HasGroup("Berries", world.options.plots_needed_to_wander.value - 1)
    )

def discord_pokemon(name: str, region: str):
    """Checks if the discord pokemon are in logic."""
    return Has(region) & WorldOptionRule(
        lambda world, name=name:
            Has(f"{name} Code") if world.options.include_codes_as_items.value else True_()
    )


def any_bulletin_board():
    return pallet_town | new_bark_town


can_get_quest_point = Has("Tutorial Complete")
has_seasonal_events = has_script("Infinite Seasonal Events Script") | (Has("Event Calendar") & can_get_quest_point)


# Kanto
kanto_route_1 = True_()
pallet_town = Has("Town Map") & kanto_route_1
kanto_route_22 = Has("Town Map") & kanto_route_1
blue1 = kanto_route_22 & has_attack(2718, "Kanto")
kanto_route_2 = Has("Town Map") & kanto_route_1
viridian_city = Has("Town Map") & kanto_route_1
viridian_forest = kanto_route_2
viridian_forest_entry = viridian_forest & dungeon_attack_needed(102, 0, False, "Kanto")
viridian_forest_clear = viridian_forest & dungeon_attack_needed(102, 0, True, "Kanto")
pewter_city = viridian_forest_clear
kanto_route_3 = Has("Boulder Badge")
mt_moon = kanto_route_3
mt_moon_entry = mt_moon & dungeon_attack_needed(834, 0, False, "Kanto")
mt_moon_clear = mt_moon & dungeon_attack_needed(834, 0, True, "Kanto")
route_4_pokemon_center = kanto_route_3
kanto_route_4 = mt_moon_clear
blue2 = kanto_route_4 & has_attack(14041, "Kanto")
cerulean_city = kanto_route_4
kanto_route_24 = blue2
kanto_route_25 = kanto_route_24
bills_house = kanto_route_25
kanto_route_5 = kanto_route_25
kanto_route_6 = kanto_route_5
vermilion_city = kanto_route_6
blue3 = kanto_route_6 & has_attack(50431, "Kanto")
kanto_route_11 = kanto_route_6
digletts_cave = kanto_route_6
digletts_cave_entry = digletts_cave & dungeon_attack_needed(2962, 0, False, "Kanto")
digletts_cave_clear = digletts_cave & dungeon_attack_needed(2962, 0, True, "Kanto")
kanto_route_9 = vermilion_city & blue3 & Has("Cascade Badge")

power_plant = Has("Soul Badge") & kanto_route_9
power_plant_entry = power_plant & dungeon_attack_needed(13507, 0, False, "Kanto")
power_plant_clear = power_plant & dungeon_attack_needed(13507, 0, True, "Kanto")

kanto_route_10 = kanto_route_9

rock_tunnel = kanto_route_10
rock_tunnel_entry = rock_tunnel & dungeon_attack_needed(2048, 0, False, "Kanto")
rock_tunnel_clear = rock_tunnel & dungeon_attack_needed(2048, 0, True, "Kanto")

lavender_town = rock_tunnel_clear
kanto_route_12 = rock_tunnel_clear
kanto_route_8 = rock_tunnel_clear
kanto_route_7 = kanto_route_8
celadon_city = kanto_route_7
saffron_city = celadon_city | Has("Rainbow Badge")
rocket_game_corner = celadon_city
rocket_game_corner_entry = rocket_game_corner & dungeon_attack_needed(5820, 0, False, "Kanto")
rocket_game_corner_clear = rocket_game_corner & dungeon_attack_needed(5820, 0, True, "Kanto")

pokemon_tower = rock_tunnel_clear & kanto_route_10
pokemon_tower_entry = pokemon_tower & dungeon_attack_needed(7523, 0, False, "Kanto")
pokemon_tower_clear = pokemon_tower & dungeon_attack_needed(7523, 0, True, "Kanto")

blue4 = rock_tunnel_clear & has_attack(151990, "Kanto")

silph_co = saffron_city & blue4
silph_co_entry = silph_co & dungeon_attack_needed(10515, 0, False, "Kanto")
silph_co_clear = silph_co & dungeon_attack_needed(10515, 0, True, "Kanto")


snorlax_route12 = kanto_route_12 & blue4
snorlax_route16 = kanto_route_7 & blue4
kanto_route_13 = snorlax_route12
kanto_route_14 = kanto_route_13
kanto_route_15 = kanto_route_14
kanto_route_16 = snorlax_route16
kanto_route_17 = kanto_route_16
kanto_route_18 = kanto_route_17
fuchsia_city = kanto_route_15 | kanto_route_18
safari_zone = Has("Safari Ticket") & can_get_quest_point & need_safari_script

kanto_route_19 = Has("Soul Badge")
kanto_route_21 = Has("Soul Badge")
seafoam_islands = kanto_route_19 & Has("Rainbow Badge")
seafoam_islands_entry = seafoam_islands & dungeon_attack_needed(17226, 0, False, "Kanto")
seafoam_islands_clear = seafoam_islands & dungeon_attack_needed(17226, 0, True, "Kanto")
kanto_route_20 = kanto_route_21 | seafoam_islands_clear
cinnabar_island = kanto_route_21 | kanto_route_20
pokemon_mansion = cinnabar_island
pokemon_mansion_entry = pokemon_mansion & dungeon_attack_needed(17760, 0, False, "Kanto")
pokemon_mansion_clear = pokemon_mansion & dungeon_attack_needed(17760, 0, True, "Kanto")

started_bills_errand = cinnabar_island & pokemon_mansion_clear & has_attack(175290, "Kanto")  # Beat Blaine
one_island = Has("Volcano Badge")
bills_errand0 = started_bills_errand & one_island
two_island = bills_errand0
cape_brink = two_island
bills_errand1 = two_island
three_island = bills_errand1
biker_goon = three_island & has_attack(396954, "Kanto")
bills_errand2 = biker_goon
cueball_paxton = bills_errand2 & has_attack(443328, "Kanto")
bills_errand3 = cueball_paxton
bond_bridge = cueball_paxton
berry_forest = bond_bridge
berry_forest_entry = berry_forest & dungeon_attack_needed(18120, 0, False, "Kanto")
berry_forest_clear = berry_forest & dungeon_attack_needed(18120, 0, True, "Kanto")
completed_bills_errand = berry_forest_clear


started_team_rocket = cerulean_city & has_attack(10800, "Kanto") # Misty
team_rocket0 = started_team_rocket & rocket_game_corner_clear  # Rocket Game Corner
team_rocket1 = team_rocket0 & silph_co_clear  # Silph Co
blue5 = team_rocket1 & has_attack(203971, "Kanto")
team_rocket2 = blue5  # blue 5
team_rocket3 = team_rocket2 & silph_co & dungeon_attack_needed(10515, 52576, True, "Kanto")  # Beat Giovanni
completed_team_rocket = team_rocket3 & viridian_city & HasAll("Thunder Badge", "Rainbow Badge", "Marsh Badge") & completed_bills_errand & has_attack(244850, "Kanto", 30)

blue6 = kanto_route_22 & Has("Earth Badge") & has_attack(426771, "Kanto")
kanto_route_23 = blue6

victory_road = kanto_route_23 & HasGroup("Kanto Gym Badges", 8)
victory_road_entry = victory_road & dungeon_attack_needed(24595, 0, False, "Kanto")
victory_road_clear = victory_road & dungeon_attack_needed(24595, 0, True, "Kanto")

indigo_plateau = victory_road_clear

cerulean_cave = Has("Kanto Elite Champion Badge")
cerulean_cave_entry = cerulean_cave & dungeon_attack_needed(28735, 0, False, "Kanto")
cerulean_cave_clear = cerulean_cave & dungeon_attack_needed(28735, 0, True, "Kanto")

new_island = has_seasonal_events
new_island_entry = new_island & dungeon_attack_needed(18500, 0, False, "Kanto")
new_island_clear = new_island & dungeon_attack_needed(18500, 0, True, "Kanto")

gyarados_galleon = Has("Kanto") & has_seasonal_events 


client_island = Has("Volcano Badge")
treasure_beach = Has("Volcano Badge")
kindle_road = Has("Volcano Badge")
mt_ember_summit = kindle_road
mt_ember_summit_entry = mt_ember_summit & dungeon_attack_needed(18120, 0, False, "Kanto")
mt_ember_summit_clear = mt_ember_summit & dungeon_attack_needed(18120, 0, True, "Kanto")

started_unfinished_business = pallet_town & completed_bills_errand
unfinished_business0 = started_unfinished_business # Talk to Professor Oak in Pallet Town
professor_ivys_lab = unfinished_business0

fighting_dojo = (Has("Rainbow Badge") | rocket_game_corner_clear) & has_attack(217970, "Kanto")

ash_ketchum_new_island = new_island_clear & has_attack(454992, "Kanto")

santa_jynx1 = has_seasonal_events & bills_house & has_attack(10048, "Kanto")

gyarados_crew = has_seasonal_events & has_attack(556611, "Kanto")

ash_ketchum_kanto = Has("Kanto Elite Champion Badge") & has_attack(737710, "Kanto")

kanto_roamer = Has("Kanto Elite Champion Badge") & fuchsia_city

# Johto
johto = Has("Johto")
johto_route_29 = johto
johto_route_30 = johto_route_29
silver1 = johto_route_30 & has_attack(176000, "Johto")
johto_route_31 = silver1
johto_route_32 = johto & Has("Zephyr Badge")
ruins_of_alph = johto_route_32
ruins_of_alph_entry = ruins_of_alph & dungeon_attack_needed(60600, 0, False, "Johto")
ruins_of_alph_clear = ruins_of_alph & dungeon_attack_needed(60600, 0, True, "Johto")
union_cave = johto_route_32
union_cave_entry = union_cave & dungeon_attack_needed(63600, 0, False, "Johto")
union_cave_clear = union_cave & dungeon_attack_needed(63600, 0, True, "Johto")
johto_route_33 = union_cave_clear
silver2 = johto_route_33 & has_attack(679348, "Johto")
ilex_forest = Has("Hive Badge") & silver2
ilex_forest_entry = ilex_forest & dungeon_attack_needed(82200, 0, False, "Johto")
ilex_forest_clear = ilex_forest & dungeon_attack_needed(82200, 0, True, "Johto")
johto_route_34 = ilex_forest_clear
goldenrod_city = johto_route_34
johto_route_35 = johto_route_34
sudowoodo = johto_route_31 & Has("Plain Badge") & has_attack(540000, "Johto")
johto_route_36 = (johto_route_35 | sudowoodo)
johto_route_37 = johto_route_36 & sudowoodo
johto_route_38 = johto_route_37
johto_route_39 = johto_route_38
johto_route_40 = Has("Fog Badge") & johto_route_39
johto_route_41 = johto_route_40
mt_mortar = johto_route_37
mt_mortar_entry = mt_mortar & dungeon_attack_needed(104100, 0, False, "Johto")
mt_mortar_clear = mt_mortar & dungeon_attack_needed(104100, 0, True, "Johto")
johto_route_42 = (johto & Has("Fog Badge")) | mt_mortar_clear
johto_route_43 = johto_route_42
ecruteak_city = johto_route_37
started_team_rocket_again = ecruteak_city & Has("Plain Badge") & has_attack(517000, "Johto")
red_gyarados = started_team_rocket_again & johto_route_43 & has_attack(1100000, "Johto")
team_rockets_hideout = johto & red_gyarados
team_rockets_hideout_entry = team_rockets_hideout & dungeon_attack_needed(104100, 0, False, "Johto")
team_rockets_hideout_clear = team_rockets_hideout & dungeon_attack_needed(104100, 0, True, "Johto")

team_rocket_again0 = started_team_rocket_again & johto_route_43 # Defeat Red Gyarados
team_rocket_again1 = team_rockets_hideout_clear # Clear Team Rocket's Hideout
silver4 = Has("Mineral Badge") & Has("Glacier Badge") & goldenrod_city & team_rocket_again1 & has_attack(1372600, "Johto")
radio_tower = johto & silver4
radio_tower_entry = radio_tower & dungeon_attack_needed(112000, 0, False, "Johto")
radio_tower_clear = radio_tower & dungeon_attack_needed(112000, 0, True, "Johto")
johto_route_44 = johto & radio_tower_clear
ice_path = johto & johto_route_44
ice_path_entry = ice_path & dungeon_attack_needed(120400, 0, False, "Johto")
ice_path_clear = ice_path & dungeon_attack_needed(120400, 0, True, "Johto")
johto_route_45 = johto & ice_path_clear
johto_route_46 = johto & johto_route_29
johto_route_47 = johto & Has("Mineral Badge")
johto_route_48 = johto & johto_route_47
tohjo_falls = johto & Has("Rising Badge")
tohjo_falls_entry = tohjo_falls & dungeon_attack_needed(127750, 0, False, "Johto")
tohjo_falls_clear = tohjo_falls & dungeon_attack_needed(127750, 0, True, "Johto")
johto_route_27 = johto & tohjo_falls_clear
johto_route_26 = johto & johto_route_27
johto_route_28 = johto & Has("Johto Elite Champion Badge")
new_bark_town = johto
cherrygrove_city = johto & johto_route_29
violet_city = johto & johto_route_31
azalea_town = johto & johto_route_33
olivine_city = johto & johto_route_39
cianwood_city = johto & johto_route_41
mahogany_town = johto & (johto_route_42 | mt_mortar_clear)
blackthorn_city = johto & ice_path_clear
johto_roamer = Has("Johto Elite Champion Badge") & blackthorn_city
victory_road_johto = johto & johto_route_26 & HasGroup("Johto Gym Badges", 8)
victory_road_johto_entry = victory_road_johto & dungeon_attack_needed(128500, 0, False, "Johto")
victory_road_johto_clear = victory_road_johto & dungeon_attack_needed(128500, 0, True, "Johto")
silver5 = victory_road_johto_clear & has_attack(2239084, "Johto")
indigo_plateau_johto = johto & johto_route_26 & silver5
national_park = johto & johto_route_35 & can_get_quest_point & need_safari_script
sprout_tower = johto & johto_route_31
sprout_tower_entry = sprout_tower & dungeon_attack_needed(56735, 0, False, "Johto")
sprout_tower_clear = sprout_tower & dungeon_attack_needed(56735, 0, True, "Johto")
slowpoke_well = johto & johto_route_33
slowpoke_well_entry = slowpoke_well & dungeon_attack_needed(67900, 0, False, "Johto")
slowpoke_well_clear = slowpoke_well & dungeon_attack_needed(67900, 0, True, "Johto")

started_the_legendary_beasts = new_bark_town & johto_route_37
the_legendary_beasts0 = started_the_legendary_beasts & ecruteak_city # Talk to Eusine in Ecruteak City
burned_tower = johto & the_legendary_beasts0
burned_tower_entry = burned_tower & dungeon_attack_needed(88500, 0, False, "Johto")
burned_tower_clear = burned_tower & dungeon_attack_needed(88500, 0, True, "Johto")
olivine_lighthouse = johto & johto_route_39
olivine_lighthouse_entry = olivine_lighthouse & dungeon_attack_needed(88500, 0, False, "Johto")
olivine_lighthouse_clear = olivine_lighthouse & dungeon_attack_needed(88500, 0, True, "Johto")
tin_tower = johto & radio_tower_clear
tin_tower_entry = tin_tower & dungeon_attack_needed(88500, 0, False, "Johto")
tin_tower_clear = tin_tower & dungeon_attack_needed(88500, 0, True, "Johto")
whirl_islands = johto & radio_tower_clear
whirl_islands_entry = whirl_islands & dungeon_attack_needed(92800, 0, False, "Johto")
whirl_islands_clear = whirl_islands & dungeon_attack_needed(92800, 0, True, "Johto")
dark_cave = johto & johto_route_45
dark_cave_entry = dark_cave & dungeon_attack_needed(127000, 0, False, "Johto")
dark_cave_clear = dark_cave & dungeon_attack_needed(127000, 0, True, "Johto")
mt_silver = johto & johto_route_28
mt_silver_entry = mt_silver & dungeon_attack_needed(130500, 0, False, "Johto")
mt_silver_clear = mt_silver & dungeon_attack_needed(130500, 0, True, "Johto")


the_legendary_beasts1 = burned_tower_clear # Clear Burned Tower
silver3 = the_legendary_beasts1 & has_attack(930600, "Johto")

the_legendary_beasts2 = silver3 # Defeat Silver
the_legendary_beasts3 = the_legendary_beasts2 # Talk to Pokefan Derek
started_eusines_chase = the_legendary_beasts3
suicune1 = started_eusines_chase & johto_route_41 & has_attack(1044000, "Johto")

eusines_chase0 = suicune1 # Defeat Suicune Near Cianwood City
eusines_chase1 = eusines_chase0 & cianwood_city # Talk to Eusine in Cianwood City
eusine = eusines_chase1 & has_attack(1055000, "Johto")

eusines_chase2 = eusine # Defeat Eusine
suicune2 = eusines_chase2 & johto_route_42 & has_attack(1115500, "Johto")

eusines_chase3 = suicune2 # Defeat Suicune near Mahogany Town
eusines_chase4 = eusines_chase3 & mahogany_town # Talk to Eusine in Mahogany Town
suicune3 = Has("Johto Elite Champion Badge") & eusines_chase4 & has_attack(3269100, "Kanto")

eusines_chase5 = suicune3 # Defeat Suicune Near Vermilion City
eusines_chase6 = eusines_chase5 & vermilion_city # Talk to Eusine in Vermilion City
suicune4 = eusines_chase6 & kanto_route_14 & has_attack(3359100, "Kanto")

eusines_chase7 = suicune4 # Defeat Suicune Near Fuchsia City
eusines_chase8 = eusines_chase7 & fuchsia_city # Talk to Eusine in Fuchsia City
suicune5 = eusines_chase8 & has_attack(3449100, "Kanto")

eusines_chase9 = suicune5 # Defeat Suicune Near Bill's House
eusines_chase10 = eusines_chase9 & bills_house # Talk to Eusine in Bill's House
suicune6 = eusines_chase10 & has_attack(3539100, "Kanto")

team_rocket_again2 = radio_tower_clear # Clear Radio Tower
completed_team_rocket_again = team_rocket_again2
started_whirl_guardian = completed_team_rocket_again & new_bark_town
whirl_guardian0 = started_whirl_guardian & violet_city # Talk to Kimono Girl Zuki in Violet City
whirl_guardian1 = whirl_guardian0 & Has("Mystery Egg") # Hatch 25 eggs
whirl_guardian2 = whirl_guardian1 & ilex_forest # Talk to Kimono Girl Naoko in the Ilex Forest
whirl_guardian3 = whirl_guardian2 & ilex_forest_clear # Clear Ilex Forest
whirl_guardian4 = whirl_guardian3 & ecruteak_city # Talk to Kimono Girl Miki at the Ecruteak City Dance Theatre
whirl_guardian5 = whirl_guardian4 & ice_path # Talk to Kimono Girl Sayo in Ice Path
whirl_guardian6 = whirl_guardian5 & ice_path_clear # Clear Ice Path
whirl_guardian7 = whirl_guardian6 & goldenrod_city # Talk to Kimono Girl Kuni in Goldenrod City
whirl_guardian8 = whirl_guardian7 & radio_tower_clear # Clear Radio Tower
whirl_guardian9 = whirl_guardian8 & whirl_islands # Meet the Kimono Girls at the Whirl Islands
whirl_guardian10 = whirl_guardian9 & make_pokemon_rule("Lugia", allow_breed=False) # Catch Lugia
completed_whirl_guardian = whirl_guardian10
eusines_chase11 = suicune6 # Catch Suicune
completed_eusines_chase = eusines_chase11
the_legendary_beasts4 = johto_roamer & eusines_chase11 # Catch the Legendary Beasts
completed_the_legendary_beasts = the_legendary_beasts4
started_rainbow_guardian = completed_whirl_guardian & completed_the_legendary_beasts & new_bark_town
rainbow_guardian0 = started_rainbow_guardian & ecruteak_city # 'Meet the Kimono Girls at the Ecruteak Dance Theatre
kimono_girls = rainbow_guardian0 & ecruteak_city & has_attack(3300000, "Johto") 

unfinished_business1 = professor_ivys_lab # Talk to Professor Ivy in her lab
unfinished_business2 = unfinished_business1 # Deliver the GS Ball to Professor Oak in Pallet Town
unfinished_business3 = unfinished_business2 & azalea_town # Deliver the GS Ball to Kurt in Azalea Town
unfinished_business4 = unfinished_business3 & Has("Johto Elite Champion Badge") # Talk to Kurt again after becoming Champion of Johto
unfinished_business5 = unfinished_business4 # Talk to Professor Oak in Azalea Town
unfinished_business6 = unfinished_business5 & ilex_forest # Investigate the shrine in Ilex Forest
spiky_eared_pichu = unfinished_business6 & has_attack(3178500, "Johto") 

unfinished_business7 = spiky_eared_pichu # Defeat the strange Pichu
unfinished_business8 = unfinished_business7 # Talk to Professor Oak in Azalea Town
unfinished_business9 = unfinished_business8 & tohjo_falls # Investigate the Time Distortion in Tohjo Falls
rocket_boss_giovanni = unfinished_business9 & tohjo_falls & has_attack(3459100, "Johto")
unfinished_business10 = rocket_boss_giovanni # Defeat Rocket Boss Giovanni
unfinished_business11 = unfinished_business10 # Talk to Professor Oak in Azalea Town
unfinished_business12 = unfinished_business11 # Investigate the shrine in Ilex Forest
unfinished_business13 = unfinished_business12 # Capture Celebi
unfinished_business14 = unfinished_business13 # Talk to Professor Oak in Azalea Town
completed_unfinished_business = unfinished_business14

silver6 = Has("Johto Elite Champion Badge") & mt_moon & has_attack(3326791, "Kanto")
silver7 = silver6 & indigo_plateau_johto & has_attack(4024754, "Johto")
red = Has("Johto Elite Champion Badge") & mt_silver_clear & has_attack(4149102, "Johto")
youngster_joey = Has("Kanto Elite Champion Badge") & has_seasonal_events & cherrygrove_city & has_attack(548919101828, "Johto")
ash_ketchum_johto = ash_ketchum_kanto & Has("Johto Elite Champion Badge") & johto_route_48 & has_attack(5423120, "Johto")

# Eggs and Stones
can_get_mystery_egg = WorldOptionRule(lambda world: 
    (pewter_city | violet_city)
    & can_get_quest_point & Has("Mystery Egg")
        if world.options.mystery_egg_in_logic.value else False_())
can_get_grass_egg = (lavender_town | azalea_town | can_get_mystery_egg) & can_get_quest_point & Has("Mystery Egg")
can_get_fire_egg = (cinnabar_island | ecruteak_city | can_get_mystery_egg) & can_get_quest_point & Has("Mystery Egg")
can_get_water_egg = (cerulean_city | olivine_city | can_get_mystery_egg) & can_get_quest_point & Has("Mystery Egg")
can_get_electric_egg = (vermilion_city | olivine_city | can_get_mystery_egg) & can_get_quest_point & Has("Mystery Egg")
can_get_fighting_egg = (saffron_city | cianwood_city | can_get_mystery_egg) & can_get_quest_point & Has("Mystery Egg")
can_get_dragon_egg = (fuchsia_city | blackthorn_city | can_get_mystery_egg) & can_get_quest_point & Has("Mystery Egg")

EGG_TYPES = {
    "Grass Egg": can_get_grass_egg,
    "Fire Egg": can_get_fire_egg,
    "Water Egg": can_get_water_egg,
    "Electric Egg": can_get_electric_egg,
    "Fighting Egg": can_get_fighting_egg,
    "Dragon Egg": can_get_dragon_egg,
    "Mystery Egg": can_get_mystery_egg
}

def can_get_egg(egg_type: str):
    """Checks if the player can obtain a specific type of egg."""
    if egg_type not in EGG_TYPES:
        raise ValueError(f"Invalid egg type: {egg_type}")
    return EGG_TYPES[egg_type]


can_get_moon_stone = (saffron_city | cianwood_city) & can_get_quest_point
can_get_leaf_stone = (saffron_city | azalea_town) & can_get_quest_point
can_get_fire_stone = (cinnabar_island | ecruteak_city) & can_get_quest_point
can_get_water_stone = (cerulean_city | olivine_city) & can_get_quest_point
can_get_thunder_stone = (vermilion_city | olivine_city) & can_get_quest_point
can_get_linking_cord = (fuchsia_city | mahogany_town) & can_get_quest_point
can_get_sun_stone = cianwood_city & can_get_quest_point
can_get_soothe_bell = ecruteak_city & can_get_quest_point
can_get_metal_coat = olivine_city & can_get_quest_point
can_get_kings_rock = azalea_town & can_get_quest_point
can_get_upgrade = mahogany_town & can_get_quest_point
can_get_dragon_scale = blackthorn_city & can_get_quest_point
can_get_ice_stone = False_()
can_get_black_glasses = WorldOptionRule(lambda world: Has("Black Glasses") if world.options.include_black_glasses.value else team_rockets_hideout_clear)
can_get_palaeontologist_token = WorldOptionRule(lambda world: Has("Palaeontologist Token") if world.options.include_palaeontologist_token.value else (Has("Explorer Kit") & has_script("Enhanced Auto Mine Script")))
can_get_fossil = Has("Explorer Kit") & has_script("Enhanced Auto Mine Script")
can_get_farm_point = Has("Wailmer Pail")
can_get_contest_token = national_park
can_get_diamond = Has("Explorer Kit") & has_script("Enhanced Auto Mine Script")

can_get_cheri_berry = True_()
can_plant_cheri_berry = BerryRule("Cheri")
can_get_chesto_berry = True_()
can_plant_chesto_berry = BerryRule("Chesto")
can_get_pecha_berry = True_()
can_plant_pecha_berry = BerryRule("Pecha")
can_get_rawst_berry = True_()
can_plant_rawst_berry = BerryRule("Rawst")
can_get_aspear_berry = True_()
can_plant_aspear_berry = BerryRule("Aspear")
can_get_leppa_berry = True_()
can_plant_leppa_berry = BerryRule("Leppa")
can_get_oran_berry = True_()
can_plant_oran_berry = BerryRule("Oran")
can_get_sitrus_berry = True_()
can_plant_sitrus_berry = BerryRule("Sitrus")
has_2_plots = HasGroup("Plot Berries", 1)
has_3_plots = HasGroup("Plot Berries", 2)
has_4_plots = HasGroup("Plot Berries", 3)
has_5_plots = HasGroup("Plot Berries", 4)
has_6_plots = HasGroup("Plot Berries", 5)
has_7_plots = HasGroup("Plot Berries", 6)
has_8_plots = HasGroup("Plot Berries", 7)
has_9_plots = HasGroup("Plot Berries", 8)
has_19_plots = HasGroup("Plot Berries", 18)
has_20_plots = HasGroup("Plot Berries", 19)
has_21_plots = HasGroup("Plot Berries", 20)
has_22_plots = HasGroup("Plot Berries", 21)
has_23_plots = HasGroup("Plot Berries", 22)
has_24_plots = HasGroup("Plot Berries", 23)
has_25_plots = HasGroup("Plot Berries", 24)

can_get_persim_berry = berry_forest_entry | radio_tower_entry | (can_plant_oran_berry & can_plant_pecha_berry) # More locations
can_plant_persim_berry = BerryRule("Persim")
can_get_razz_berry =  berry_forest_entry | safari_zone | radio_tower_entry | (can_plant_cheri_berry & can_plant_leppa_berry) # More locations
can_plant_razz_berry = BerryRule("Razz")
can_get_bluk_berry = berry_forest_entry | radio_tower_entry | (can_plant_chesto_berry & can_plant_leppa_berry) # More locations
can_plant_bluk_berry = BerryRule("Bluk")
can_get_nanab_berry = berry_forest_entry | safari_zone | radio_tower_entry | (can_plant_pecha_berry & can_plant_aspear_berry) # More locations
can_plant_nanab_berry = BerryRule("Nanab")
can_get_wepear_berry = berry_forest_entry | radio_tower_entry | (can_plant_rawst_berry & can_plant_oran_berry) # More locations
can_plant_wepear_berry = BerryRule("Wepear")
can_get_pinap_berry = radio_tower_entry | safari_zone | (can_plant_aspear_berry & can_plant_sitrus_berry) # More locations
can_plant_pinap_berry = BerryRule("Pinap")
can_get_figy_berry = pokemon_mansion_entry | radio_tower_entry | (can_plant_cheri_berry & has_4_plots) # More locations
can_plant_figy_berry = BerryRule("Figy")
can_get_wiki_berry = digletts_cave_entry | radio_tower_entry | (can_plant_chesto_berry & has_4_plots) # More locations
can_plant_wiki_berry = BerryRule("Wiki")
can_get_mago_berry = radio_tower_entry | (can_plant_pecha_berry & has_4_plots) # More locations
can_plant_mago_berry = BerryRule("Mago")
can_get_aguav_berry = radio_tower_entry | (can_plant_rawst_berry & has_4_plots) # More locations
can_plant_aguav_berry = BerryRule("Aguav")
can_get_iapapa_berry = berry_forest_entry | radio_tower_entry | (can_plant_aspear_berry & has_4_plots) # More locations
can_plant_iapapa_berry = BerryRule("Iapapa")
can_get_lum_berry = (
    berry_forest_entry | radio_tower_entry
    | WorldOptionRule(lambda world: make_multi_pokemon_rule(["Mew", "Celebi", "Flowering Celebi", "Grinch Celebi", "Shaymin (Land)", "Shaymin (Sky)",], False, False))
    | (can_plant_sitrus_berry & can_plant_oran_berry & can_plant_aspear_berry & can_plant_leppa_berry & can_plant_pecha_berry & can_plant_rawst_berry & can_plant_chesto_berry & can_plant_cheri_berry) # More locations
)
can_plant_lum_berry = BerryRule("Lum")
can_get_pomeg_berry = can_plant_mago_berry & can_plant_iapapa_berry & has_3_plots
can_plant_pomeg_berry = BerryRule("Pomeg")
can_get_kelpsy_berry = can_plant_chesto_berry & can_plant_persim_berry & has_3_plots # Hoppy Town Fishing Pond
can_plant_kelpsy_berry = BerryRule("Kelpsy")
can_get_qualot_berry = can_plant_pinap_berry & can_plant_mago_berry & has_3_plots # Pinkan Mountain
can_plant_qualot_berry = BerryRule("Qualot")
can_get_hondew_berry = can_plant_aguav_berry & can_plant_figy_berry & can_plant_wiki_berry & has_4_plots # More locations
can_plant_hondew_berry = BerryRule("Hondew")
can_get_grepa_berry = can_plant_figy_berry & can_plant_aguav_berry & has_3_plots
can_plant_grepa_berry = BerryRule("Grepa")
can_get_tamato_berry = can_plant_razz_berry & can_plant_pomeg_berry & has_2_plots # More locations
can_plant_tamato_berry = BerryRule("Tamato")
can_get_cornn_berry = can_plant_leppa_berry & can_plant_bluk_berry & can_plant_wiki_berry & has_4_plots
can_plant_cornn_berry = BerryRule("Cornn")
can_get_magost_berry = can_plant_pecha_berry & can_plant_nanab_berry & can_plant_mago_berry & has_4_plots # Pinkan Mountain
can_plant_magost_berry = BerryRule("Magost")
can_get_rabuta_berry = can_plant_aspear_berry & can_plant_aguav_berry & has_2_plots
can_plant_rabuta_berry = BerryRule("Rabuta")
can_get_nomel_berry = can_plant_pinap_berry & can_plant_wepear_berry & has_3_plots
can_plant_nomel_berry = BerryRule("Nomel")
can_get_spelon_berry = can_plant_tamato_berry & has_9_plots
can_plant_spelon_berry = BerryRule("Spelon")
can_get_pamtre_berry = can_plant_cornn_berry & has_9_plots
can_plant_pamtre_berry = BerryRule("Pamtre")
can_get_watmel_berry = can_plant_magost_berry & has_9_plots # Pinkan Mountain
can_plant_watmel_berry = BerryRule("Watmel")
can_get_durin_berry = can_plant_rabuta_berry & has_9_plots # Hoppy Town Fishing Pond
can_plant_durin_berry = BerryRule("Durin")
can_get_belue_berry = can_plant_nomel_berry & has_9_plots # Hoppy Town Fishing Pond
can_plant_belue_berry = BerryRule("Belue")
can_get_pinkan_berry = can_plant_nanab_berry & can_plant_pecha_berry & can_plant_mago_berry & can_plant_persim_berry & can_plant_qualot_berry & can_plant_magost_berry & can_plant_watmel_berry & has_8_plots
can_plant_pinkan_berry = BerryRule("Pinkan")
can_get_occa_berry = can_plant_razz_berry & can_plant_figy_berry & can_plant_tamato_berry & can_plant_spelon_berry & has_5_plots
can_plant_occa_berry = BerryRule("Occa")
can_get_wacan_berry = can_plant_pinap_berry & can_plant_iapapa_berry & can_plant_qualot_berry & can_plant_grepa_berry & has_5_plots
can_plant_wacan_berry = BerryRule("Wacan")
can_get_rindo_berry = can_plant_figy_berry & can_plant_aguav_berry & has_3_plots
can_plant_rindo_berry = BerryRule("Rindo")
can_get_chople_berry = can_plant_spelon_berry & has_4_plots
can_plant_chople_berry = BerryRule("Chople")
can_get_kebia_berry = can_plant_pamtre_berry & has_4_plots
can_plant_kebia_berry = BerryRule("Kebia")
can_get_shuca_berry = can_plant_watmel_berry & has_4_plots
can_plant_shuca_berry = BerryRule("Shuca")
can_get_coba_berry = can_plant_wiki_berry & can_plant_aguav_berry & has_3_plots | can_plant_chesto_berry & can_plant_aguav_berry & has_3_plots
can_plant_coba_berry = BerryRule("Coba")
can_get_passho_berry = can_plant_chesto_berry & can_plant_oran_berry & can_plant_kelpsy_berry & can_plant_coba_berry & has_5_plots
can_plant_passho_berry = BerryRule("Passho")
can_get_yache_berry = can_plant_passho_berry
can_plant_yache_berry = BerryRule("Yache")
can_get_payapa_berry = can_plant_wiki_berry & can_plant_cornn_berry & can_plant_bluk_berry & can_plant_pamtre_berry & has_5_plots
can_plant_payapa_berry = BerryRule("Payapa")
can_get_tanga_berry = can_plant_rindo_berry & has_9_plots
can_plant_tanga_berry = BerryRule("Tanga")
can_get_charti_berry = can_plant_cornn_berry & has_4_plots
can_plant_charti_berry = BerryRule("Charti")
can_get_kasib_berry = (HasGroup("Fourth Gen Berries", 1) | HasGroup("Fifth Gen Berries", 1)) & can_plant_cheri_berry
can_plant_kasib_berry = BerryRule("Kasib")
can_get_haban_berry = can_plant_occa_berry & can_plant_passho_berry & can_plant_rindo_berry & can_plant_wacan_berry & has_5_plots
can_plant_haban_berry = BerryRule("Haban")
can_get_colbur_berry = can_plant_rabuta_berry & can_plant_kasib_berry & can_plant_payapa_berry & has_4_plots
can_plant_colbur_berry = BerryRule("Colbur")
can_get_babiri_berry = can_plant_charti_berry & can_plant_shuca_berry & has_9_plots
can_plant_babiri_berry = BerryRule("Babiri")
can_get_chilan_berry = can_plant_chople_berry & has_4_plots
can_plant_chilan_berry = BerryRule("Chilan")
can_get_roseli_berry = can_plant_mago_berry & can_plant_magost_berry & can_plant_nanab_berry & can_plant_watmel_berry & has_5_plots
can_plant_roseli_berry = BerryRule("Roseli")
can_get_snover_berry = can_plant_babiri_berry & has_21_plots
can_plant_snover_berry = BerryRule("Snover")
can_get_micle_berry = can_plant_pamtre_berry & has_21_plots
can_plant_micle_berry = BerryRule("Micle")
can_get_custap_berry = Has("Watmel Berry Unlock") & ((can_plant_watmel_berry & has_21_plots) | (can_plant_pinkan_berry & has_19_plots))
can_plant_custap_berry = BerryRule("Custap")
can_get_jaboca_berry = can_plant_durin_berry & has_21_plots
can_plant_jaboca_berry = BerryRule("Jaboca")
can_get_rowap_berry = can_plant_belue_berry & has_21_plots
can_plant_rowap_berry = BerryRule("Rowap")
can_get_liechi_berry = can_plant_passho_berry & has_23_plots # Hoenn Questline
can_plant_liechi_berry = BerryRule("Liechi")
can_get_ganlon_berry = can_plant_shuca_berry & has_23_plots # Hoenn Questline
can_plant_ganlon_berry = BerryRule("Ganlon")
can_get_salac_berry = can_plant_coba_berry & has_23_plots # Hoenn Questline
can_plant_salac_berry = BerryRule("Salac")
can_get_kee_berry = can_plant_liechi_berry & can_plant_ganlon_berry & has_3_plots # needs Hoenn Quest Berries
can_plant_kee_berry = BerryRule("Kee")
can_get_petaya_berry = can_plant_kasib_berry & can_plant_payapa_berry & can_plant_yache_berry & can_plant_shuca_berry & can_plant_wacan_berry & can_plant_chople_berry & can_plant_coba_berry & can_plant_kebia_berry & can_plant_haban_berry & can_plant_colbur_berry & can_plant_babiri_berry & can_plant_charti_berry & can_plant_tanga_berry & can_plant_occa_berry & can_plant_rindo_berry & can_plant_passho_berry & can_plant_roseli_berry & can_plant_chilan_berry & has_25_plots
can_plant_petaya_berry = BerryRule("Petaya")
can_get_maranga_berry = can_plant_salac_berry & can_plant_petaya_berry & has_3_plots # needs Hoenn Quest Berries
can_plant_maranga_berry = BerryRule("Maranga")
can_get_apicot_berry = can_plant_chilan_berry & has_23_plots # Sinnoh QuestLine
can_plant_apicot_berry = BerryRule("Apicot")
can_get_lansat_berry = can_plant_roseli_berry & has_23_plots # Sinnoh QuestLine
can_plant_lansat_berry = BerryRule("Lansat")

def enigma_berry_rule(world: "PokeclickerWorld") -> Rule:
    rule = has_9_plots
    for berry in world.enigma_berries:
        rule &= BerryRule(berry)
    return rule

can_get_enigma_berry = WorldOptionRule(enigma_berry_rule)
can_plant_enigma_berry = BerryRule("Enigma")
can_get_starf_berry = can_plant_roseli_berry & has_22_plots | can_plant_haban_berry & can_plant_enigma_berry & has_22_plots
can_plant_starf_berry = BerryRule("Starf")
can_get_hopo_berry = False_()
can_plant_hopo_berry = BerryRule("Hopo")

def has_berry(berry: str):
    """Checks if the player can obtain a specific berry."""
    return BerryRule(berry)

plot_berries = ["Cheri", "Chesto", "Pecha", "Rawst", "Aspear", "Leppa", "Oran", "Sitrus", "Persim", "Razz", "Bluk", "Nanab", "Wepear", "Pinap", "Figy", "Wiki", "Mago", "Aguav", "Iapapa", "Lum", "Pomeg", "Kelpsy", "Qualot", "Hondew"]
cheri_rule = has_berry("Cheri")
def all_plots_unlocked():
    rule = True_()
    for berry in plot_berries:
        rule &= has_berry(berry)
    return rule

can_get_normal_gems = Has("Gem Case")
can_get_fire_gems = Has("Gem Case") & (pokemon_mansion_entry | CanReachLocation("Blaine") | kanto_route_8)
can_get_water_gems = Has("Gem Case") & (cerulean_city | CanReachLocation("Misty") | ((Has("Super Rod") | has_seasonal_events) & kanto_route_22))
can_get_electric_gems = Has("Gem Case") & (power_plant_entry | CanReachLocation("Lt. Surge"))
can_get_grass_gems = Has("Gem Case") & (kanto_route_24 | CanReachLocation("Erika"))
can_get_ice_gems = Has("Gem Case") & (seafoam_islands_entry | ice_path_entry | CanReachLocation("Pryce") | CanReachLocation("Lorelei"))
can_get_fighting_gems = Has("Gem Case") & (CanReachLocation("Bruno") | CanReachLocation("Chuck"))
can_get_poison_gems = Has("Gem Case") & (viridian_forest_entry | CanReachLocation("Koga"))
can_get_ground_gems = Has("Gem Case") & (digletts_cave_entry | CanReachLocation("Giovanni"))
can_get_flying_gems = Has("Gem Case") & (kanto_route_1 | CanReachLocation("Falkner"))
can_get_psychic_gems = Has("Gem Case") & (kanto_route_24 | CanReachLocation("Sabrina"))
can_get_bug_gems = Has("Gem Case") & (viridian_forest_entry | CanReachLocation("Bugsy"))
can_get_rock_gems = Has("Gem Case") & (mt_moon_entry | CanReachLocation("Brock"))
can_get_ghost_gems = Has("Gem Case") & (pokemon_tower_entry | CanReachLocation("Morty") | CanReachLocation("Agatha"))
can_get_dragon_gems = Has("Gem Case") & (blackthorn_city | CanReachLocation("Clair"))
can_get_dark_gems = Has("Gem Case") & (johto_route_42 | CanReachLocation("Karen"))
can_get_steel_gems = Has("Gem Case") & (power_plant_entry | CanReachLocation("Jasmine"))
can_get_fairy_gems = Has("Gem Case") & mt_moon_entry


ITEM_TYPES = {
    "Moon Stone": can_get_moon_stone,
    "Leaf Stone": can_get_leaf_stone,
    "Fire Stone": can_get_fire_stone,
    "Water Stone": can_get_water_stone,
    "Thunder Stone": can_get_thunder_stone,
    "Linking Cord": can_get_linking_cord,
    "Sun Stone": can_get_sun_stone,
    "Soothe Bell": can_get_soothe_bell,
    "Metal Coat": can_get_metal_coat,
    "Kings Rock": can_get_kings_rock,
    "Upgrade": can_get_upgrade,
    "Dragon Scale": can_get_dragon_scale,
    "Ice Stone": can_get_ice_stone,
    "Gracidea": False_(),
    "Black Glasses": can_get_black_glasses,
    "Pinkan Berry": False_(),
    "Palaeontologist Token": can_get_palaeontologist_token,
    "Helix Fossil": Has("Kanto") & can_get_fossil,
    "Dome Fossil": Has("Kanto") & can_get_fossil,
    "Old Amber": Has("Kanto") & can_get_fossil,
    "Root Fossil": Has("Hoenn") & can_get_fossil,
    "Claw Fossil": Has("Hoenn") & can_get_fossil,
    "Snover Berry": can_plant_babiri_berry & has_20_plots,
    "Skull Fossil": Has("Sinnoh") & can_get_fossil,
    "Armor Fossil": Has("Sinnoh") & can_get_fossil,
    "Odd Keystone": False_(),
    "Meadow Plate": False_(),
    "Pixie Plate": False_(),
    "Cover Fossil": Has("Unova") & can_get_fossil,
    "Plume Fossil": Has("Unova") & can_get_fossil,
    "Red Shard": False_(),
    "Yellow Shard": False_(),
    "Green Shard": False_(),
    "Blue Shard": False_(),
    "Grey Shard": False_(),
    "Purple Shard": False_(),
    "Ochre Shard": False_(),
    "Black Shard": False_(),
    "Crimson Shard": False_(),
    "Lime Shard": False_(),
    "White Shard": False_(),
    "Pink Shard": False_(),
    'Jaw Fossil': Has("Kalos") & can_get_fossil,
    'Sail Fossil': Has("Kalos") & can_get_fossil,
    'Fossilized Bird': Has("Galar") & can_get_fossil,
    'Fossilized Drake': Has("Galar") & can_get_fossil,
    'Fossilized Fish': Has("Galar") & can_get_fossil,
    'Fossilized Dino': Has("Galar") & can_get_fossil,
    "money": True_(),
    "dungeonToken": False_(),
    "questPoint": can_get_quest_point,
    'farmPoint': can_get_farm_point,
    'diamond': can_get_diamond,
    'contestToken': can_get_contest_token,
    'battlePoint': False_(),
    'Normal Gems': can_get_normal_gems,
    'Water Gems': can_get_water_gems,
    'Fire Gems': can_get_fire_gems,
    'Grass Gems': can_get_grass_gems,
    'Electric Gems': can_get_electric_gems,
    'Fighting Gems': can_get_fighting_gems,
    'Psychic Gems': can_get_psychic_gems,
    'Poison Gems': can_get_poison_gems,
    'Ground Gems': can_get_ground_gems,
    'Flying Gems': can_get_flying_gems,
    'Rock Gems': can_get_rock_gems,
    'Bug Gems': can_get_bug_gems,
    'Ice Gems': can_get_ice_gems,
    'Ghost Gems': can_get_ghost_gems,
    'Dragon Gems': can_get_dragon_gems,
    'Dark Gems': can_get_dark_gems,
    'Steel Gems': can_get_steel_gems,
    'Fairy Gems': can_get_fairy_gems,
    'Relic Gold': has_seasonal_events,
    'Cheri': True_(),
    'Chesto': True_(),
    'Pecha': True_(),
    'Rawst': True_(),
    'Aspear': True_(),
    'Leppa': True_(),
    'Oran': True_(),
    'Sitrus': True_(),
    'Persim': can_get_persim_berry,
    'Razz': can_get_razz_berry,
    'Bluk': can_get_bluk_berry,
    'Nanab': can_get_nanab_berry,
    'Wepear': can_get_wepear_berry,
    'Pinap': can_get_pinap_berry,
    'Figy': can_get_figy_berry,
    'Wiki': can_get_wiki_berry,
    'Mago': can_get_mago_berry,
    'Aguav': can_get_aguav_berry,
    'Iapapa': can_get_iapapa_berry,
    'Lum': can_get_lum_berry,
    'Pomeg': can_get_pomeg_berry,
    'Kelpsy': can_get_kelpsy_berry, # Hoppy Town Fishing Pond
    'Qualot': can_get_qualot_berry, # Pinkan Mountain
    'Hondew': can_get_hondew_berry, # More locationss
    'Grepa': can_get_grepa_berry,
    'Tamato': can_get_tamato_berry, # More locations
    'Cornn': can_get_cornn_berry,
    'Magost': can_get_magost_berry,
    'Rabuta': can_get_rabuta_berry,
    'Nomel': can_get_nomel_berry,
    'Spelon': can_get_spelon_berry,
    'Pamtre': can_get_pamtre_berry,
    'Watmel': can_get_watmel_berry,
    'Durin': can_get_durin_berry,
    'Belue': can_get_belue_berry,
    'Pinkan': can_get_pinkan_berry,
    'Occa': can_get_occa_berry,
    'Passho': can_get_passho_berry,
    'Wacan': can_get_wacan_berry,
    'Rindo': can_get_rindo_berry,
    'Yache': can_get_yache_berry,
    'Chople': can_get_chople_berry,
    'Kebia': can_get_kebia_berry,
    'Shuca': can_get_shuca_berry,
    'Coba': can_get_coba_berry,
    'Payapa': can_get_payapa_berry,
    'Tanga': can_get_tanga_berry,
    'Charti': can_get_charti_berry,
    'Kasib': can_get_kasib_berry,
    'Haban': can_get_haban_berry,
    'Colbur': can_get_colbur_berry,
    'Babiri': can_get_babiri_berry,
    'Chilan': can_get_chilan_berry,
    'Roseli': can_get_roseli_berry,
    'Snover': can_get_snover_berry,
    'Micle': can_get_micle_berry,
    'Custap': can_get_custap_berry,
    'Jaboca': can_get_jaboca_berry,
    'Rowap': can_get_rowap_berry,
    'Kee': can_get_kee_berry,
    'Maranga': can_get_maranga_berry,
    'Liechi': can_get_liechi_berry,
    'Ganlon': can_get_ganlon_berry,
    'Salac': can_get_salac_berry,
    'Petaya': can_get_petaya_berry,
    'Apicot': can_get_apicot_berry,
    'Lansat': can_get_lansat_berry,
    'Starf': can_get_starf_berry,
    'Enigma': can_get_enigma_berry,
    'Hopo': can_get_hopo_berry,
}

def can_get_item(item_type: str):
    """Checks if the player can obtain a specific item."""
    if item_type not in ITEM_TYPES:
        raise ValueError(f"Invalid item type: {item_type}")
    return ITEM_TYPES[item_type]

# Questlines
tutorial_quests0 = True_()  # defeat starter
tutorial_quests1 = tutorial_quests0 # catch a pokemon
tutorial_quests2 = tutorial_quests1 & kanto_route_2  # Kill 10 on Route 2
tutorial_quests3 = tutorial_quests2 & pallet_town  # Say bye to mom
can_buy_pokeballs = viridian_city | pewter_city | cerulean_city | vermilion_city | lavender_town | celadon_city | saffron_city | fuchsia_city | cinnabar_island | one_island | two_island | three_island | cherrygrove_city | violet_city | azalea_town | goldenrod_city | ecruteak_city | olivine_city | cianwood_city | mahogany_town | blackthorn_city
tutorial_quests4 = tutorial_quests3 & can_buy_pokeballs  # Buy 10 pokeballs
tutorial_quests5 = tutorial_quests4 & viridian_city  # talk to old man in viridian city
tutorial_quests6 = tutorial_quests5 & make_pokemon_rule("Pidgey", allow_breed=False)  # catch 5 pidgeys
tutorial_quests7 = tutorial_quests6 & Has("Dungeon Ticket")  # get dungeon ticket
tutorial_quests8 = tutorial_quests7 & viridian_forest_clear  # Clear Viridian Forest
completed_tutorial_quests = tutorial_quests8 & pewter_city & has_attack(2092, "Kanto")  # Beat Brock


started_mining_expedition = fuchsia_city & has_attack(137100, "Kanto")  # Beat Koga
mining_expedition0 = started_mining_expedition & Has("Explorer Kit")
mining_expedition1 = mining_expedition0 & has_script("Enhanced Auto Mine Script")
completed_mining_expedition = mining_expedition1


started_bills_grandpa_treasure_hunt = pallet_town & kanto_route_25
bills_grandpa_treasure_hunt0 = started_bills_grandpa_treasure_hunt & bills_house
bills_grandpa_treasure_hunt1 = bills_grandpa_treasure_hunt0 & make_pokemon_rule("Jigglypuff", allow_breed=False)
bills_grandpa_treasure_hunt2 = bills_grandpa_treasure_hunt1 & make_pokemon_rule("Oddish", allow_breed=False)
bills_grandpa_treasure_hunt3 = bills_grandpa_treasure_hunt2 & make_pokemon_rule("Staryu", allow_breed=False)
bills_grandpa_treasure_hunt4 = bills_grandpa_treasure_hunt3 & make_pokemon_rule("Growlithe", allow_breed=False)
bills_grandpa_treasure_hunt5 = bills_grandpa_treasure_hunt4 & make_pokemon_rule("Pikachu", allow_breed=False)
completed_bills_grandpa_treasure_hunt = bills_grandpa_treasure_hunt5 & has_attack(525000, "Kanto")
bills_grandpa = completed_bills_grandpa_treasure_hunt

started_persons_of_interest = completed_team_rocket
persons_of_interest0 = started_persons_of_interest & saffron_city
persons_of_interest1 = started_persons_of_interest & pewter_city
completed_persons_of_interest = persons_of_interest1

started_sick_ampharos = ecruteak_city & Has("Plain Badge") & has_attack(517000, "Johto")
sick_ampharos0 = started_sick_ampharos & olivine_lighthouse_clear
sick_ampharos1 = sick_ampharos0 # Talk to Jasmine in the lighthouse
sick_ampharos2 = sick_ampharos1 & cianwood_city # Talk to the Pharmacist in Cianwood City
sick_ampharos3 = sick_ampharos2 & has_attack(360000, "Johto", 30) #  Defeat Chuck
sick_ampharos4 = sick_ampharos3 # Talk to the Pharmacist again
sick_ampharos5 = sick_ampharos4 # Give Amphy the Medicine
sick_ampharos6 = sick_ampharos5 # Talk to Jasmine
completed_sick_ampharos = sick_ampharos6

rainbow_guardian1 = kimono_girls # Defeat the Kimono Girls
rainbow_guardian2 = rainbow_guardian1 & make_pokemon_rule("Ho-Oh", allow_breed=False) # Catch Ho-Oh
completed_rainbow_guardian = rainbow_guardian2

started_how_blue_mouse = has_seasonal_events & any_bulletin_board()
how_blue_mouse = started_how_blue_mouse & make_pokemon_rule("Marill", allow_breed=False)
completed_how_blue_mouse = how_blue_mouse

started_egg_hunt = has_seasonal_events & any_bulletin_board()
egg_hunt0 = started_egg_hunt & viridian_forest & dungeon_attack_needed(102, 300000, True, "Kanto") # Defeat the Egg Pokemon in Viridian Forest
egg_hunt1 = egg_hunt0 & ilex_forest & dungeon_attack_needed(82200, 900000, True, "Johto") # Defeat the Egg Pokemon in Ilex Forest
egg_hunt2 = egg_hunt1 #& petalburg_woods & dungeon_attack_needed(380000, 2700000, True, "Hoenn") # Defeat the Egg Pokemon in Petalburg Woods
egg_hunt3 = egg_hunt2 # Talk to the Egg Hunter in Petalburg Woods
completed_egg_hunt = egg_hunt3

# Special Conditions
any_kanto_route = (
    kanto_route_1 | kanto_route_2 | kanto_route_3 |
    kanto_route_4 | kanto_route_5 | kanto_route_6 |
    kanto_route_7 | kanto_route_8 | kanto_route_9 |
    kanto_route_10 | kanto_route_11 | kanto_route_12 |
    kanto_route_13 | kanto_route_14 | kanto_route_15 |
    kanto_route_16 | kanto_route_17 | kanto_route_18 |
    kanto_route_19 | kanto_route_20 | kanto_route_21 |
    kanto_route_22 | kanto_route_23 | kanto_route_24 |
    kanto_route_25
)

any_sevii123_route = (
    treasure_beach | kindle_road |
    cape_brink | bond_bridge
)

# any_sevii4567_route = (
#     five_isle_meadow | memorial_pillar |
#     water_labyrinth | resort_gorgeous |
#     water_path | green_path |
#     outcast_island | ruin_valley |
#     canyon_entrance | sevault_canyon |
#     valencia_island | pinkan_forest |
#     pinkan_plains
# )

any_johto_route = (
    johto_route_29 | johto_route_30 | johto_route_31 |
    johto_route_32 | johto_route_33 | johto_route_34 |
    johto_route_35 | johto_route_36 | johto_route_37 |
    johto_route_38 | johto_route_39 | johto_route_40 |
    johto_route_41 | johto_route_42 | johto_route_43 |
    johto_route_44 | johto_route_45 | johto_route_46 |
    johto_route_47 | johto_route_48 | johto_route_26 |
    johto_route_27 | johto_route_28
)

# any_hoenn_route = (
#     hoenn_route_101 | hoenn_route_102 | hoenn_route_103 |
#     hoenn_route_104 | hoenn_route_105 | hoenn_route_106 |
#     hoenn_route_107 | hoenn_route_108 | hoenn_route_109 |
#     hoenn_route_110 | hoenn_route_111 | hoenn_route_112 |
#     hoenn_route_113 | hoenn_route_114 | hoenn_route_115 |
#     hoenn_route_116 | hoenn_route_117 | hoenn_route_118 |
#     hoenn_route_119 | hoenn_route_120 | hoenn_route_121 |
#     hoenn_route_122 | hoenn_route_123 | hoenn_route_124 |
#     hoenn_route_125 | hoenn_route_126 | hoenn_route_127 |
#     hoenn_route_128 | hoenn_route_129 | hoenn_route_130 |
#     hoenn_route_131 | hoenn_route_132 | hoenn_route_133 |
#     hoenn_route_134 | rock_poke_spot | oasis_poke_spot | cave_poke_spot
# )

starter_pokemon = WorldOptionRule(lambda world: True_() if world.options.starter_logic.value else False_())
kanto_starter = starter_pokemon


# def sevii_roamer(world: World, state: CollectionState):
#     """Checks if the Sevii roamers are in logic."""
#     has_champion_badge = state.has("Elite Orange Champion Badge", world.player)
#     return has_champion_badge and six_island(world, state)


ROAMER_REGIONS = {
    "Kanto": kanto_roamer,
    "Johto": johto_roamer,
}

def roamer(region: str):
    """Checks if the roamer in the specified region is in logic."""
    if region not in ROAMER_REGIONS:
        return False_()
    return ROAMER_REGIONS[region]

SAFARI_REGIONS = {
    "Kanto": safari_zone,
    "Johto": national_park,
}

def region_safari(region: str):
    """Checks if the region safari zone is in logic."""
    if region not in SAFARI_REGIONS:
        return False_()
    return SAFARI_REGIONS[region]

def get_pirate_treasure_map_dungeon():
    from .dungeon_data import DUNGEON_RULES

    return WorldOptionRule(
        lambda world: DUNGEON_RULES[
            functionify(world.pirate_treasure_map_dungeon)
        ]["clear"]
    )
