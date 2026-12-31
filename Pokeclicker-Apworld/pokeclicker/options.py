from dataclasses import dataclass

from Options import Choice, OptionGroup, OptionSet, PerGameCommonOptions, StartInventoryPool, Range, Toggle, TextChoice

# In this file, we define the options the player can pick.
# The most common types of options are Toggle, Range and Choice.

# Options will be in the game's template yaml.
# They will be represented by checkboxes, sliders etc. on the game's options page on the website.
# (Note: Options can also be made invisible from either of these places by overriding Option.visibility.
#  APQuest doesn't have an example of this, but this can be used for secret / hidden / advanced options.)

# For further reading on options, you can also read the Options API Document:
# https://github.com/ArchipelagoMW/Archipelago/blob/main/docs/options%20api.md


# The first type of Option we'll discuss is the Toggle.
# A toggle is an option that can either be on or off. This will be represented by a checkbox on the website.
# The default for a toggle is "off".
# If you want a toggle to be on by default, you can use the "DefaultOnToggle" class instead of the "Toggle" class.
class Goal(Choice):
    """
    What is the goal of the game?
    """
    display_name = "Goal"

    option_travel_to_johto = 0
    option_travel_to_hoenn = 1

    default = option_travel_to_hoenn

class Dexsanity(Choice):
    """
    Pokemon join the pool of locations and items.
    With this enabled, capturing all Pokemon before traveling to the next region is logically required.
    
    None: Pokemon are not locations, and catching a Pokemon gives that Pokemon.
    Shuffled per Region: Pokemon locations are shuffled within each region. This is the region required to capture the Pokemon.
        For example Kanto Pokemon that cannot normally be caught until reaching Hoenn will be shuffled with Hoenn Pokemon.
    Shuffled: Pokemon locations contain Pokemon from any region.
    Full: All Pokemon are randomized into the item pool.
    """
    display_name = "Dexsanity"
    
    option_none = 0
    # option_locations_only = 1
    option_shuffled_per_region = 2
    option_shuffled = 3
    option_full = 4

    default = option_none

class IncludeAltPokemon(Toggle):
    """
    With this enabled, alternate forms of Pokemon will be included in the randomization pool.
    This does nothing if dexsanity is set to none.
    """
    display_name = "Include Alt Pokemon Forms"
    default = True

class BadgeRandomization(Choice):
    """
    This option sets how badges are randomized.
    None: Badges are placed in their vanilla locations. This option leads to more vanilla progression.
    Full: Badges are put into the item pool with everything else.
    """
    display_name = "Badge Randomization"

    option_none = 0
    option_full = 2

    default = option_none

class UseScripts(Toggle):
    """
    Should QoL scripts be enabled?
    """
    display_name = "Enable QoL Scripts"
    default = False

class IncludeScriptsAsItems(Toggle):
    """
    Are the scripts included as items in the randomization pool?
    Setting this option requires you to find the scripts as items before they can be used.
    This does nothing if use_scripts is false.
    """
    display_name = "Include QoL Scripts in the Itempool"
    default = False

class DisableScriptsByName(OptionSet):
    """
    Disable the named QoL scripts, including their progressive variants.
    Disabled scripts are neither placed in the item pool nor given at the start.
    Disabling scripts required by logic may make locations unreachable.
    Script names:
    - Auto Battle Items Script
    - Catch Filter Fantasia Script
    - Enhanced Auto Clicker Script
    - Enhanced Auto Hatchery Script
    - Enhanced Auto Mine Script
    - Simple Auto Farmer Script
    - Auto Quest Completer Script
    - Auto Safari Zone Script
    - Catch Speed Adjuster Script
    - Infinite Seasonal Events Script
    - Oak Items Unlimited Script
    - Simple Weather Changer Script
    """
    display_name = "Disable Scripts by Name"
    default = []
    valid_keys = [
        "Auto Battle Items Script",
        "Catch Filter Fantasia Script",
        "Enhanced Auto Clicker Script",
        "Enhanced Auto Hatchery Script",
        "Enhanced Auto Mine Script",
        "Simple Auto Farmer Script",
        "Auto Quest Completer Script",
        "Auto Safari Zone Script",
        "Catch Speed Adjuster Script",
        "Infinite Seasonal Events Script",
        "Oak Items Unlimited Script",
        "Simple Weather Changer Script",
    ]

class ProgressiveAutoClicker(Toggle):
    """
    Should the Auto Clicker speed be progressive?
    With this enabled, The first Progressive Auto Clicker Script unlocks the Auto Clicker script,
    and each Progressive Auto Clicker Script you find after will increase your clicks/second
    by the Auto Clicker Interval Size to a maximum of Auto Clicker Interval Size * Auto Clicker Number of Intervals.
    This does nothing if use_scripts is false.
    """
    display_name = "Progressive Auto Clicker"
    default = False

class AutoClickerIntervalSize(Range):
    """
    Sets the interval size for the Auto Clicker Script.
    This determines how many clicks/second each "Progressive Auto Clicker Script" increases.
    """
    display_name = "Auto Clicker Interval Size"

    range_start = 1
    range_end = 25
    default = 20

class AutoClickerNumIntervals(Range):
    """
    Sets the number of intervals for the Auto Clicker Script Slider.
    This also determines how many Progressive Auto Clicker Script items are included in the pool.
    This, combined with the Auto Clicker Interval Size, determines the max click speed for the Auto Clicker Script.
        Max Click Speed = interval_size * num_intervals
    """
    display_name = "Auto Clicker Number of Intervals"

    range_start = 1
    range_end = 20
    default = 5

class ProgressiveAutoSafariZone(Toggle):
    """
    Should the Auto Safari Zone speed be progressive?
    With this enabled, The first Enhanced Auto Safari Zone unlocks the Auto Safari Zone,
    and each Enhanced Auto Safari Zone you find after will increase your Animation speed a bit.
    This does nothing if use_scripts is false.
    """
    display_name = "Progressive Auto Safari Zone"
    default = False

class IncludeSeasonalEvents(Toggle):
    """
    Are Seasonal Event locations and Pokemon included in the pool?
    If this is enabled, but use_scripts is disabled, the Event Calendar will be added to the pool.
    Event activation costs are dependant on the overall number of locations in each event.
    """
    display_name = "Include Seasonal Event Locations and Pokemon"
    default = True

class IncludeCodesAsItems(Toggle):
    """
    Should the codes be included as items in the item pool?
    With this enabled, the input to enter codes manually will be disabled.
    """
    display_name = "Include Redeemable and Discord Codes as Items"
    default = False

class IncludePalaeontologistToken(Toggle):
    """
    Should a Palaeontologist Token be included in the item pool?
    With this enabled, a Palaeontologist Token will be available and logically required to trade for Pikachu (Palaeontologist) on Cinnabar Island.
    """
    display_name = "Include a Palaeontologist Token in the Pool"
    default = False

class IncludeBlackGlasses(Toggle):
    """
    Should a pair of Black Glasses be included as an item in the item pool?
    With this enabled, the Black Glasses will be available and logically required, so you will not need to grind for the rare loot.
    """
    display_name = "Include a Black Glasses in the Pool"
    default = False

class Mapsanity(Choice):
    """
    This option adds all map locations to the item pool.
    Instead of unlocking their normal map locations, when you would unlock a route or town, it instead sends a check to the server.
    None: This option is disabled, and map location unlock as normal
    Shuffled: Map locations are shuffled amongst themselves.
    Full: Map locations are added to the item pool with everything else
    """
    display_name = "Mapsanity"
    option_none = 0
    option_shuffled = 1
    option_full = 2
    default = option_none

class OakItemLevelSanity(Toggle):
    """
    Should Oak Item level purchases be included in the location pool?
    """
    display_name = "Oak Item Level Locations"
    default = False

class ShinyCharmIncluded(Toggle):
    """
    Does that include the Shiny Charm level Locations?
    This does nothing if Oak Item Level locations are disabled.
    """
    display_name = "Include a Shiny Charm in the Pool"
    default = False

class HatcheryNeededForShinyCharm(Toggle):
    """
    Should the Hatchery be logically required for Shiny Charm level locations?
    This does nothing if Oak Item Level locations or Shiny Charm level locations are disabled.
    """
    display_name = "Require the Hatchery for Shiny Charm Levels"
    default = False

class QuestlineSanity(Choice):
    """
    Should questlines be included in the location pool?
    """
    display_name = "Questline Locations"
    option_none = 0
    option_questline_steps = 1
    option_complete_questlines = 2
    option_both = 3
    default = option_none

class BerrySanity(Toggle):
    """
    With this enabled, finding new berries sends a location, and berry unlock items are added to
        the pool. You will be able to collect berries as you find them, but you will not be able
        to plant them until they are unlocked.
    """
    display_name = "Berry Sanity"
    default = False

class BerryMutationsIncluded(Toggle):
    """
    Should berry mutations be expecited in logic as a way to get berries?
    This does nothing if Berry Items are disabled.
    """
    display_name = "Include Berry Mutations as a Way to get Berries"
    default = False

class BerryGenerations(Choice):
    """
    Which generations of berries should be included?
    Assume generations beneath the selected generation are included as well.
    This does nothing if Berry Items are disabled.
    """
    display_name = "Berry Generations to Include"
    option_first_gen_berries = 1
    option_second_gen_berries = 2
    option_third_gen_berries = 3
    option_fourth_gen_berries = 4
    option_all = 5
    default = option_second_gen_berries


class StartingSafariLevel(Range):
    """
    Sets the starting level for the Safari Zone.
    """
    display_name = "Starting Safari Level"
    range_start = 1
    range_end = 40
    default = 1

class StartingUndergroundLevel(Range):
    """
    Sets the starting level for the Underground.
    """
    display_name = "Starting Underground Level"
    range_start = 0
    range_end = 60
    default = 0

class RoamingEncounterMultiplierStartingValue(Range):
    """
    The starting value for the Roaming Encounter Chance multiplier.
    If this and the ending value are the same, there will be no progressive items for this multiplier.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    Higher values make roaming Pokemon appear more frequently on that route.
        If the multiplier is set to 137, roaming pokemon will appear roughly 5-10% of encounters,
            depending on where the boosted route is.
        To activate this multipier in a given region, talk to that region's Roamer NPC after defeating the champion.
    """
    display_name = "Roaming Encounter Chance Multiplier Starting Value"
    range_start = 1
    range_end = 150
    default = 2

class RoamingEncounterMultiplierEndingValue(Range):
    """
    The ending value for the Roaming Encounter Chance multiplier.
    If this and the starting value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    Higher values make roaming Pokemon appear more frequently on that route.
    If the multiplier is set to 137, roaming pokemon will appear roughly 5-10% of encounters,
        depending on where the boosted route is.
    To activate this multipier in a given region, talk to that region's Roamer NPC after defeating the champion.
    """
    display_name = "Roaming Encounter Chance Multiplier Ending Value"
    range_start = 1
    range_end = 150
    default = 2

class RoamingEncounterMultiplierRoute(Toggle):
    """
    Should the roaming encounter rate multiplier apply to the boosted route only?
    With this enabled, only the boosted route will have increased roaming encounter rates.
    With this disabled, all routes will have increased roaming encounter rates,
       but the boosted route will still have the highest rate.
    """
    display_name = "Roaming Encounter Chance Multiplier Only For Boosted Route"
    default = True

class PokedollarMultiplierStartingValue(Range):
    """
    A multiplier for the amount of Pokedollars earned from all sources.
    """
    display_name = "Pokedollar Multiplier Starting Value"
    range_start = 1
    range_end = 10
    default = 1

class PokedollarMultiplierEndingValue(Range):
    """
    The ending value for the Pokedollar multiplier.
    If this and the starting value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Pokedollar Multiplier Ending Value"
    range_start = 1
    range_end = 10
    default = 1

class DungeonTokenMultiplierStartingValue(Range):
    """
    The starting value for the Dungeon Token multiplier.
    If this and the ending value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Dungeon Token Multiplier Starting Value"
    range_start = 1
    range_end = 10
    default = 1

class DungeonTokenMultiplierEndingValue(Range):
    """
    The ending value for the Dungeon Token multiplier.
    If this and the starting value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Dungeon Token Multiplier Ending Value"
    range_start = 1
    range_end = 10
    default = 1
    
class QuestPointMultiplierStartingValue(Range):
    """
    The starting value for the Quest Point multiplier.
    If this and the ending value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Quest Point Multiplier Starting Value"
    range_start = 1
    range_end = 10
    default = 1

class QuestPointMultiplierEndingValue(Range):
    """
    The ending value for the Quest Point multiplier.
    If this and the starting value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Quest Point Multiplier Ending Value"
    range_start = 1
    range_end = 10
    default = 1

class DiamondMultiplierStartingValue(Range):
    """
    The starting value for the Diamond multiplier.
    If this and the ending value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Diamond Multiplier Starting Value"
    range_start = 1
    range_end = 10
    default = 1

class DiamondMultiplierEndingValue(Range):
    """
    The ending value for the Diamond multiplier.
    If this and the starting value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Diamond Multiplier Ending Value"
    range_start = 1
    range_end = 10
    default = 1

class FarmPointMultiplierStartingValue(Range):
    """
    The starting value for the Farm Point multiplier.
    If this and the ending value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Farm Point Multiplier Starting Value"
    range_start = 1
    range_end = 10
    default = 1

class FarmPointMultiplierEndingValue(Range):
    """
    The ending value for the Farm Point multiplier.
    If this and the starting value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Farm Point Multiplier Ending Value"
    range_start = 1
    range_end = 10
    default = 1

class BattlePointMultiplierStartingValue(Range):
    """
    The starting value for the Battle Point multiplier.
    If this and the ending value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Battle Point Multiplier Starting Value"
    range_start = 1
    range_end = 10
    default = 1

class BattlePointMultiplierEndingValue(Range):
    """
    The ending value for the Battle Point multiplier.
    If this and the starting value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Battle Point Multiplier Ending Value"
    range_start = 1
    range_end = 10
    default = 1

class ContestTokenMultiplierStartingValue(Range):
    """
    The starting value for the Contest Token multiplier.
    If this and the ending value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Contest Token Multiplier Starting Value"
    range_start = 1
    range_end = 10
    default = 1

class ContestTokenMultiplierEndingValue(Range):
    """
    The ending value for the Contest Token multiplier.
    If this and the starting value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Contest Token Multiplier Ending Value"
    range_start = 1
    range_end = 10
    default = 1

class ExpMultiplierStartingValue(Range):
    """
    The starting value for the Exp multiplier.
    If this and the ending value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Exp Multiplier Starting Value"
    range_start = 1
    range_end = 10
    default = 1

class ExpMultiplierEndingValue(Range):
    """
    The ending value for the Exp multiplier.
    If this and the starting value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Exp Multiplier Ending Value"
    range_start = 1
    range_end = 10
    default = 1

class EggStepMultiplierStartingValue(Range):
    """
    The starting value for the Egg Step multiplier.
    If this and the ending value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Egg Step Multiplier Starting Value"
    range_start = 1
    range_end = 10
    default = 1

class EggStepMultiplierEndingValue(Range):
    """
    The ending value for the Egg Step multiplier.
    If this and the starting value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Egg Step Multiplier Ending Value"
    range_start = 1
    range_end = 10
    default = 1
    
class WandererAppearanceMultiplierStartingValue(Range):
    """
    The starting value for the Wanderer Appearance multiplier.
    If this and the ending value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Wanderer Appearance Multiplier Starting Value"
    range_start = 1
    range_end = 10
    default = 1

class WandererAppearanceMultiplierEndingValue(Range):
    """
    The ending value for the Wanderer Appearance multiplier.
    If this and the starting value are the same, the multiplier will not change during play.
    If the ending value is higher, each step adds a Progressive item that increases the multiplier by 1. If it is lower, each step adds a Regressive item that decreases it by 1.
    """
    display_name = "Wanderer Appearance Multiplier Ending Value"
    range_start = 1
    range_end = 10
    default = 1

class WandererBaseCatchRate(Range):
    """
    Sets the base chance to catch a Wanderer.
    100 would be a guaranteed catch. 0 uses the default catch rate from the game.
    """
    display_name = "Wanderer Base Catch Rate"
    range_start = 0
    range_end = 100
    default = 0

class PlotsNeededToWander(Range):
    """
    Sets the minimum number of farm plots logically needed for a Wandering pokemon to be in logic.
    """
    display_name = "Plots Needed For Wandering Pokemon to be in Logic"
    range_start = 1
    range_end = 25
    default = 1


class StarterLogic(Toggle):
    """
    Are starter Pokemon considered in logic at the beginning of the region?
    With this enabled, you would be expected to reset the game to obtain all the starters.
    This does nothing if dexsanity is set to None.
    """
    display_name = "Include Starter Selection In Logic"
    default = False

class EarlyTownMap(Toggle):
    """
    Determines if the Town Map is forced early.
    """
    display_name = "Early Town Map"
    default = False

class EarlyDungeonTicket(Toggle):
    """
    Determines if a Dungeon Ticket is forced early.
    """
    display_name = "Early Dungeon Ticket"
    default = False

class MysteryEggInLogic(Toggle):
    """
    Are Mystery Eggs considered in logic for obtaining Pokemon?
    """
    display_name = "Mystery Egg Counts For Egg Logic"
    default = False

class ClicksPerSecond(Range):
    """
    Sets the assumed clicks per second for the player.
    This affects the logic for attack needed for the player to be expected to defeat dungeons and gym leaders.
    It is recommended to check your clicks per second rate with an online CPS tester to ensure you can click as fast as your setting.
    """
    display_name = "Your Average Clicks Per Second"
    range_start = 1
    range_end = 20
    default = 5

class DungeonLogic(Choice):
    """
    This option determines how much attack power is needed to reliably find and catch a dungeon Pokemon.
    Early: Dungeons and their Pokemon are brought into logic if you can clear only one or two dungeon spaces for the event that the Pokemon/boss is one of them. This option is much more RNG dependant.
    Half: Dungeons and their Pokemon are brought into logic if you can clear about half the dungeon spaces for the event that the Pokemon/boss is one of them.
    All: Dungeons and their Pokemon assume you must be able to fully clear the dungeon to be in logic.
    """
    display_name = "How Much of a Dungeon is Expected to be Clearable to find the Boss"
    option_none = 0
    option_half = 1
    option_full = 2
    default = 1

class SafariZoneLogic(Toggle):
    """
    Is the Auto Safari Zone script logically required to obtain Pokemon in the Safari Zone?
    This does nothing if use_scripts or include_scripts_as_items are false.
    """
    display_name = "Auto Safari Zone Script Required for Safari Pokemon Logic"
    default = False

class WanderersInLogic(Toggle):
    """
    Are Wanderers considered in logic for obtaining Pokemon?
    This will remove wandering in the farm from logic.
    It does not remove those Pokemon from the pool, unless wandering is the only way to get that pokemon.
    """
    display_name = "Include Farm Wandering Logic"
    default = False

class SelfBreedingInLogic(Toggle):
    """
    Should a Pokemon be expected to breed in the Hatchery to count the catch?
    """
    display_name = "Include Breeding for Self-Capture Logic"
    default = False

class PokeballsAutoCatch(Toggle):
    """
    Should Pokeballs have 100% catch rate?
    In essence they would function as Master Balls.
    """
    display_name = "Pokeballs Have 100% Catch Rate"
    default = False

class GemUpgradeSanity(Toggle):
    """
    Gem Upgrades are added as locations.
    This does nothing if the No Gem Upgrades Challenge is active.
    """
    display_name = "Gem Upgrade Locations"
    default = False

class GemLevelsIncluded(Range):
    """
    The number of levels of each type's Gem Upgrade to include as locations.
    """
    display_name = "Gem Upgrade Levels to Include"
    range_start = 1
    range_end = 10
    default = 10

class RegionalAttackDebuff(Toggle):
    """
    Lowers Pokemon attack based on native region and highest-reached region.
    """
    display_name = "Regional Attack Debuff"
    default = True

class RequireCompletePokedex(Toggle):
    """
    Requires a complete regional Pokedex before moving on to the next region.
    """
    display_name = "Require Complete Pokedex"
    default = True

class NoClickAttack(Toggle):
    """
    Disables the ability to use Click Attacks.
    """
    display_name = "No Click Attack"
    default = False

class NoBattleItems(Toggle):
    """
    Disables the usage of Battle Items.
    At this time, Battle Items are not factored into the apworld logic.
    """
    display_name = "No Battle Items"
    default = False

class NoMasterBalls(Toggle):
    """
    Disables the usage of Master Balls.
    """
    display_name = "No Master Balls"
    default = False

class NoOakItems(Toggle):
    """
    Disables the usage of all Oak Items.
    """
    display_name = "No Oak Items"
    default = False

class NoGemUpgrades(Toggle):
    """
    Disables the usage of Gems to increase type effectiveness.
    At this time, Gems are not factored into the apworld logic.
    """
    display_name = "No Gem Upgrades"
    default = False

class NoVitamins(Toggle):
    """
    Disables the usage of Vitamins.
    At this time, Vitamins are not factored into the apworld logic.
    """
    display_name = "No Vitamins"
    default = False

class SlowEVs(Toggle):
    """
    Gain EVs 10x slower.
    """
    display_name = "Slow EVs"
    default = False

class RealEvolution(Toggle):
    """
    Your Pokémon go away when they evolve.
    At this time, Real Evolution is not factored into the apworld logic.
    It is recommended to disable the Require Complete Pokedex option when using Real Evolution.
    -Enable at your own risk-

    """
    display_name = "Real Evolution"
    default = False

class ShinySanity(Toggle):
    """
    Adds Shiny Pokémon as separate location and checks.
    This requires Dexsanity to be enabled.
    """
    display_name = "Shiny Sanity"
    default = False

class ShinyPokemonRequireHatchery(Toggle):
    """
    Requires Shiny Pokémon to be hatched from the Hatchery.
    """
    display_name = "Shiny Pokémon Require Hatchery"
    default = True

class ShinyPokemonRequireShinyCharm(Toggle):
    """
    Requires the Shiny Charm to obtain Shiny Pokémon.
    """
    display_name = "Shiny Pokémon Require Shiny Charm"
    default = True

class ShiniesWithNormalPokemon(Toggle):
    """
    Are Shinies counted as normal Pokémon for randomization?
    This mostly only affects when Dexsanity is set to Shuffled instead of Off or Full.
    If this is enabled, Shiny Pokémon are included in the same selection pool as normal Pokémon, when preassigning them to locations.
    Otherwise, they will still follow the same randomization rules as dexsanity, but only among shiny locations.
    This does nothing if Dexsanity is set to Off or Full.
    """
    display_name = "Are Shinies counted as normal Pokémon for randomization?"
    default = False

# We must now define a dataclass inheriting from PerGameCommonOptions that we put all our options in.
# This is in the format "option_name_in_snake_case: OptionClassName".
@dataclass
class PokeclickerOptions(PerGameCommonOptions):
    start_inventory_from_pool: StartInventoryPool
    goal: Goal
    dexsanity: Dexsanity
    include_alt_pokemon: IncludeAltPokemon
    badge_randomization: BadgeRandomization
    use_scripts: UseScripts
    include_scripts_as_items: IncludeScriptsAsItems
    disable_scripts_by_name: DisableScriptsByName
    progressive_autoclicker: ProgressiveAutoClicker
    auto_clicker_interval_size: AutoClickerIntervalSize
    auto_clicker_num_intervals: AutoClickerNumIntervals
    progressive_auto_safari_zone: ProgressiveAutoSafariZone
    include_seasonal_events: IncludeSeasonalEvents
    include_codes_as_items: IncludeCodesAsItems
    include_palaeontologist_token: IncludePalaeontologistToken
    include_black_glasses: IncludeBlackGlasses
    oak_item_level_sanity: OakItemLevelSanity
    shiny_charm_included: ShinyCharmIncluded
    hatchery_needed_for_shiny_charm: HatcheryNeededForShinyCharm
    questline_sanity: QuestlineSanity
    berry_sanity: BerrySanity
    berry_mutations_included: BerryMutationsIncluded
    berry_generations: BerryGenerations
    starting_safari_level: StartingSafariLevel
    starting_underground_level: StartingUndergroundLevel

    roaming_encounter_multiplier_starting_value: RoamingEncounterMultiplierStartingValue
    roaming_encounter_multiplier_ending_value: RoamingEncounterMultiplierEndingValue
    roaming_encounter_multiplier_route: RoamingEncounterMultiplierRoute
    pokedollar_multiplier_starting_value: PokedollarMultiplierStartingValue
    pokedollar_multiplier_ending_value: PokedollarMultiplierEndingValue
    dungeon_token_multiplier_starting_value: DungeonTokenMultiplierStartingValue
    dungeon_token_multiplier_ending_value: DungeonTokenMultiplierEndingValue
    quest_point_multiplier_starting_value: QuestPointMultiplierStartingValue
    quest_point_multiplier_ending_value: QuestPointMultiplierEndingValue
    diamond_multiplier_starting_value: DiamondMultiplierStartingValue
    diamond_multiplier_ending_value: DiamondMultiplierEndingValue
    farm_point_multiplier_starting_value: FarmPointMultiplierStartingValue
    farm_point_multiplier_ending_value: FarmPointMultiplierEndingValue
    contest_token_multiplier_starting_value: ContestTokenMultiplierStartingValue
    contest_token_multiplier_ending_value: ContestTokenMultiplierEndingValue
    # battle_point_multiplier_starting_value: BattlePointMultiplierStartingValue
    # battle_point_multiplier_ending_value: BattlePointMultiplierEndingValue
    exp_multiplier_starting_value: ExpMultiplierStartingValue
    exp_multiplier_ending_value: ExpMultiplierEndingValue
    egg_step_multiplier_starting_value: EggStepMultiplierStartingValue
    egg_step_multiplier_ending_value: EggStepMultiplierEndingValue
    wanderer_appearance_multiplier_starting_value: WandererAppearanceMultiplierStartingValue
    wanderer_appearance_multiplier_ending_value: WandererAppearanceMultiplierEndingValue
    wanderer_base_catch_rate: WandererBaseCatchRate

    starter_logic: StarterLogic
    early_town_map: EarlyTownMap
    early_dungeon_ticket: EarlyDungeonTicket
    mystery_egg_in_logic: MysteryEggInLogic
    clicks_per_second: ClicksPerSecond
    dungeon_logic: DungeonLogic
    safari_zone_logic: SafariZoneLogic
    wanderers_in_logic: WanderersInLogic
    plots_needed_to_wander: PlotsNeededToWander
    self_breeding_in_logic: SelfBreedingInLogic
    pokeballs_auto_catch: PokeballsAutoCatch
    gem_upgrade_sanity: GemUpgradeSanity
    gem_upgrade_levels_included: GemLevelsIncluded

    regional_attack_debuff: RegionalAttackDebuff
    require_complete_pokedex: RequireCompletePokedex
    no_click_attack: NoClickAttack
    no_battle_items: NoBattleItems
    no_master_balls: NoMasterBalls
    no_oak_items: NoOakItems
    no_gem_upgrades: NoGemUpgrades
    no_vitamins: NoVitamins
    # slow_evs: SlowEVs
    real_evolution: RealEvolution

    shiny_sanity: ShinySanity
    shiny_pokemon_require_hatchery: ShinyPokemonRequireHatchery
    shiny_pokemon_require_shiny_charm: ShinyPokemonRequireShinyCharm
    shinies_with_normal_pokemon: ShiniesWithNormalPokemon


# If we want to group our options by similar type, we can do so as well. This looks nice on the website.
option_groups = [
    OptionGroup(
        "Game Options",
        [Goal, BadgeRandomization, IncludeSeasonalEvents, StartingUndergroundLevel, StartingSafariLevel],
    ),
    OptionGroup(
        "QoL Script Settings",
        [UseScripts, IncludeScriptsAsItems, DisableScriptsByName, ProgressiveAutoClicker, AutoClickerIntervalSize, AutoClickerNumIntervals, ProgressiveAutoSafariZone, SafariZoneLogic],
    ),
    OptionGroup(
        "Dexsanity Options",
        [Dexsanity, IncludeAltPokemon, ShinySanity, ShinyPokemonRequireHatchery, ShinyPokemonRequireShinyCharm, ShiniesWithNormalPokemon],
    ),
    OptionGroup(
        "Oak Item Level Sanity Options",
        [OakItemLevelSanity, ShinyCharmIncluded, HatcheryNeededForShinyCharm],
    ),
    OptionGroup(
        "QuestlineSanity Options",
        [QuestlineSanity],
    ),
    OptionGroup(
        "BerrySanity Options",
        [BerrySanity, BerryMutationsIncluded, BerryGenerations],
    ),
    OptionGroup(
        "Farm Wanderer Options",
        [WanderersInLogic, WandererAppearanceMultiplierStartingValue, WandererAppearanceMultiplierEndingValue, WandererBaseCatchRate, PlotsNeededToWander],
    ),
    OptionGroup(
        "GemSanity Options",
        [GemUpgradeSanity, GemLevelsIncluded],
    ),
    OptionGroup(
        "Multiplier Options",
        [PokedollarMultiplierStartingValue, PokedollarMultiplierEndingValue, DungeonTokenMultiplierStartingValue, DungeonTokenMultiplierEndingValue, QuestPointMultiplierStartingValue, QuestPointMultiplierEndingValue, DiamondMultiplierStartingValue, DiamondMultiplierEndingValue, FarmPointMultiplierStartingValue, FarmPointMultiplierEndingValue, ContestTokenMultiplierStartingValue, ContestTokenMultiplierEndingValue, ExpMultiplierStartingValue, ExpMultiplierEndingValue, EggStepMultiplierStartingValue, EggStepMultiplierEndingValue, RoamingEncounterMultiplierStartingValue, RoamingEncounterMultiplierEndingValue, RoamingEncounterMultiplierRoute],
        # [WandererAppearanceMultiplier, WandererBaseCatchRate],
    ),
    OptionGroup(
        "Item Options",
        [EarlyTownMap, EarlyDungeonTicket, IncludeCodesAsItems, IncludePalaeontologistToken, IncludeBlackGlasses, PokeballsAutoCatch]
    ),
    OptionGroup(
        "Other Logic Options",
        [StarterLogic, MysteryEggInLogic, SelfBreedingInLogic, ClicksPerSecond, DungeonLogic],
    ),
    OptionGroup(
        "Challenges",
        [RegionalAttackDebuff, RequireCompletePokedex, NoClickAttack, NoBattleItems, NoMasterBalls, NoOakItems, NoGemUpgrades, NoVitamins, # SlowEVs,
        RealEvolution],
    )
]

# Finally, we can define some option presets if we want the player to be able to quickly choose a specific "mode".
option_presets = {
    # "boring": {
    #     "hard_mode": False,
    #     "hammer": False,
    #     "extra_starting_chest": False,
    #     "start_with_one_confetti_cannon": False,
    #     "trap_chance": 0,
    #     "confetti_explosiveness": ConfettiExplosiveness.range_start,
    #     "player_sprite": PlayerSprite.option_human,
    # },
    # "the true way to play": {
    #     "hard_mode": True,
    #     "hammer": True,
    #     "extra_starting_chest": True,
    #     "start_with_one_confetti_cannon": True,
    #     "trap_chance": 50,
    #     "confetti_explosiveness": ConfettiExplosiveness.range_end,
    #     "player_sprite": PlayerSprite.option_duck,
    # },
}
