from collections.abc import Mapping
from typing import Any
from dataclasses import dataclass, fields


# Imports of base Archipelago modules must be absolute.
# from worlds.AutoWorld import World
from rule_builder.cached_world import CachedRuleBuilderWorld
from rule_builder.rules import Rule

# Imports of your world's files must be relative.
from . import generate_basic, items, locations, regions, rules, web_world
from . import options as pokeclicker_options  # rename due to a name conflict with World.options
from .misc_functions import get_random_pirate_treasure_map_dungeon

import copy

# APQuest will go through all the parts of the world api one step at a time,
# with many examples and comments across multiple files.
# If you'd rather read one continuous document, or just like reading multiple sources,
# we also have this document specifying the entire world api:
# https://github.com/ArchipelagoMW/Archipelago/blob/main/docs/world%20api.md


# The world class is the heart and soul of an apworld implementation.
# It holds all the data and functions required to build the world and submit it to the multiworld generator.
# You could have all your world code in just this one class, but for readability and better structure,
# it is common to split up world functionality into multiple files.
# This implementation in particular has the following additional files, each covering one topic:
# regions.py, locations.py, rules.py, items.py, options.py and web_world.py.
# It is recommended that you read these in that specific order, then come back to the world class.
class PokeclickerWorld(CachedRuleBuilderWorld):  # Instead of World
    """
    APQuest is a minimal 8bit-era inspired adventure game with grid-like movement.
    Good games don't need more than six checks.
    """
    rule_caching_enabled = True

    debug = False

    # The docstring should contain a description of the game, to be displayed on the WebHost.

    # You must override the "game" field to say the name of the game.
    game = "Pokeclicker"

    # The WebWorld is a definition class that governs how this world will be displayed on the website.
    web = web_world.PokeclickerWebWorld()

    # This is how we associate the options defined in our options.py with our world.
    # (Note: options.py has been imported as "pokeclicker_options" at the top of this file to avoid a name conflict)
    options_dataclass = pokeclicker_options.PokeclickerOptions
    options: pokeclicker_options.PokeclickerOptions  # Common mistake: This has to be a colon (:), not an equals sign (=).

    # Our world class must have a static location_name_to_id and item_name_to_id defined.
    # We define these in regions.py and items.py respectively, so we just set them here.
    item_name_to_id = copy.deepcopy(items.item_name_to_id)
    item_name_groups = copy.deepcopy(items.item_groups)
    location_name_groups = copy.deepcopy(locations.location_name_groups)
    location_data = copy.deepcopy(locations.location_data)
    location_name_to_id = {name: location.id for name, location in location_data.items()}
    location_id_to_alias = {}
    item_table = copy.deepcopy(items.item_table)
    ut_can_gen_without_yaml = True

    # There is always one region that the generator starts from & assumes you can always go back to.
    # This defaults to "Menu", but you can change it by overriding origin_region_name.
    origin_region_name = "Route 1"

    # Our world class must have certain functions ("steps") that get called during generation.
    # The main ones are: create_regions, set_rules, create_items.
    # For better structure and readability, we put each of these in their own file.
    def generate_early(self) -> None:
        slot_data = getattr(self.multiworld, "re_gen_passthrough", {}).get(self.game, {})
        for key, value in slot_data.items():
            if key in self.options_dataclass.type_hints:
                option = getattr(self.options, key)
                setattr(self.options, key, option.from_any(value))

        # Generation mutates this data per player, so each world needs its own copy rather than the shared class attributes.
        self.location_data = copy.deepcopy(locations.location_data)
        self.item_table = copy.deepcopy(items.item_table)
        self.location_id_to_alias = {}
        self.berry_rule_cache: dict[str, Rule.Resolved] = {}
        self.wanderer_rule_cache: dict[tuple[str, ...], Rule.Resolved] = {}

        if "pirate_treasure_map_dungeon" in slot_data:
            self.pirate_treasure_map_dungeon = slot_data["pirate_treasure_map_dungeon"]
        else:
            self.pirate_treasure_map_dungeon = get_random_pirate_treasure_map_dungeon(self)

        if self.options.berry_sanity.value == 0:
            self.options.berry_generations.value = 5
            self.options.berry_mutations_included.value = 1

        if self.options.berry_mutations_included.value == 0:
            self.options.plots_needed_to_wander.value = min(self.options.plots_needed_to_wander.value, 21)


    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)
        items.handle_goal(self)
        if self.debug:
            items.debug(self)
        items.set_place_items(self)
        items.pre_place_items(self)

    def generate_basic(self):
        pass
        

    # Our world class must also have a create_item function that can create any one of our items by name at any time.
    # We also put this in a different file, the same one that create_items is in.
    def create_item(self, name: str) -> items.PokeclickerItem:
        return items.create_item_with_correct_classification(self, name)

    # For features such as item links and panic-method start inventory, AP may ask your world to create extra filler.
    # The way it does this is by calling get_filler_item_name.
    # For this purpose, your world *must* have at least one infinitely repeatable item (usually filler).
    # You must override this function and return this infinitely repeatable item's name.
    # In our case, we defined a function called get_random_filler_item_name for this purpose in our items.py.
    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)

    # There may be data that the game client will need to modify the behavior of the game.
    # This is what slot_data exists for. Upon every client connection, the slot's slot_data is sent to the client.
    # slot_data is just a dictionary using basic types, that will be converted to json when sent to the client.
    def fill_slot_data(self) -> Mapping[str, Any]:
        # If you need access to the player's chosen options on the client side, there is a helper for that.
        slot_data = self.options.as_dict(
            # *attribute_names
            "goal",
            "dexsanity",
            "include_alt_pokemon",
            "badge_randomization",
            "use_scripts",
            "include_scripts_as_items",
            "disable_scripts_by_name",
            "progressive_autoclicker",
            "auto_clicker_interval_size",
            "auto_clicker_num_intervals",
            "progressive_auto_safari_zone",
            "include_seasonal_events",
            "include_codes_as_items",
            "include_palaeontologist_token",
            "include_black_glasses",
            "oak_item_level_sanity",
            "shiny_charm_included",
            "hatchery_needed_for_shiny_charm",
            "questline_sanity",
            "berry_sanity",
            "berry_mutations_included",
            "berry_generations",

            "starting_safari_level",
            "starting_underground_level",
            "roaming_encounter_multiplier_starting_value",
            "roaming_encounter_multiplier_ending_value",
            "roaming_encounter_multiplier_route",
            "pokedollar_multiplier_starting_value",
            "pokedollar_multiplier_ending_value",
            "dungeon_token_multiplier_starting_value",
            "dungeon_token_multiplier_ending_value",
            "quest_point_multiplier_starting_value",
            "quest_point_multiplier_ending_value",
            "diamond_multiplier_starting_value",
            "diamond_multiplier_ending_value",
            "farm_point_multiplier_starting_value",
            "farm_point_multiplier_ending_value",
            "contest_token_multiplier_starting_value",
            "contest_token_multiplier_ending_value",
            "exp_multiplier_starting_value",
            "exp_multiplier_ending_value",
            "egg_step_multiplier_starting_value",
            "egg_step_multiplier_ending_value",
            "wanderer_appearance_multiplier_starting_value",
            "wanderer_appearance_multiplier_ending_value",
            "wanderer_base_catch_rate",

            "starter_logic",
            "early_town_map",
            "early_dungeon_ticket",
            "mystery_egg_in_logic",
            "clicks_per_second",
            "dungeon_logic",
            "safari_zone_logic",
            "wanderers_in_logic",
            "plots_needed_to_wander",
            
            "regional_attack_debuff",
            "require_complete_pokedex",
            "no_click_attack",
            "no_battle_items",
            "no_master_balls",
            "no_oak_items",
            "no_gem_upgrades",
            "no_vitamins",
            # "slow_evs",
            "real_evolution",
        )
        slot_data["pirate_treasure_map_dungeon"] = self.pirate_treasure_map_dungeon
        
        slot_data["event_location_counts"] = {
            'lunar_new_year': 0,
            'hoopa_day': 0,
            'easter': 0,
            'golden_week': 0,
            'flying_pikachu': 2,
            'mewtwo_strikes_back': 13,
            'pirates_life': 4,
            'halloween': 5,
            'lets_go': 2,
            'christmas': 9,
        }
        return slot_data

    @staticmethod
    def interpret_slot_data(slot_data: dict[str, Any]) -> dict[str, Any]:
        return slot_data
