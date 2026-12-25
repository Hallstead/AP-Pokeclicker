import copy

from rule_builder.rules import Rule

from . import items, locations
from .misc_functions import get_random_pirate_treasure_map_dungeon


def generate_early(world):
    slot_data = getattr(world.multiworld, "re_gen_passthrough", {}).get(world.game, {})
    for key, value in slot_data.items():
        if key in world.options_dataclass.type_hints:
            option = getattr(world.options, key)
            setattr(world.options, key, option.from_any(value))

    # Generation mutates this data per player, so each world needs its own copy rather than the shared class attributes.
    world.location_data = copy.deepcopy(locations.location_data)
    world.item_table = copy.deepcopy(items.item_table)
    world.location_id_to_alias = {}
    world.berry_rule_cache: dict[str, Rule.Resolved] = {}
    world.wanderer_rule_cache: dict[tuple[str, ...], Rule.Resolved] = {}
    world.attack_rule_cache: dict[tuple[int, str, int], Rule.Resolved] = {}
    world.dungeon_attack_rule_cache: dict[tuple[int, int, bool, str], Rule.Resolved] = {}
    world.attack_dependency_cache: dict[str, tuple[str, ...]] = {}

    if "pirate_treasure_map_dungeon" in slot_data:
        world.pirate_treasure_map_dungeon = slot_data["pirate_treasure_map_dungeon"]
    else:
        world.pirate_treasure_map_dungeon = get_random_pirate_treasure_map_dungeon(world)

    if world.options.berry_sanity.value == 0: # off
        world.options.berry_generations.value = 5 # All Berries
        world.options.berry_mutations_included.value = 1

    if world.options.berry_mutations_included.value == 0:
        world.options.plots_needed_to_wander.value = min(world.options.plots_needed_to_wander.value, 21)

    # Enigma Berry selection
    if "enigma_berries" in slot_data:
        world.enigma_berries = slot_data["enigma_berries"]
    else:
        berry_list = [
            item.removesuffix(" Berry Unlock")
            for group in ("Third Gen Berries", "Fourth Gen Berries")
            for item in world.item_name_groups[group]
            if item.endswith(" Berry Unlock")
        ]
        # Remove problematic or not implemented berries
        berry_list.remove("Occa")
        berry_list.remove("Kebia")
        berry_list.remove("Colbur")
        berry_list.remove("Babiri")
        berry_list.remove("Pinkan") # Not implemented
        # randomly pick 4 berries from the list repeats are allowed.
        world.enigma_berries = [world.random.choice(berry_list) for _ in range(4)]
