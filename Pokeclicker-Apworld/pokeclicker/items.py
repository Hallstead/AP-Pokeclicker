from __future__ import annotations

from math import floor
from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification
from worlds.pokeclicker import world
from . import Helpers
from worlds.generic.Rules import forbid_items_for_player

if TYPE_CHECKING:
    from .world import PokeclickerWorld

class ItemData:
    def __init__(self, item_id, classification, groups=[], count=1):
        self.groups = groups
        self.classification = classification
        self.id = item_id
        self.count = count


item_table = {
    "Tutorial Complete": ItemData(None, ItemClassification.progression),
    "Kanto": ItemData(None, ItemClassification.progression),
    "Johto": ItemData(None, ItemClassification.progression),

    # Key Items
    "Town Map": ItemData(1, ItemClassification.progression, ['Key Items']),
    "Dungeon Ticket": ItemData(2, ItemClassification.progression, ['Key Items']),
    "Mystery Egg": ItemData(3, ItemClassification.progression, ['Key Items']),
    "Wailmer Pail": ItemData(4, ItemClassification.progression, ['Key Items']),
    "Super Rod": ItemData(5, ItemClassification.progression, ['Key Items']),
    "Safari Ticket": ItemData(6, ItemClassification.progression, ['Key Items']),
    "Explorer Kit": ItemData(7, ItemClassification.progression, ['Key Items']),
    "Gem Case": ItemData(8, ItemClassification.useful, ['Key Items']),
    "Holo Caster": ItemData(9, ItemClassification.useful, ['Key Items']),
    # "Eon Ticket": ItemData(10, ItemClassification.progression, ['Key Items']),
    "Event Calendar": ItemData(11, ItemClassification.progression, ['Key Items', "Event Calendar"]),
    # "DNA Splicers": ItemData(12, ItemClassification.progression, ['Key Items']),
    # "Reins of Unity": ItemData(13, ItemClassification.progression, ['Key Items']),
    # "Pokerus Virus": ItemData(14, ItemClassification.progression, ['Key Items']),

    # Oak Items
    "Magic Ball": ItemData(101, ItemClassification.useful, ['Oak Items']),
    "Amulet Coin": ItemData(102, ItemClassification.useful, ['Oak Items']),
    "Rocky Helmet": ItemData(103, ItemClassification.useful, ['Oak Items']),
    "EXP Share": ItemData(104, ItemClassification.useful, ['Oak Items']),
    "Sprayduck": ItemData(105, ItemClassification.useful, ['Oak Items']),
    "Shiny Charm": ItemData(106, ItemClassification.useful, ['Oak Items']),
    "Magma Stone": ItemData(107, ItemClassification.useful, ['Oak Items']),
    "Cell Battery": ItemData(108, ItemClassification.useful, ['Oak Items']),
    "Explosive Charge": ItemData(109, ItemClassification.useful, ['Oak Items']),
    "Treasure Scanner": ItemData(110, ItemClassification.useful, ['Oak Items']),
    "Squirtbottle": ItemData(111, ItemClassification.useful, ['Oak Items', 'Johto']),
    # "Sprinklotad": ItemData(112, ItemClassification.useful, ['Oak Items']),

    # Scripts
    "Auto Battle Items Script": ItemData(201, ItemClassification.useful, ['Scripts']),
    "Catch Filter Fantasia Script": ItemData(202, ItemClassification.useful, ['Scripts']),
    "Enhanced Auto Clicker Script": ItemData(203, ItemClassification.progression, ['Scripts', 'Not Progressive Auto Clicker']),
    "Progressive Auto Clicker Script": ItemData(204, ItemClassification.progression, ['Scripts', 'Progressive Auto Clicker'], 5),
    "Enhanced Auto Hatchery Script": ItemData(205, ItemClassification.useful, ['Scripts']),
    "Enhanced Auto Mine Script": ItemData(206, ItemClassification.progression, ['Scripts']),
    "Simple Auto Farmer Script": ItemData(207, ItemClassification.useful, ['Scripts']),
    "Auto Quest Completer Script": ItemData(208, ItemClassification.useful, ['Scripts']),
    "Auto Safari Zone Script": ItemData(209, ItemClassification.progression, ['Scripts', 'Not Progressive Safari Zone']),
    "Progressive Auto Safari Zone Script": ItemData(210, ItemClassification.progression, ['Scripts', 'Progressive Safari Zone'], 5),
    "Catch Speed Adjuster Script": ItemData(211, ItemClassification.useful, ['Scripts']),
    "Infinite Seasonal Events Script": ItemData(212, ItemClassification.progression, ['Scripts', 'Seasonal Events']),
    "Oak Items Unlimited Script": ItemData(213, ItemClassification.useful, ['Scripts']),
    "Simple Weather Changer Script": ItemData(214, ItemClassification.useful, ['Scripts']),

    # Badges
    "Boulder Badge": ItemData(301, ItemClassification.progression, ['Badges', "Kanto Gym Badges", "Kanto Badges"]),
    "Cascade Badge": ItemData(302, ItemClassification.progression, ['Badges', "Kanto Gym Badges", "Kanto Badges"]),
    "Thunder Badge": ItemData(303, ItemClassification.progression, ['Badges', "Kanto Gym Badges", "Kanto Badges"]),
    "Rainbow Badge": ItemData(304, ItemClassification.progression, ['Badges', "Kanto Gym Badges", "Kanto Badges"]),
    "Marsh Badge": ItemData(305, ItemClassification.progression, ['Badges', "Kanto Gym Badges", "Kanto Badges"]),
    "Soul Badge": ItemData(306, ItemClassification.progression, ['Badges', "Kanto Gym Badges", "Kanto Badges"]),
    "Volcano Badge": ItemData(307, ItemClassification.progression, ['Badges', "Kanto Gym Badges", "Kanto Badges"]),
    "Earth Badge": ItemData(308, ItemClassification.progression, ['Badges', "Kanto Gym Badges", "Kanto Badges"]),
    "Kanto Elite Lorelei Badge": ItemData(309, ItemClassification.progression, ['Badges', 'Kanto Elite Badges', "Kanto Badges"]),
    "Kanto Elite Bruno Badge": ItemData(310, ItemClassification.progression, ['Badges', 'Kanto Elite Badges', "Kanto Badges"]),
    "Kanto Elite Agatha Badge": ItemData(311, ItemClassification.progression, ['Badges', 'Kanto Elite Badges', "Kanto Badges"]),
    "Kanto Elite Lance Badge": ItemData(312, ItemClassification.progression, ['Badges', 'Kanto Elite Badges', "Kanto Badges"]),
    "Kanto Elite Champion Badge": ItemData(313, ItemClassification.progression, ['Badges', 'Kanto Elite Badges', "Kanto Badges"]),

    "Zephyr Badge": ItemData(314, ItemClassification.progression, ["Badges", "Johto Gym Badges", "Johto Badges"]),
    "Hive Badge": ItemData(315, ItemClassification.progression, ["Badges", "Johto Gym Badges", "Johto Badges"]),
    "Plain Badge": ItemData(316, ItemClassification.progression, ["Badges", "Johto Gym Badges", "Johto Badges"]),
    "Fog Badge": ItemData(317, ItemClassification.progression, ["Badges", "Johto Gym Badges", "Johto Badges"]),
    "Storm Badge": ItemData(318, ItemClassification.progression, ["Badges", "Johto Gym Badges", "Johto Badges"]),
    "Mineral Badge": ItemData(319, ItemClassification.progression, ["Badges", "Johto Gym Badges", "Johto Badges"]),
    "Glacier Badge": ItemData(320, ItemClassification.progression, ["Badges", "Johto Gym Badges", "Johto Badges"]),
    "Rising Badge": ItemData(321, ItemClassification.progression, ["Badges", "Johto Gym Badges", "Johto Badges"]),
    "Johto Elite Will Badge": ItemData(322, ItemClassification.progression, ["Badges", "Johto Elite Badges", "Johto Badges"]),
    "Johto Elite Koga Badge": ItemData(323, ItemClassification.progression, ["Badges", "Johto Elite Badges", "Johto Badges"]),
    "Johto Elite Bruno Badge": ItemData(324, ItemClassification.progression, ["Badges", "Johto Elite Badges", "Johto Badges"]),
    "Johto Elite Karen Badge": ItemData(325, ItemClassification.progression, ["Badges", "Johto Elite Badges", "Johto Badges"]),
    "Johto Elite Champion Badge": ItemData(326, ItemClassification.progression, ["Badges", "Johto Elite Badges", "Johto Badges"]),

    # Extras
    "Progressive Pokeball": ItemData(501, ItemClassification.progression, ['Shop', 'Not Implemented'], 3),
    "Extra Egg Slot": ItemData(502, ItemClassification.useful, ['Extra Slots'], 4),
    "Primary Egg Slot": ItemData(503, ItemClassification.useful, ['Extra Slots', 'Not Implemented']),
    "Palaeontologist Token": ItemData(504, ItemClassification.progression, ['Palaeontologist']),
    "Black Glasses": ItemData(505, ItemClassification.progression, ['Squirtle Squad', 'Johto']),
    "Progressive Roaming Encounter Multiplier": ItemData(506, ItemClassification.useful, ['Progressive Roaming Encounter Multiplier']),
    "Trap: Regressive Roaming Encounter Multiplier": ItemData(507, ItemClassification.trap, ['Regressive Roaming Encounter Multiplier']),
    "Progressive Pokedollar Multiplier": ItemData(508, ItemClassification.useful, ['Progressive Pokedollar Multiplier']),
    "Trap: Regressive Pokedollar Multiplier": ItemData(509, ItemClassification.trap, ['Regressive Pokedollar Multiplier']),
    "Progressive Dungeon Token Multiplier": ItemData(510, ItemClassification.useful, ['Progressive Dungeon Token Multiplier']),
    "Trap: Regressive Dungeon Token Multiplier": ItemData(511, ItemClassification.trap, ['Regressive Dungeon Token Multiplier']),
    "Progressive Quest Point Multiplier": ItemData(512, ItemClassification.useful, ['Progressive Quest Point Multiplier']),
    "Trap: Regressive Quest Point Multiplier": ItemData(513, ItemClassification.trap, ['Regressive Quest Point Multiplier']),
    "Progressive Diamond Multiplier": ItemData(514, ItemClassification.useful, ['Progressive Diamond Multiplier']),
    "Trap: Regressive Diamond Multiplier": ItemData(515, ItemClassification.trap, ['Regressive Diamond Multiplier']),
    "Progressive Farm Point Multiplier": ItemData(516, ItemClassification.useful, ['Progressive Farm Point Multiplier']),
    "Trap: Regressive Farm Point Multiplier": ItemData(517, ItemClassification.trap, ['Regressive Farm Point Multiplier']),
    "Progressive Contest Token Multiplier": ItemData(518, ItemClassification.useful, ['Progressive Contest Token Multiplier']),
    "Trap: Regressive Contest Token Multiplier": ItemData(519, ItemClassification.trap, ['Regressive Contest Token Multiplier']),
    "Progressive Exp Multiplier": ItemData(520, ItemClassification.useful, ['Progressive Exp Multiplier']),
    "Trap: Regressive Exp Multiplier": ItemData(521, ItemClassification.trap, ['Regressive Exp Multiplier']),
    "Progressive Egg Step Multiplier": ItemData(522, ItemClassification.useful, ['Progressive Egg Step Multiplier']),
    "Trap: Regressive Egg Step Multiplier": ItemData(523, ItemClassification.trap, ['Regressive Egg Step Multiplier']),
    "Progressive Wanderer Appearance Multiplier": ItemData(524, ItemClassification.useful, ['Progressive Wanderer Appearance Multiplier']),
    "Trap: Regressive Wanderer Appearance Multiplier": ItemData(525, ItemClassification.trap, ['Regressive Wanderer Appearance Multiplier']),

    # Base Pokemon
    "Bulbasaur": ItemData(2001, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Ivysaur": ItemData(2002, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Venusaur": ItemData(2003, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Charmander": ItemData(2004, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Charmeleon": ItemData(2005, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Charizard": ItemData(2006, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Squirtle": ItemData(2007, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Wartortle": ItemData(2008, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Blastoise": ItemData(2009, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Caterpie": ItemData(2010, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Metapod": ItemData(2011, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Butterfree": ItemData(2012, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Weedle": ItemData(2013, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Kakuna": ItemData(2014, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Beedrill": ItemData(2015, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Pidgey": ItemData(2016, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Pidgeotto": ItemData(2017, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Pidgeot": ItemData(2018, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Rattata": ItemData(2019, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Raticate": ItemData(2020, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Spearow": ItemData(2021, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Fearow": ItemData(2022, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Ekans": ItemData(2023, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Arbok": ItemData(2024, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Pikachu": ItemData(2025, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Raichu": ItemData(2026, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Sandshrew": ItemData(2027, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Sandslash": ItemData(2028, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Nidoran(F)": ItemData(2029, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Nidorina": ItemData(2030, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Nidoqueen": ItemData(2031, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Nidoran(M)": ItemData(2032, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Nidorino": ItemData(2033, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Nidoking": ItemData(2034, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Clefairy": ItemData(2035, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Clefable": ItemData(2036, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Vulpix": ItemData(2037, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Ninetales": ItemData(2038, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Jigglypuff": ItemData(2039, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Wigglytuff": ItemData(2040, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Zubat": ItemData(2041, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Golbat": ItemData(2042, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Oddish": ItemData(2043, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Gloom": ItemData(2044, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Vileplume": ItemData(2045, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Paras": ItemData(2046, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Parasect": ItemData(2047, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Venonat": ItemData(2048, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Venomoth": ItemData(2049, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Diglett": ItemData(2050, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Dugtrio": ItemData(2051, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Meowth": ItemData(2052, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Persian": ItemData(2053, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Psyduck": ItemData(2054, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Golduck": ItemData(2055, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Mankey": ItemData(2056, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Primeape": ItemData(2057, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Growlithe": ItemData(2058, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Arcanine": ItemData(2059, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Poliwag": ItemData(2060, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Poliwhirl": ItemData(2061, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Poliwrath": ItemData(2062, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Abra": ItemData(2063, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Kadabra": ItemData(2064, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Alakazam": ItemData(2065, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Machop": ItemData(2066, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Machoke": ItemData(2067, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Machamp": ItemData(2068, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Bellsprout": ItemData(2069, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Weepinbell": ItemData(2070, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Victreebel": ItemData(2071, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Tentacool": ItemData(2072, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Tentacruel": ItemData(2073, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Geodude": ItemData(2074, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Graveler": ItemData(2075, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Golem": ItemData(2076, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Ponyta": ItemData(2077, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Rapidash": ItemData(2078, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Slowpoke": ItemData(2079, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Slowbro": ItemData(2080, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Magnemite": ItemData(2081, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Magneton": ItemData(2082, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Farfetch'd": ItemData(2083, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Doduo": ItemData(2084, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Dodrio": ItemData(2085, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Seel": ItemData(2086, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Dewgong": ItemData(2087, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Grimer": ItemData(2088, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Muk": ItemData(2089, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Shellder": ItemData(2090, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Cloyster": ItemData(2091, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Gastly": ItemData(2092, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Haunter": ItemData(2093, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Gengar": ItemData(2094, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Onix": ItemData(2095, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Drowzee": ItemData(2096, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Hypno": ItemData(2097, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Krabby": ItemData(2098, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Kingler": ItemData(2099, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Voltorb": ItemData(2100, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Electrode": ItemData(2101, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Exeggcute": ItemData(2102, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Exeggutor": ItemData(2103, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Cubone": ItemData(2104, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Marowak": ItemData(2105, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Hitmonlee": ItemData(2106, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Hitmonchan": ItemData(2107, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Lickitung": ItemData(2108, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Koffing": ItemData(2109, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Weezing": ItemData(2110, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Rhyhorn": ItemData(2111, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Rhydon": ItemData(2112, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Chansey": ItemData(2113, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Tangela": ItemData(2114, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Kangaskhan": ItemData(2115, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Horsea": ItemData(2116, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Seadra": ItemData(2117, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Goldeen": ItemData(2118, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Seaking": ItemData(2119, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Staryu": ItemData(2120, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Starmie": ItemData(2121, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Mr. Mime": ItemData(2122, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Scyther": ItemData(2123, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Jynx": ItemData(2124, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Electabuzz": ItemData(2125, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Magmar": ItemData(2126, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Pinsir": ItemData(2127, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Tauros": ItemData(2128, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Magikarp": ItemData(2129, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Gyarados": ItemData(2130, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Lapras": ItemData(2131, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Ditto": ItemData(2132, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Eevee": ItemData(2133, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Vaporeon": ItemData(2134, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Jolteon": ItemData(2135, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Flareon": ItemData(2136, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Porygon": ItemData(2137, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Omanyte": ItemData(2138, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Omastar": ItemData(2139, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Kabuto": ItemData(2140, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Kabutops": ItemData(2141, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Aerodactyl": ItemData(2142, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Snorlax": ItemData(2143, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Articuno": ItemData(2144, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Zapdos": ItemData(2145, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Moltres": ItemData(2146, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Dratini": ItemData(2147, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Dragonair": ItemData(2148, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Dragonite": ItemData(2149, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Mewtwo": ItemData(2150, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon']),
    "Mew": ItemData(2151, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Kanto Pokemon', 'Kanto Base Pokemon', 'Roaming Pokemon']),

    "Chikorita": ItemData(2152, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Bayleef": ItemData(2153, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Meganium": ItemData(2154, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Cyndaquil": ItemData(2155, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Quilava": ItemData(2156, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Typhlosion": ItemData(2157, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Totodile": ItemData(2158, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Croconaw": ItemData(2159, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Feraligatr": ItemData(2160, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Sentret": ItemData(2161, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Furret": ItemData(2162, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Hoothoot": ItemData(2163, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Noctowl": ItemData(2164, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Ledyba": ItemData(2165, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Ledian": ItemData(2166, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Spinarak": ItemData(2167, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Ariados": ItemData(2168, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Crobat": ItemData(2169, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Chinchou": ItemData(2170, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Lanturn": ItemData(2171, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Pichu": ItemData(2172, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Cleffa": ItemData(2173, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Igglybuff": ItemData(2174, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Togepi": ItemData(2175, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Togetic": ItemData(2176, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Natu": ItemData(2177, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Xatu": ItemData(2178, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Mareep": ItemData(2179, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Flaaffy": ItemData(2180, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Ampharos": ItemData(2181, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Bellossom": ItemData(2182, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Marill": ItemData(2183, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Azumarill": ItemData(2184, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Sudowoodo": ItemData(2185, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Politoed": ItemData(2186, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Hoppip": ItemData(2187, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Skiploom": ItemData(2188, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Jumpluff": ItemData(2189, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Aipom": ItemData(2190, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Sunkern": ItemData(2191, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Sunflora": ItemData(2192, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Yanma": ItemData(2193, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Wooper": ItemData(2194, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Quagsire": ItemData(2195, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Espeon": ItemData(2196, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Umbreon": ItemData(2197, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Murkrow": ItemData(2198, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Slowking": ItemData(2199, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Misdreavus": ItemData(2200, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Unown (A)": ItemData(2201, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Wobbuffet": ItemData(2202, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Girafarig": ItemData(2203, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Pineco": ItemData(2204, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Forretress": ItemData(2205, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Dunsparce": ItemData(2206, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Gligar": ItemData(2207, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Steelix": ItemData(2208, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Snubbull": ItemData(2209, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Granbull": ItemData(2210, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Qwilfish": ItemData(2211, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Scizor": ItemData(2212, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Shuckle": ItemData(2213, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Heracross": ItemData(2214, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Sneasel": ItemData(2215, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Teddiursa": ItemData(2216, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Ursaring": ItemData(2217, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Slugma": ItemData(2218, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Magcargo": ItemData(2219, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Swinub": ItemData(2220, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Piloswine": ItemData(2221, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Corsola": ItemData(2222, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Remoraid": ItemData(2223, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Octillery": ItemData(2224, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Delibird": ItemData(2225, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Mantine": ItemData(2226, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Skarmory": ItemData(2227, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Houndour": ItemData(2228, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Houndoom": ItemData(2229, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Kingdra": ItemData(2230, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Phanpy": ItemData(2231, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Donphan": ItemData(2232, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Porygon2": ItemData(2233, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Stantler": ItemData(2234, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Smeargle": ItemData(2235, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Tyrogue": ItemData(2236, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Hitmontop": ItemData(2237, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Smoochum": ItemData(2238, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Elekid": ItemData(2239, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Magby": ItemData(2240, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Miltank": ItemData(2241, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Blissey": ItemData(2242, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Raikou": ItemData(2243, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon', 'Roaming Pokemon']),
    "Entei": ItemData(2244, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon', 'Roaming Pokemon']),
    "Suicune": ItemData(2245, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Larvitar": ItemData(2246, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Pupitar": ItemData(2247, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Tyranitar": ItemData(2248, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Lugia": ItemData(2249, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Ho-Oh": ItemData(2250, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),
    "Celebi": ItemData(2251, ItemClassification.progression, ['Pokemon', 'Base Pokemon', 'Johto Pokemon', 'Johto Base Pokemon']),

    # Alt Pokemon
    "Bulbasaur (Clone)": ItemData(5101, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Roaming Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Spooky Bulbasaur": ItemData(5102, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Seasonal Events', 'Halloween']),
    "Bulbasaur (Rose)": ItemData(5103, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Sinnoh Pokemon', 'Seasonal Events', 'Golden Week', 'Not Implemented']),
    "Ivysaur (Clone)": ItemData(5201, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Spooky Ivysaur": ItemData(5202, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Seasonal Events', 'Halloween']),
    "Ivysaur (Rose)": ItemData(5203, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Sinnoh Pokemon', 'Seasonal Events', 'Golden Week', 'Not Implemented']),
    "Mega Venusaur": ItemData(5301, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Gigantamax Venusaur": ItemData(5302, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Venusaur (Clone)": ItemData(5303, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Spooky Venusaur": ItemData(5304, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Seasonal Events', 'Halloween']),
    "Venusaur (Rose)": ItemData(5305, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Sinnoh Pokemon', 'Seasonal Events', 'Golden Week', 'Not Implemented']),
    "Charmander (Clone)": ItemData(5401, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Roaming Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Charmeleon (Clone)": ItemData(5501, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Mega Charizard X": ItemData(5601, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Mega Charizard Y": ItemData(5602, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Gigantamax Charizard": ItemData(5603, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Charizard (Clone)": ItemData(5604, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Captain Charizard": ItemData(5605, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Seasonal Events', 'A Pirate\'s Life']),
    "Squirtle (Clone)": ItemData(5701, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Roaming Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Squad Leader Squirtle": ItemData(5702, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Wartortle (Clone)": ItemData(5801, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Mega Blastoise": ItemData(5901, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Gigantamax Blastoise": ItemData(5902, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Blastoise (Clone)": ItemData(5903, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Pinkan Caterpie": ItemData(6001, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Gigantamax Butterfree": ItemData(6201, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Valencian Butterfree": ItemData(6202, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Pink Butterfree": ItemData(6203, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Roaming Pokemon', 'Not Implemented']),
    "Ash's Butterfree": ItemData(6204, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Roaming Pokemon', 'Not Implemented']),
    "Pinkan Weedle": ItemData(6301, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Mega Beedrill": ItemData(6501, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Pinkan Pidgey": ItemData(6601, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Pinkan Pidgeotto": ItemData(6701, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Mega Pidgeot": ItemData(6801, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Alolan Rattata": ItemData(6901, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Pinkan Rattata": ItemData(6902, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Alolan Raticate": ItemData(7001, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Totem Raticate": ItemData(7002, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Valencian Raticate": ItemData(7003, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Red Spearow": ItemData(7101, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Roaming Pokemon', 'Seasonal Events', 'Flying Pikachu Event']),
    "Pinkan Arbok": ItemData(7401, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Pikachu (Original Cap)": ItemData(7501, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Pikachu (Hoenn Cap)": ItemData(7502, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Pikachu (Sinnoh Cap)": ItemData(7503, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Pikachu (Unova Cap)": ItemData(7504, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Pikachu (Kalos Cap)": ItemData(7505, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Pikachu (Alola Cap)": ItemData(7506, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Pikachu (World Cap)": ItemData(7507, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Pikachu (Partner Cap)": ItemData(7508, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Gigantamax Pikachu": ItemData(7509, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Flying Pikachu": ItemData(7510, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Roaming Pokemon', 'Seasonal Events', 'Flying Pikachu Event']),
    "Surfing Pikachu": ItemData(7511, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Redeemable Code', 'Codes']),
    "Pikachu (Gengar)": ItemData(7512, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Let's Go Pikachu": ItemData(7513, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Roaming Pokemon', 'Seasonal Events', "Let's Go"]),
    "Pinkan Pikachu": ItemData(7514, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Not Implemented']),
    "Detective Pikachu": ItemData(7515, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Wanderer', "Fifth Gen Berry Pokemon", 'Not Implemented']),
    "Pikachu (Clone)": ItemData(7516, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Pikachu (Rock Star)": ItemData(7517, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Pikachu (Belle)": ItemData(7518, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Pikachu (Pop Star)": ItemData(7519, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Pikachu (Ph. D.)": ItemData(7520, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Pikachu (Libre)": ItemData(7521, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Pikachu (Easter)": ItemData(7522, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Not Implemented']),
    "Pikachu (Palaeontologist)": ItemData(7523, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon']),
    "Alolan Raichu": ItemData(7601, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Detective Raichu": ItemData(7602, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Wanderer', "Fifth Gen Berry Pokemon", "Not Implemented"]),
    "Alolan Sandshrew": ItemData(7701, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Alolan Sandslash": ItemData(7801, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Pinkan Nidoran(F)": ItemData(7901, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Pinkan Nidoran(M)": ItemData(8201, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Pinkan Nidoking": ItemData(8401, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Alolan Vulpix": ItemData(8701, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Alolan Ninetales": ItemData(8801, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Pinkan Oddish": ItemData(9301, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Valencian Vileplume": ItemData(9501, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Pinkan Vileplume": ItemData(9502, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Valencian Paras": ItemData(9601, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Pinkan Paras": ItemData(9602, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Pinkan Venonat": ItemData(9801, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Alolan Diglett": ItemData(10001, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Pinkan Diglett": ItemData(10002, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Alolan Dugtrio": ItemData(10101, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Dugtrio (Punk)": ItemData(10102, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Gigantamax Meowth": ItemData(10201, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Alolan Meowth": ItemData(10202, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Galarian Meowth": ItemData(10203, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Meowth (Phanpy)": ItemData(10204, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Alolan Persian": ItemData(10301, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Psyduck (Dark Mage)": ItemData(10401, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Not Implemented']),
    "Pinkan Mankey": ItemData(10601, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Pinkan Primeape": ItemData(10701, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Hisuian Growlithe": ItemData(10801, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hisui Pokemon', 'Not Implemented']),
    "Hisuian Arcanine": ItemData(10901, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hisui Pokemon', 'Not Implemented']),
    "Noble Arcanine": ItemData(10902, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hisui Pokemon', 'Not Implemented']),
    "Pinkan Poliwhirl": ItemData(11101, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Mega Alakazam": ItemData(11501, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Gigantamax Machamp": ItemData(11801, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Pinkan Bellsprout": ItemData(11901, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Valencian Weepinbell": ItemData(12001, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Weepinbell (Fancy)": ItemData(12002, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Alolan Geodude": ItemData(12401, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Pinkan Geodude": ItemData(12402, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Alolan Graveler": ItemData(12501, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Alolan Golem": ItemData(12601, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Galarian Ponyta": ItemData(12701, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Galarian Rapidash": ItemData(12801, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Galarian Slowpoke": ItemData(12901, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Mega Slowbro": ItemData(13001, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Galarian Slowbro": ItemData(13002, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Galarian Farfetch'd": ItemData(13301, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Pinkan Dodrio": ItemData(13501, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Alolan Grimer": ItemData(13801, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Alolan Muk": ItemData(13901, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Mega Gengar": ItemData(14401, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Gigantamax Gengar": ItemData(14402, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Gengar (Punk)": ItemData(14403, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Crystal Onix": ItemData(14501, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Onix (Rocker)": ItemData(14502, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Gigantamax Kingler": ItemData(14901, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Hisuian Voltorb": ItemData(15001, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hisui Pokemon', 'Not Implemented']),
    "Hisuian Electrode": ItemData(15101, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hisui Pokemon', 'Not Implemented']),
    "Noble Electrode": ItemData(15102, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hisui Pokemon', 'Not Implemented']),
    "Exeggcute (Single)": ItemData(15201, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon']),
    "Alolan Exeggutor": ItemData(15301, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Pinkan Exeggutor": ItemData(15302, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Alolan Marowak": ItemData(15501, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Totem Marowak": ItemData(15502, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Galarian Weezing": ItemData(16001, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Pinkan Weezing": ItemData(16002, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Pinkan Rhyhorn": ItemData(16101, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Pinkan Rhydon": ItemData(16201, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Charity Chansey": ItemData(16301, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon']),
    "Tangela (Pom-pom)": ItemData(16401, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Mega Kangaskhan": ItemData(16501, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Baby Kangaskhan": ItemData(16502, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon']),
    "Goldeen (Diva)": ItemData(16801, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Galarian Mr. Mime": ItemData(17201, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Pinkan Scyther": ItemData(17301, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Santa Jynx": ItemData(17401, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Seasonal Events', 'Merry Christmas']),
    "Pinkan Electabuzz": ItemData(17501, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Mega Pinsir": ItemData(17701, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Paldean Tauros (Combat)": ItemData(17801, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Paldea Pokemon', 'Not Implemented']),
    "Paldean Tauros (Blaze)": ItemData(17802, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Paldea Pokemon', 'Not Implemented']),
    "Paldean Tauros (Aqua)": ItemData(17803, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Paldea Pokemon', 'Not Implemented']),
    "Magikarp Skelly": ItemData(17901, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Calico (Orange, White)": ItemData(17902, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Calico (Orange, White, Black)": ItemData(17903, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Calico (White, Orange)": ItemData(17904, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Calico (Orange, Gold)": ItemData(17905, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Orange Two-Tone": ItemData(17906, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Orange Orca": ItemData(17907, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Orange Dapples": ItemData(17908, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Pink Two-Tone": ItemData(17909, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Pink Orca": ItemData(17910, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Pink Dapples": ItemData(17911, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Grey Bubbles": ItemData(17912, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Grey Diamonds": ItemData(17913, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Grey Patches": ItemData(17914, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Purple Bubbles": ItemData(17915, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Purple Diamonds": ItemData(17916, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Roaming Pokemon', 'Not Implemented']),
    "Magikarp Purple Patches": ItemData(17917, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Apricot Tiger": ItemData(17918, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Apricot Zebra": ItemData(17919, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Apricot Stripes": ItemData(17920, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Brown Tiger": ItemData(17921, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Brown Zebra": ItemData(17922, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Brown Stripes": ItemData(17923, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Orange Forehead": ItemData(17924, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Orange Mask": ItemData(17925, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Black Forehead": ItemData(17926, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Black Mask": ItemData(17927, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Blue Raindrops": ItemData(17928, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Saucy Blue": ItemData(17929, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Magikarp Violet Raindrops": ItemData(17930, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Roaming Pokemon', 'Not Implemented']),
    "Magikarp Saucy Violet": ItemData(17931, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Not Implemented']),
    "Magikarp (Feebas)": ItemData(17932, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Magikarp (Pirate)": ItemData(17933, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Seasonal Events', 'A Pirate\'s Life']),
    "Mega Gyarados": ItemData(18001, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Gyarados (Captain)": ItemData(18002, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Seasonal Events', 'A Pirate\'s Life']),
    "Gigantamax Lapras": ItemData(18101, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Ditto (Magikarp)": ItemData(18201, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Alola Pokemon', 'Not Implemented']),
    "Gigantamax Eevee": ItemData(18301, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Let's Go Eevee": ItemData(18302, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Roaming Pokemon', 'Seasonal Events', "Let's Go"]),
    "Mega Aerodactyl": ItemData(19201, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Gigantamax Snorlax": ItemData(19301, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Santa Snorlax": ItemData(19302, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Roaming Pokemon', 'Seasonal Events', 'Merry Christmas']),
    "Snorlax (Snowman)": ItemData(19303, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Seasonal Events', 'Merry Christmas']),
    "Galarian Articuno": ItemData(19401, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Galarian Zapdos": ItemData(19501, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Galarian Moltres": ItemData(19601, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Mega Mewtwo X": ItemData(20001, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Mega Mewtwo Y": ItemData(20002, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Armored Mewtwo": ItemData(20003, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kanto Pokemon', 'Kanto Alt Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    
    "Hisuian Typhlosion": ItemData(20701, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hisui Pokemon', 'Not Implemented']),
    "Spiky-eared Pichu": ItemData(22201, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Spooky Togepi": ItemData(22501, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon', 'Seasonal Events', 'Halloween']),
    "Togepi (Flowering Crown)": ItemData(22502, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon', 'Seasonal Events', 'Easter']),
    "Spooky Togetic": ItemData(22601, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon', 'Seasonal Events', 'Halloween']),
    "Mega Ampharos": ItemData(23101, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Sudowoodo (Golden)": ItemData(23501, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Hoppip (Chimecho)": ItemData(23701, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Paldean Wooper": ItemData(24401, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Paldea Pokemon', 'Not Implemented']),
    "Galarian Slowking": ItemData(24901, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Unown (B)": ItemData(25101, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (C)": ItemData(25102, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon', 'Redeemable Code']),
    "Unown (D)": ItemData(25103, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon', 'Redeemable Code']),
    "Unown (E)": ItemData(25104, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Sinnoh Pokemon', 'Not Implemented']),
    "Unown (F)": ItemData(25105, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (G)": ItemData(25106, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (H)": ItemData(25107, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (I)": ItemData(25108, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon', 'Redeemable Code']),
    "Unown (J)": ItemData(25109, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (K)": ItemData(25110, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (L)": ItemData(25111, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (M)": ItemData(25112, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (N)": ItemData(25113, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (O)": ItemData(25114, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon', 'Redeemable Code']),
    "Unown (P)": ItemData(25115, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (Q)": ItemData(25116, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (R)": ItemData(25117, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon', 'Redeemable Code']),
    "Unown (S)": ItemData(25118, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon', 'Redeemable Code']),
    "Unown (T)": ItemData(25119, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (U)": ItemData(25120, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (V)": ItemData(25121, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (W)": ItemData(25122, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (X)": ItemData(25123, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (Y)": ItemData(25124, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (Z)": ItemData(25125, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Unown (!)": ItemData(25126, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Unown (?)": ItemData(25127, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Mega Steelix": ItemData(25801, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Crystal Steelix": ItemData(25802, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Hisuian Qwilfish": ItemData(26101, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hisui Pokemon', 'Not Implemented']),
    "Mega Scizor": ItemData(26201, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Shuckle (Corked)": ItemData(26301, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon', 'Wanderers', 'Fourth Gen Berries']),
    "Mega Heracross": ItemData(26401, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Hisuian Sneasel": ItemData(26501, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hisui Pokemon', 'Not Implemented']),
    "Galarian Corsola": ItemData(27201, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Mega Houndoom": ItemData(27901, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "Reindeer Stantler": ItemData(28401, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon', 'Seasonal Events', 'Merry Christmas']),
    "Blessing Blissey": ItemData(29201, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon']),
    "Mega Tyranitar": ItemData(29801, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Kalos Pokemon', 'Not Implemented']),
    "XD001": ItemData(29901, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Hoenn Pokemon', 'Not Implemented']),
    "Flowering Celebi": ItemData(30101, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Galar Pokemon', 'Not Implemented']),
    "Grinch Celebi": ItemData(30102, ItemClassification.progression, ['Pokemon', 'Alt Pokemon', 'Johto Pokemon', 'Johto Alt Pokemon', 'Seasonal Events', 'Merry Christmas']),

    # Mapsanity
    "Kanto Route 1": ItemData(110001, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Kanto Route 22": ItemData(110002, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 2": ItemData(110003, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 3": ItemData(110004, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 4": ItemData(110005, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 24": ItemData(110006, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 25": ItemData(110007, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 5": ItemData(110008, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 6": ItemData(110009, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 11": ItemData(110010, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 9": ItemData(110011, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 10": ItemData(110012, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 8": ItemData(110013, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 7": ItemData(110014, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 12": ItemData(110015, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 13": ItemData(110016, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 14": ItemData(110017, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 15": ItemData(110018, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 16": ItemData(110019, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 17": ItemData(110020, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 18": ItemData(110021, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 19": ItemData(110022, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 20": ItemData(110023, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 21": ItemData(110024, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kanto Route 23": ItemData(110025, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Treasure Beach": ItemData(110026, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Kindle Road": ItemData(110027, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Cape Brink": ItemData(110028, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Bond Bridge": ItemData(110029, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Five Isle Meadow": ItemData(110030, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Memorial Pillar": ItemData(110031, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Water Labyrinth": ItemData(110032, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Resort Gorgeous": ItemData(110033, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Water Path": ItemData(110034, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Green Path": ItemData(110035, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Outcast Island": ItemData(110036, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Ruin Valley": ItemData(110037, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Canyon Entrance": ItemData(110038, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Sevault Canyon": ItemData(110039, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Valencia Island": ItemData(110040, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Pinkan Forest": ItemData(110041, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Pinkan Plains": ItemData(110042, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Pallet Town": ItemData(110043, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Viridian City": ItemData(110044, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Pewter City": ItemData(110045, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Kanto Route 4 Pokemon Center": ItemData(110046, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Cerulean City": ItemData(110047, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Bill's House": ItemData(110048, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Vermilion City": ItemData(110049, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Lavender Town": ItemData(110050, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Celadon City": ItemData(110051, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Saffron City": ItemData(110052, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Fuchsia City": ItemData(110053, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Safari Zone": ItemData(110054, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Cinnabar Island": ItemData(110055, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Indigo Plateau Kanto": ItemData(110056, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "One Island": ItemData(110057, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Mt. Ember": ItemData(110058, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Two Island": ItemData(110059, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Three Island": ItemData(110060, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Professor Ivy's Lab": ItemData(110061, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Client Island": ItemData(110062, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Four Island": ItemData(110063, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Five Island": ItemData(110064, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Rocket Warehouse": ItemData(110065, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Six Island": ItemData(110066, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Dotted Hole": ItemData(110067, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Seven Island": ItemData(110068, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Mikan Island": ItemData(110069, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Navel Island": ItemData(110070, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Trovita Island": ItemData(110071, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Kumquat Island": ItemData(110072, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Pummelo Island": ItemData(110073, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Valencia Pokemon Center": ItemData(110074, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Pinkan Pokemon Reserve": ItemData(110075, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Viridian Forest": ItemData(110076, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Mt. Moon": ItemData(110077, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Diglett's Cave": ItemData(110078, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Rock Tunnel": ItemData(110079, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Rocket Game Corner": ItemData(110080, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Pokemon Tower": ItemData(110081, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Silph Co.": ItemData(110082, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Power Plant": ItemData(110083, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Seafoam Islands": ItemData(110084, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Pokemon Mansion": ItemData(110085, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Mt. Ember Summit": ItemData(110086, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Berry Forest": ItemData(110087, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "New Island": ItemData(110088, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Victory Road": ItemData(110089, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Cerulean Cave": ItemData(110090, ItemClassification.progression, ['Kanto', 'Mapsanity']),
    "Ruby Path": ItemData(110091, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Icefall Cave": ItemData(110092, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Sunburst Island": ItemData(110093, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Lost Cave": ItemData(110094, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Pattern Bush": ItemData(110095, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Altering Cave": ItemData(110096, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Tanoby Ruins": ItemData(110097, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),
    "Pinkan Mountain": ItemData(110098, ItemClassification.progression, ['Kanto', 'Mapsanity', 'Not Implemented']),

    # Split Dungeon Tickets (111001 - 111900)

    # Oak Item Levels (111901 - 112000)
    # - No Items, but reserving the space to keep item IDs consistent with location IDs.

    # Codes
    "Farming-Quick-Start Code": ItemData(112001, ItemClassification.filler, ['Codes']),
    "Shiny-Charmer Code": ItemData(112002, ItemClassification.useful, ['Codes']),
    "Great-Balls Code": ItemData(112003, ItemClassification.filler, ['Codes']),
    "Everstone Code": ItemData(112004, ItemClassification.useful, ['Codes']),
    "Typed-Held-Item Code": ItemData(112005, ItemClassification.useful, ['Codes', 'Not Implemented']),
    "Eon-Ticket Code": ItemData(112006, ItemClassification.progression, ['Codes', 'Not Implemented']),
    "Ampharosite Code": ItemData(112007, ItemClassification.progression, ['Codes', 'Not Implemented']),
    "Rare-Candy Code": ItemData(112009, ItemClassification.filler, ['Codes']),

    # Discord Codes
    "Surfing Pikachu Code": ItemData(112101, ItemClassification.progression, ['Codes']),
    "Hatcher Leslie Code": ItemData(112102, ItemClassification.progression, ['Codes']),
    "Unown (D) Code": ItemData(112103, ItemClassification.progression, ['Codes', 'Johto']),
    "Unown (I) Code": ItemData(112104, ItemClassification.progression, ['Codes', 'Johto']),
    "Unown (S) Code": ItemData(112105, ItemClassification.progression, ['Codes', 'Johto']),
    "Unown (C) Code": ItemData(112106, ItemClassification.progression, ['Codes', 'Johto']),
    "Unown (O) Code": ItemData(112107, ItemClassification.progression, ['Codes', 'Johto']),
    "Unown (R) Code": ItemData(112108, ItemClassification.progression, ['Codes', 'Johto']),
    "Rotom (Discord) Code": ItemData(112109, ItemClassification.progression, ['Codes', 'Not Implemented']),

    # Questline Sanity (112201 - 112300)
    # - No Items, but reserving the space to keep item IDs consistent with location IDs.

    # Berries
    "Cheri Berry Unlock": ItemData(114001, ItemClassification.progression, ['Berries', 'First Gen Berries', 'Plot Berries']),
    "Chesto Berry Unlock": ItemData(114002, ItemClassification.progression, ['Berries', 'First Gen Berries', 'Plot Berries']),
    "Pecha Berry Unlock": ItemData(114003, ItemClassification.progression, ['Berries', 'First Gen Berries', 'Plot Berries']),
    "Rawst Berry Unlock": ItemData(114004, ItemClassification.progression, ['Berries', 'First Gen Berries', 'Plot Berries']),
    "Aspear Berry Unlock": ItemData(114005, ItemClassification.progression, ['Berries', 'First Gen Berries', 'Plot Berries']),
    "Leppa Berry Unlock": ItemData(114006, ItemClassification.progression, ['Berries', 'First Gen Berries', 'Plot Berries']),
    "Oran Berry Unlock": ItemData(114007, ItemClassification.progression, ['Berries', 'First Gen Berries', 'Plot Berries']),
    "Sitrus Berry Unlock": ItemData(114008, ItemClassification.progression, ['Berries', 'First Gen Berries', 'Plot Berries']),
    "Persim Berry Unlock": ItemData(114009, ItemClassification.progression, ['Berries', 'Second Gen Berries', 'Plot Berries']),
    "Razz Berry Unlock": ItemData(114010, ItemClassification.progression, ['Berries', 'Second Gen Berries', 'Plot Berries']),
    "Bluk Berry Unlock": ItemData(114011, ItemClassification.progression, ['Berries', 'Second Gen Berries', 'Plot Berries']),
    "Nanab Berry Unlock": ItemData(114012, ItemClassification.progression, ['Berries', 'Second Gen Berries', 'Plot Berries']),
    "Wepear Berry Unlock": ItemData(114013, ItemClassification.progression, ['Berries', 'Second Gen Berries', 'Plot Berries']),
    "Pinap Berry Unlock": ItemData(114014, ItemClassification.progression, ['Berries', 'Second Gen Berries', 'Plot Berries']),
    "Figy Berry Unlock": ItemData(114015, ItemClassification.progression, ['Berries', 'Second Gen Berries', 'Plot Berries']),
    "Wiki Berry Unlock": ItemData(114016, ItemClassification.progression, ['Berries', 'Second Gen Berries', 'Plot Berries']),
    "Mago Berry Unlock": ItemData(114017, ItemClassification.progression, ['Berries', 'Second Gen Berries', 'Plot Berries']),
    "Aguav Berry Unlock": ItemData(114018, ItemClassification.progression, ['Berries', 'Second Gen Berries', 'Plot Berries']),
    "Iapapa Berry Unlock": ItemData(114019, ItemClassification.progression, ['Berries', 'Second Gen Berries', 'Plot Berries']),
    "Lum Berry Unlock": ItemData(114020, ItemClassification.progression, ['Berries', 'Second Gen Berries', 'Plot Berries']),
    "Pomeg Berry Unlock": ItemData(114021, ItemClassification.progression, ['Berries', 'Third Gen Berries', 'Mutate Only', 'Plot Berries']),
    "Kelpsy Berry Unlock": ItemData(114022, ItemClassification.progression, ['Berries', 'Third Gen Berries', 'Temporary Mutate Only', 'Plot Berries']),
    "Qualot Berry Unlock": ItemData(114023, ItemClassification.progression, ['Berries', 'Third Gen Berries', 'Temporary Mutate Only', 'Plot Berries']),
    "Hondew Berry Unlock": ItemData(114024, ItemClassification.progression, ['Berries', 'Third Gen Berries', 'Temporary Mutate Only', 'Plot Berries']),
    "Grepa Berry Unlock": ItemData(114025, ItemClassification.progression, ['Berries', 'Third Gen Berries', 'Mutate Only']),
    "Tamato Berry Unlock": ItemData(114026, ItemClassification.progression, ['Berries', 'Third Gen Berries', 'Temporary Mutate Only']),
    "Cornn Berry Unlock": ItemData(114027, ItemClassification.progression, ['Berries', 'Third Gen Berries', 'Mutate Only']),
    "Magost Berry Unlock": ItemData(114028, ItemClassification.progression, ['Berries', 'Third Gen Berries', 'Temporary Mutate Only']),
    "Rabuta Berry Unlock": ItemData(114029, ItemClassification.progression, ['Berries', 'Third Gen Berries', 'Temporary Mutate Only']),
    "Nomel Berry Unlock": ItemData(114030, ItemClassification.progression, ['Berries', 'Third Gen Berries', 'Temporary Mutate Only']),
    "Spelon Berry Unlock": ItemData(114031, ItemClassification.progression, ['Berries', 'Third Gen Berries', 'Temporary Mutate Only']),
    "Pamtre Berry Unlock": ItemData(114032, ItemClassification.progression, ['Berries', 'Third Gen Berries', 'Temporary Mutate Only']),
    "Watmel Berry Unlock": ItemData(114033, ItemClassification.progression, ['Berries', 'Third Gen Berries', 'Temporary Mutate Only']),
    "Durin Berry Unlock": ItemData(114034, ItemClassification.progression, ['Berries', 'Third Gen Berries', 'Temporary Mutate Only']),
    "Belue Berry Unlock": ItemData(114035, ItemClassification.progression, ['Berries', 'Third Gen Berries', 'Temporary Mutate Only']),
    "Pinkan Berry Unlock": ItemData(114036, ItemClassification.progression, ['Berries', 'Third Gen Berries', 'Mutate Only', 'Not Implemented']),
    "Occa Berry Unlock": ItemData(114037, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Passho Berry Unlock": ItemData(114038, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Wacan Berry Unlock": ItemData(114039, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Rindo Berry Unlock": ItemData(114040, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Yache Berry Unlock": ItemData(114041, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Chople Berry Unlock": ItemData(114042, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Kebia Berry Unlock": ItemData(114043, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Shuca Berry Unlock": ItemData(114044, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Coba Berry Unlock": ItemData(114045, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Payapa Berry Unlock": ItemData(114046, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Tanga Berry Unlock": ItemData(114047, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Charti Berry Unlock": ItemData(114048, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Kasib Berry Unlock": ItemData(114049, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Haban Berry Unlock": ItemData(114050, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Colbur Berry Unlock": ItemData(114051, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Babiri Berry Unlock": ItemData(114052, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Chilan Berry Unlock": ItemData(114053, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Roseli Berry Unlock": ItemData(114054, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Snover Berry Unlock": ItemData(114055, ItemClassification.progression, ['Berries', 'Fourth Gen Berries', 'Mutate Only']),
    "Micle Berry Unlock": ItemData(114056, ItemClassification.progression, ['Berries', 'Fifth Gen Berries', 'Mutate Only']),
    "Custap Berry Unlock": ItemData(114057, ItemClassification.progression, ['Berries', 'Fifth Gen Berries', 'Mutate Only']),
    "Jaboca Berry Unlock": ItemData(114058, ItemClassification.progression, ['Berries', 'Fifth Gen Berries', 'Mutate Only']),
    "Rowap Berry Unlock": ItemData(114059, ItemClassification.progression, ['Berries', 'Fifth Gen Berries', 'Mutate Only']),
    "Kee Berry Unlock": ItemData(114060, ItemClassification.progression, ['Berries', 'Fifth Gen Berries', 'Mutate Only', 'Not Implemented']),
    "Maranga Berry Unlock": ItemData(114061, ItemClassification.progression, ['Berries', 'Fifth Gen Berries', 'Mutate Only', 'Not Implemented']),
    "Liechi Berry Unlock": ItemData(114062, ItemClassification.progression, ['Berries', 'Fifth Gen Berries', 'Mutate Only', 'Not Implemented']),
    "Ganlon Berry Unlock": ItemData(114063, ItemClassification.progression, ['Berries', 'Fifth Gen Berries', 'Mutate Only', 'Not Implemented']),
    "Salac Berry Unlock": ItemData(114064, ItemClassification.progression, ['Berries', 'Fifth Gen Berries', 'Mutate Only', 'Not Implemented']),
    "Petaya Berry Unlock": ItemData(114065, ItemClassification.progression, ['Berries', 'Fifth Gen Berries', 'Mutate Only']),
    "Apicot Berry Unlock": ItemData(114066, ItemClassification.progression, ['Berries', 'Fifth Gen Berries', 'Mutate Only', 'Not Implemented']),
    "Lansat Berry Unlock": ItemData(114067, ItemClassification.progression, ['Berries', 'Fifth Gen Berries', 'Mutate Only', 'Not Implemented']),
    "Starf Berry Unlock": ItemData(114068, ItemClassification.progression, ['Berries', 'Fifth Gen Berries', 'Mutate Only']),
    "Enigma Berry Unlock": ItemData(114069, ItemClassification.progression, ['Berries', 'Fifth Gen Berries', 'Mutate Only']),
    "Hopo Berry Unlock": ItemData(114070, ItemClassification.progression, ['Berries', 'Fifth Gen Berries', 'Mutate Only', 'Not Implemented']),

    # Shiny Pokemon (120100 - 222600ish) ShinyID = id * 100 + 120000
    "Shiny Bulbasaur": ItemData(120100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Bulbasaur (Clone)": ItemData(120101, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Roaming Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Shiny Spooky Bulbasaur": ItemData(120102, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Seasonal Events', 'Halloween']),
    "Shiny Bulbasaur (Rose)": ItemData(120103, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Sinnoh Pokemon', 'Seasonal Events', 'Golden Week', 'Not Implemented']),
    "Shiny Ivysaur": ItemData(120200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Ivysaur (Clone)": ItemData(120201, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Shiny Spooky Ivysaur": ItemData(120202, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Seasonal Events', 'Halloween']),
    "Shiny Ivysaur (Rose)": ItemData(120203, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Sinnoh Pokemon', 'Seasonal Events', 'Golden Week', 'Not Implemented']),
    "Shiny Venusaur": ItemData(120300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Mega Venusaur": ItemData(120301, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Gigantamax Venusaur": ItemData(120302, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Venusaur (Clone)": ItemData(120303, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Shiny Spooky Venusaur": ItemData(120304, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Seasonal Events', 'Halloween']),
    "Shiny Venusaur (Rose)": ItemData(120305, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Sinnoh Pokemon', 'Seasonal Events', 'Golden Week', 'Not Implemented']),
    "Shiny Charmander": ItemData(120400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Charmander (Clone)": ItemData(120401, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Roaming Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Shiny Charmeleon": ItemData(120500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Charmeleon (Clone)": ItemData(120501, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Shiny Charizard": ItemData(120600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Mega Charizard X": ItemData(120601, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Mega Charizard Y": ItemData(120602, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Gigantamax Charizard": ItemData(120603, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Charizard (Clone)": ItemData(120604, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Shiny Captain Charizard": ItemData(120605, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Seasonal Events', 'A Pirate\'s Life']),
    "Shiny Squirtle": ItemData(120700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Squirtle (Clone)": ItemData(120701, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Roaming Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Shiny Squad Leader Squirtle": ItemData(120702, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Wartortle": ItemData(120800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Wartortle (Clone)": ItemData(120801, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Shiny Blastoise": ItemData(120900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Mega Blastoise": ItemData(120901, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Gigantamax Blastoise": ItemData(120902, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Blastoise (Clone)": ItemData(120903, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Shiny Caterpie": ItemData(121000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Caterpie": ItemData(121001, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Metapod": ItemData(121100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Butterfree": ItemData(121200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Gigantamax Butterfree": ItemData(121201, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Valencian Butterfree": ItemData(121202, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Pink Butterfree": ItemData(121203, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Roaming Pokemon', 'Not Implemented']),
    "Shiny Ash's Butterfree": ItemData(121204, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Roaming Pokemon', 'Not Implemented']),
    "Shiny Weedle": ItemData(121300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Weedle": ItemData(121301, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Kakuna": ItemData(121400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Beedrill": ItemData(121500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Mega Beedrill": ItemData(121501, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Pidgey": ItemData(121600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Pidgey": ItemData(121601, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Pidgeotto": ItemData(121700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Pidgeotto": ItemData(121701, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Pidgeot": ItemData(121800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Mega Pidgeot": ItemData(121801, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Rattata": ItemData(121900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Rattata": ItemData(121901, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Pinkan Rattata": ItemData(121902, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Raticate": ItemData(122000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Raticate": ItemData(122001, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Totem Raticate": ItemData(122002, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Valencian Raticate": ItemData(122003, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Spearow": ItemData(122100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Red Spearow": ItemData(122101, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Roaming Pokemon', 'Seasonal Events', 'Flying Pikachu Event']),
    "Shiny Fearow": ItemData(122200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Ekans": ItemData(122300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Arbok": ItemData(122400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Arbok": ItemData(122401, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Pikachu": ItemData(122500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pikachu (Original Cap)": ItemData(122501, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Pikachu (Hoenn Cap)": ItemData(122502, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Pikachu (Sinnoh Cap)": ItemData(122503, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Pikachu (Unova Cap)": ItemData(122504, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Pikachu (Kalos Cap)": ItemData(122505, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Pikachu (Alola Cap)": ItemData(122506, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Pikachu (World Cap)": ItemData(122507, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Pikachu (Partner Cap)": ItemData(122508, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Gigantamax Pikachu": ItemData(122509, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Flying Pikachu": ItemData(122510, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Roaming Pokemon', 'Seasonal Events', 'Flying Pikachu Event']),
    "Shiny Surfing Pikachu": ItemData(122511, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Redeemable Code', 'Codes']),
    "Shiny Pikachu (Gengar)": ItemData(122512, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Let's Go Pikachu": ItemData(122513, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Roaming Pokemon', 'Seasonal Events', "Let's Go"]),
    "Shiny Pinkan Pikachu": ItemData(122514, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Not Implemented']),
    "Shiny Detective Pikachu": ItemData(122515, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Wanderer', "Fifth Gen Berry Pokemon", 'Not Implemented']),
    "Shiny Pikachu (Clone)": ItemData(122516, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Shiny Pikachu (Rock Star)": ItemData(122517, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Shiny Pikachu (Belle)": ItemData(122518, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Shiny Pikachu (Pop Star)": ItemData(122519, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Shiny Pikachu (Ph. D.)": ItemData(122520, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Shiny Pikachu (Libre)": ItemData(122521, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Shiny Pikachu (Easter)": ItemData(122522, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Not Implemented']),
    "Shiny Pikachu (Palaeontologist)": ItemData(122523, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon']),
    "Shiny Raichu": ItemData(122600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Raichu": ItemData(122601, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Detective Raichu": ItemData(122602, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Wanderer', "Fifth Gen Berry Pokemon", "Not Implemented"]),
    "Shiny Sandshrew": ItemData(122700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Sandshrew": ItemData(122701, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Sandslash": ItemData(122800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Sandslash": ItemData(122801, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Nidoran(F)": ItemData(122900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Nidoran(F)": ItemData(122901, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Nidorina": ItemData(123000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Nidoqueen": ItemData(123100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Nidoran(M)": ItemData(123200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Nidoran(M)": ItemData(123201, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Nidorino": ItemData(123300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Nidoking": ItemData(123400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Nidoking": ItemData(123401, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Clefairy": ItemData(123500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Clefable": ItemData(123600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Vulpix": ItemData(123700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Vulpix": ItemData(123701, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Ninetales": ItemData(123800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Ninetales": ItemData(123801, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Jigglypuff": ItemData(123900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Wigglytuff": ItemData(124000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Zubat": ItemData(124100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Golbat": ItemData(124200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Oddish": ItemData(124300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Oddish": ItemData(124301, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Gloom": ItemData(124400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Vileplume": ItemData(124500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Valencian Vileplume": ItemData(124501, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Pinkan Vileplume": ItemData(124502, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Paras": ItemData(124600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Valencian Paras": ItemData(124601, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Pinkan Paras": ItemData(124602, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Parasect": ItemData(124700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Venonat": ItemData(124800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Venonat": ItemData(124801, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Venomoth": ItemData(124900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Diglett": ItemData(125000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Diglett": ItemData(125001, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Pinkan Diglett": ItemData(125002, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Dugtrio": ItemData(125100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Dugtrio": ItemData(125101, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Dugtrio (Punk)": ItemData(125102, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Shiny Meowth": ItemData(125200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Gigantamax Meowth": ItemData(125201, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Alolan Meowth": ItemData(125202, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Galarian Meowth": ItemData(125203, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Meowth (Phanpy)": ItemData(125204, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Persian": ItemData(125300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Persian": ItemData(125301, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Psyduck": ItemData(125400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Psyduck (Dark Mage)": ItemData(125401, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Not Implemented']),
    "Shiny Golduck": ItemData(125500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Mankey": ItemData(125600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Mankey": ItemData(125601, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Primeape": ItemData(125700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Primeape": ItemData(125701, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Growlithe": ItemData(125800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Hisuian Growlithe": ItemData(125801, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hisui Pokemon', 'Not Implemented']),
    "Shiny Arcanine": ItemData(125900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Hisuian Arcanine": ItemData(125901, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hisui Pokemon', 'Not Implemented']),
    "Shiny Noble Arcanine": ItemData(125902, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hisui Pokemon', 'Not Implemented']),
    "Shiny Poliwag": ItemData(126000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Poliwhirl": ItemData(126100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Poliwhirl": ItemData(126101, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Poliwrath": ItemData(126200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Abra": ItemData(126300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Kadabra": ItemData(126400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alakazam": ItemData(126500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Mega Alakazam": ItemData(126501, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Machop": ItemData(126600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Machoke": ItemData(126700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Machamp": ItemData(126800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Gigantamax Machamp": ItemData(126801, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Bellsprout": ItemData(126900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Bellsprout": ItemData(126901, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Weepinbell": ItemData(127000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Valencian Weepinbell": ItemData(127001, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Weepinbell (Fancy)": ItemData(127002, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Shiny Victreebel": ItemData(127100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Tentacool": ItemData(127200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Tentacruel": ItemData(127300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Geodude": ItemData(127400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Geodude": ItemData(127401, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Pinkan Geodude": ItemData(127402, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Graveler": ItemData(127500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Graveler": ItemData(127501, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Golem": ItemData(127600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Golem": ItemData(127601, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Ponyta": ItemData(127700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Galarian Ponyta": ItemData(127701, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Rapidash": ItemData(127800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Galarian Rapidash": ItemData(127801, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Slowpoke": ItemData(127900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Galarian Slowpoke": ItemData(127901, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Slowbro": ItemData(128000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Mega Slowbro": ItemData(128001, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Galarian Slowbro": ItemData(128002, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Magnemite": ItemData(128100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Magneton": ItemData(128200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Farfetch'd": ItemData(128300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Galarian Farfetch'd": ItemData(128301, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Doduo": ItemData(128400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Dodrio": ItemData(128500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Dodrio": ItemData(128501, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Seel": ItemData(128600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Dewgong": ItemData(128700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Grimer": ItemData(128800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Grimer": ItemData(128801, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Muk": ItemData(128900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Muk": ItemData(128901, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Shellder": ItemData(129000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Cloyster": ItemData(129100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Gastly": ItemData(129200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Haunter": ItemData(129300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Gengar": ItemData(129400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Mega Gengar": ItemData(129401, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Gigantamax Gengar": ItemData(129402, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Gengar (Punk)": ItemData(129403, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Shiny Onix": ItemData(129500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Crystal Onix": ItemData(129501, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Onix (Rocker)": ItemData(129502, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Shiny Drowzee": ItemData(129600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Hypno": ItemData(129700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Krabby": ItemData(129800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Kingler": ItemData(129900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Gigantamax Kingler": ItemData(129901, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Voltorb": ItemData(130000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Hisuian Voltorb": ItemData(130001, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hisui Pokemon', 'Not Implemented']),
    "Shiny Electrode": ItemData(130100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Hisuian Electrode": ItemData(130101, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hisui Pokemon', 'Not Implemented']),
    "Shiny Noble Electrode": ItemData(130102, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hisui Pokemon', 'Not Implemented']),
    "Shiny Exeggcute": ItemData(130200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Exeggcute (Single)": ItemData(130201, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon']),
    "Shiny Exeggutor": ItemData(130300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Exeggutor": ItemData(130301, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Pinkan Exeggutor": ItemData(130302, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Cubone": ItemData(130400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Marowak": ItemData(130500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Alolan Marowak": ItemData(130501, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Totem Marowak": ItemData(130502, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Hitmonlee": ItemData(130600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Hitmonchan": ItemData(130700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Lickitung": ItemData(130800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Koffing": ItemData(130900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Weezing": ItemData(131000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Galarian Weezing": ItemData(131001, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Pinkan Weezing": ItemData(131002, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Rhyhorn": ItemData(131100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Rhyhorn": ItemData(131101, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Rhydon": ItemData(131200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Rhydon": ItemData(131201, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Chansey": ItemData(131300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Charity Chansey": ItemData(131301, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon']),
    "Shiny Tangela": ItemData(131400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Tangela (Pom-pom)": ItemData(131401, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Shiny Kangaskhan": ItemData(131500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Mega Kangaskhan": ItemData(131501, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Baby Kangaskhan": ItemData(131502, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon']),
    "Shiny Horsea": ItemData(131600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Seadra": ItemData(131700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Goldeen": ItemData(131800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Goldeen (Diva)": ItemData(131801, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Unobtainable', 'Not Implemented']),
    "Shiny Seaking": ItemData(131900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Staryu": ItemData(132000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Starmie": ItemData(132100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Mr. Mime": ItemData(132200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Galarian Mr. Mime": ItemData(132201, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Scyther": ItemData(132300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Scyther": ItemData(132301, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Jynx": ItemData(132400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Santa Jynx": ItemData(132401, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Seasonal Events', 'Merry Christmas']),
    "Shiny Electabuzz": ItemData(132500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinkan Electabuzz": ItemData(132501, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Magmar": ItemData(132600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Pinsir": ItemData(132700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Mega Pinsir": ItemData(132701, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Tauros": ItemData(132800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Paldean Tauros (Combat)": ItemData(132801, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Paldea Pokemon', 'Not Implemented']),
    "Shiny Paldean Tauros (Blaze)": ItemData(132802, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Paldea Pokemon', 'Not Implemented']),
    "Shiny Paldean Tauros (Aqua)": ItemData(132803, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Paldea Pokemon', 'Not Implemented']),
    "Shiny Magikarp": ItemData(132900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Magikarp Skelly": ItemData(132901, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Calico (Orange, White)": ItemData(132902, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Calico (Orange, White, Black)": ItemData(132903, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Calico (White, Orange)": ItemData(132904, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Calico (Orange, Gold)": ItemData(132905, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Orange Two-Tone": ItemData(132906, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Orange Orca": ItemData(132907, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Orange Dapples": ItemData(132908, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Pink Two-Tone": ItemData(132909, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Pink Orca": ItemData(132910, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Pink Dapples": ItemData(132911, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Grey Bubbles": ItemData(132912, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Grey Diamonds": ItemData(132913, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Grey Patches": ItemData(132914, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Purple Bubbles": ItemData(132915, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Purple Diamonds": ItemData(132916, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Roaming Pokemon', 'Not Implemented']),
    "Shiny Magikarp Purple Patches": ItemData(132917, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Apricot Tiger": ItemData(132918, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Apricot Zebra": ItemData(132919, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Apricot Stripes": ItemData(132920, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Brown Tiger": ItemData(132921, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Brown Zebra": ItemData(132922, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Brown Stripes": ItemData(132923, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Orange Forehead": ItemData(132924, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Orange Mask": ItemData(132925, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Black Forehead": ItemData(132926, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Black Mask": ItemData(132927, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Blue Raindrops": ItemData(132928, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Saucy Blue": ItemData(132929, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Magikarp Violet Raindrops": ItemData(132930, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Roaming Pokemon', 'Not Implemented']),
    "Shiny Magikarp Saucy Violet": ItemData(132931, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Not Implemented']),
    "Shiny Magikarp (Feebas)": ItemData(132932, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Magikarp (Pirate)": ItemData(132933, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Seasonal Events', 'A Pirate\'s Life']),
    "Shiny Gyarados": ItemData(133000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Mega Gyarados": ItemData(133001, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Gyarados (Captain)": ItemData(133002, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Seasonal Events', 'A Pirate\'s Life']),
    "Shiny Lapras": ItemData(133100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Gigantamax Lapras": ItemData(133101, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Ditto": ItemData(133200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Ditto (Magikarp)": ItemData(133201, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Alola Pokemon', 'Not Implemented']),
    "Shiny Eevee": ItemData(133300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Gigantamax Eevee": ItemData(133301, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Let's Go Eevee": ItemData(133302, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Roaming Pokemon', 'Seasonal Events', "Let's Go"]),
    "Shiny Vaporeon": ItemData(133400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Jolteon": ItemData(133500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Flareon": ItemData(133600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Porygon": ItemData(133700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Omanyte": ItemData(133800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Omastar": ItemData(133900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Kabuto": ItemData(134000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Kabutops": ItemData(134100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Aerodactyl": ItemData(134200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Mega Aerodactyl": ItemData(134201, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Snorlax": ItemData(134300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Gigantamax Snorlax": ItemData(134301, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Santa Snorlax": ItemData(134302, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Roaming Pokemon', 'Seasonal Events', 'Merry Christmas']),
    "Shiny Snorlax (Snowman)": ItemData(134303, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Seasonal Events', 'Merry Christmas']),
    "Shiny Articuno": ItemData(134400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Galarian Articuno": ItemData(134401, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Zapdos": ItemData(134500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Galarian Zapdos": ItemData(134501, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Moltres": ItemData(134600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Galarian Moltres": ItemData(134601, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Dratini": ItemData(134700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Dragonair": ItemData(134800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Dragonite": ItemData(134900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Mewtwo": ItemData(135000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon']),
    "Shiny Mega Mewtwo X": ItemData(135001, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Mega Mewtwo Y": ItemData(135002, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Armored Mewtwo": ItemData(135003, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Alt Pokemon', 'Seasonal Events', 'Mewtwo Strikes Back']),
    "Shiny Mew": ItemData(135100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Kanto Pokemon', 'Kanto Shiny Base Pokemon', 'Roaming Pokemon']),
    "Shiny Chikorita": ItemData(135200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Bayleef": ItemData(135300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Meganium": ItemData(135400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Cyndaquil": ItemData(135500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Quilava": ItemData(135600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Typhlosion": ItemData(135700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Hisuian Typhlosion": ItemData(135701, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hisui Pokemon', 'Not Implemented']),
    "Shiny Totodile": ItemData(135800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Croconaw": ItemData(135900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Feraligatr": ItemData(136000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Sentret": ItemData(136100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Furret": ItemData(136200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Hoothoot": ItemData(136300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Noctowl": ItemData(136400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Ledyba": ItemData(136500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Ledian": ItemData(136600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Spinarak": ItemData(136700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Ariados": ItemData(136800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Crobat": ItemData(136900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Chinchou": ItemData(137000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Lanturn": ItemData(137100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Pichu": ItemData(137200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Spiky-eared Pichu": ItemData(137201, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Cleffa": ItemData(137300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Igglybuff": ItemData(137400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Togepi": ItemData(137500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Spooky Togepi": ItemData(137501, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon', 'Seasonal Events', 'Halloween']),
    "Shiny Togepi (Flowering Crown)": ItemData(137502, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon', 'Seasonal Events', 'Easter']),
    "Shiny Togetic": ItemData(137600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Spooky Togetic": ItemData(137601, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon', 'Seasonal Events', 'Halloween']),
    "Shiny Natu": ItemData(137700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Xatu": ItemData(137800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Mareep": ItemData(137900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Flaaffy": ItemData(138000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Ampharos": ItemData(138100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Mega Ampharos": ItemData(138101, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Bellossom": ItemData(138200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Marill": ItemData(138300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Azumarill": ItemData(138400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Sudowoodo": ItemData(138500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Sudowoodo (Golden)": ItemData(138501, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Politoed": ItemData(138600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Hoppip": ItemData(138700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Hoppip (Chimecho)": ItemData(138701, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Skiploom": ItemData(138800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Jumpluff": ItemData(138900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Aipom": ItemData(139000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Sunkern": ItemData(139100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Sunflora": ItemData(139200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Yanma": ItemData(139300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Wooper": ItemData(139400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Paldean Wooper": ItemData(139401, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Paldea Pokemon', 'Not Implemented']),
    "Shiny Quagsire": ItemData(139500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Espeon": ItemData(139600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Umbreon": ItemData(139700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Murkrow": ItemData(139800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Slowking": ItemData(139900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Galarian Slowking": ItemData(139901, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Misdreavus": ItemData(140000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Unown (A)": ItemData(140100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Unown (B)": ItemData(140101, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (C)": ItemData(140102, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon', 'Redeemable Code']),
    "Shiny Unown (D)": ItemData(140103, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon', 'Redeemable Code']),
    "Shiny Unown (E)": ItemData(140104, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Sinnoh Pokemon', 'Not Implemented']),
    "Shiny Unown (F)": ItemData(140105, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (G)": ItemData(140106, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (H)": ItemData(140107, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (I)": ItemData(140108, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon', 'Redeemable Code']),
    "Shiny Unown (J)": ItemData(140109, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (K)": ItemData(140110, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (L)": ItemData(140111, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (M)": ItemData(140112, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (N)": ItemData(140113, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (O)": ItemData(140114, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon', 'Redeemable Code']),
    "Shiny Unown (P)": ItemData(140115, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (Q)": ItemData(140116, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (R)": ItemData(140117, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon', 'Redeemable Code']),
    "Shiny Unown (S)": ItemData(140118, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon', 'Redeemable Code']),
    "Shiny Unown (T)": ItemData(140119, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (U)": ItemData(140120, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (V)": ItemData(140121, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (W)": ItemData(140122, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (X)": ItemData(140123, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (Y)": ItemData(140124, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (Z)": ItemData(140125, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Unown (!)": ItemData(140126, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Unown (?)": ItemData(140127, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Wobbuffet": ItemData(140200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Girafarig": ItemData(140300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Pineco": ItemData(140400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Forretress": ItemData(140500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Dunsparce": ItemData(140600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Gligar": ItemData(140700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Steelix": ItemData(140800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Mega Steelix": ItemData(140801, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Crystal Steelix": ItemData(140802, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Snubbull": ItemData(140900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Granbull": ItemData(141000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Qwilfish": ItemData(141100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Hisuian Qwilfish": ItemData(141101, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hisui Pokemon', 'Not Implemented']),
    "Shiny Scizor": ItemData(141200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Mega Scizor": ItemData(141201, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Shuckle": ItemData(141300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Shuckle (Corked)": ItemData(141301, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon', 'Wanderers', 'Fourth Gen Berries']),
    "Shiny Heracross": ItemData(141400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Mega Heracross": ItemData(141401, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Sneasel": ItemData(141500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Hisuian Sneasel": ItemData(141501, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hisui Pokemon', 'Not Implemented']),
    "Shiny Teddiursa": ItemData(141600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Ursaring": ItemData(141700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Slugma": ItemData(141800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Magcargo": ItemData(141900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Swinub": ItemData(142000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Piloswine": ItemData(142100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Corsola": ItemData(142200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Galarian Corsola": ItemData(142201, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Remoraid": ItemData(142300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Octillery": ItemData(142400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Delibird": ItemData(142500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Mantine": ItemData(142600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Skarmory": ItemData(142700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Houndour": ItemData(142800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Houndoom": ItemData(142900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Mega Houndoom": ItemData(142901, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Kingdra": ItemData(143000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Phanpy": ItemData(143100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Donphan": ItemData(143200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Porygon2": ItemData(143300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Stantler": ItemData(143400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Reindeer Stantler": ItemData(143401, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon', 'Seasonal Events', 'Merry Christmas']),
    "Shiny Smeargle": ItemData(143500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Tyrogue": ItemData(143600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Hitmontop": ItemData(143700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Smoochum": ItemData(143800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Elekid": ItemData(143900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Magby": ItemData(144000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Miltank": ItemData(144100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Blissey": ItemData(144200, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Blessing Blissey": ItemData(144201, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon']),
    "Shiny Raikou": ItemData(144300, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon', 'Roaming Pokemon']),
    "Shiny Entei": ItemData(144400, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon', 'Roaming Pokemon']),
    "Shiny Suicune": ItemData(144500, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Larvitar": ItemData(144600, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Pupitar": ItemData(144700, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Tyranitar": ItemData(144800, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Mega Tyranitar": ItemData(144801, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Kalos Pokemon', 'Not Implemented']),
    "Shiny Lugia": ItemData(144900, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny XD001": ItemData(144901, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Hoenn Pokemon', 'Not Implemented']),
    "Shiny Ho-Oh": ItemData(145000, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Celebi": ItemData(145100, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Base Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Base Pokemon']),
    "Shiny Flowering Celebi": ItemData(145101, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Galar Pokemon', 'Not Implemented']),
    "Shiny Grinch Celebi": ItemData(145102, ItemClassification.progression, ['Shiny Pokemon', 'Shiny Alt Pokemon', 'Shiny Johto Pokemon', 'Johto Shiny Alt Pokemon', 'Seasonal Events', 'Merry Christmas']),


    # Shadow Pokemon (225100 - 327600ish) ShadowID = id * 100 + 225000

    # Purify Shadow Pokemon (330100 - 432600ish) PurifyID = id * 100 + 330000

    # Pokerus Infected (435100 - 537600ish) PokerusID = id * 100 + 435000

    # Pokerus Resistant (540100 - 642600ish) PokerusID = id * 100 + 540000

    # Gem Upgrades (645001 - 645720)

    # Victory
    "Victory!": ItemData(1000000, ItemClassification.progression, ['Victory']),
}

item_groups = {}
for item, data in item_table.items():
    for group in data.groups:
        item_groups[group] = item_groups.get(group, []) + [item]
    
filler_items = [
    "100000 Pokedollars",
    "10000 Dungeon Tokens",
    "1000 Quest Points",
    "100 Diamonds",
    "1000 Farm Points",
    "100 Contest Tokens",
    "100 Pokeballs",
    "75 Greatballs",
    "50 Ultraballs",
    "1 Masterball",
    "10 X Attacks",
    "10 X Clicks",
    "10 Lucky Eggs",
    "10 Token Collectors",
    "10 Dowsing Machines",
    "10 Lucky Incense",
    "1 Carbos",
    "1 Calcium",
    "1 Protein",
]

FILLER_ID_START = 1000001
item_name_to_id = {name: data.id for name, data in item_table.items()}
for item in filler_items:
    item_name_to_id[item] = FILLER_ID_START + filler_items.index(item)

# Every item must have a unique integer ID associated with it.
# We will have a lookup from item name to ID here that, in world.py, we will import and bind to the world class.
# Even if an item doesn't exist on specific options, it must be present in this lookup.
# ITEM_NAME_TO_ID = {
#     "Key": 1,
#     "Sword": 2,
#     "Shield": 3,
#     "Hammer": 4,
#     "Health Upgrade": 5,
#     "Confetti Cannon": 6,
#     "Math Trap": 7,
# }

# Items should have a defined default classification.
# In our case, we will make a dictionary from item name to classification.
# DEFAULT_ITEM_CLASSIFICATIONS = {
#     "Key": ItemClassification.progression,
#     "Sword": ItemClassification.progression | ItemClassification.useful,  # Items can have multiple classifications.
#     "Shield": ItemClassification.progression,
#     "Hammer": ItemClassification.progression,
#     "Health Upgrade": ItemClassification.useful,
#     "Confetti Cannon": ItemClassification.filler,
#     "Math Trap": ItemClassification.trap,
# }


# Each Item instance must correctly report the "game" it belongs to.
# To make this simple, it is common practice to subclass the basic Item class and override the "game" field.
class PokeclickerItem(Item):
    game = "Pokeclicker"


# Ontop of our regular itempool, our world must be able to create arbitrary amounts of filler as requested by core.
# To do this, it must define a function called world.get_filler_item_name(), which we will define in world.py later.
# For now, let's make a function that returns the name of a random filler item here in items.py.
def get_random_filler_item_name(world: PokeclickerWorld) -> str:
    return world.random.choice(filler_items)

def is_item_enabled(world: PokeclickerWorld, item_name: str, ignored_groups: tuple[str, ...] = ()) -> bool:
    item = world.item_table.get(item_name)
    if not item:
        return False
    script_name = {
        "Progressive Auto Clicker Script": "Enhanced Auto Clicker Script",
        "Progressive Auto Safari Zone Script": "Auto Safari Zone Script",
    }.get(item_name, item_name)
    if "Scripts" in item.groups and script_name in world.options.disable_scripts_by_name.value:
        return False
    for group in item.groups:
        if group not in ignored_groups and Helpers.is_category_enabled(world, group) is False:
            return False
    return True

def create_item_with_correct_classification(world: PokeclickerWorld, name: str) -> PokeclickerItem:
    if name in filler_items:
        classification = ItemClassification.filler
        id = FILLER_ID_START + filler_items.index(name)
    else:
        item = world.item_table[name]
        if "Oak Items" in item.groups and world.options.oak_item_level_sanity:
            classification = ItemClassification.progression
        elif "Gem Case" == name and world.options.gem_upgrade_sanity:
            classification = ItemClassification.progression
        elif "Shiny Charm" == name and world.options.shiny_pokemon_require_shiny_charm.value:
            classification = ItemClassification.progression
        else:
            classification = item.classification
        id = item.id

    return PokeclickerItem(name, classification, id, world.player)


# With those two helper functions defined, let's now get to actually creating and submitting our itempool.
def create_all_items(world: PokeclickerWorld) -> None:
    # This is the function in which we will create all the items that this world submits to the multiworld item pool.
    # There must be exactly as many items as there are locations.
    # In our case, there are either six or seven locations.
    # We must make sure that when there are six locations, there are six items,
    # and when there are seven locations, there are seven items.

    # Creating items should generally be done via the world's create_item method.
    # First, we create a list containing all the items that always exist.

    itempool: list[Item] = []

    for name, item in world.item_table.items():

        if name == "Progressive Auto Clicker Script":
            count = world.options.auto_clicker_num_intervals.value
        elif "Multiplier" in name:
            multiplier_option = name.removeprefix("Progressive ").removeprefix("Trap: Regressive ").lower().replace(" ", "_")
            difference = (
                getattr(world.options, f"{multiplier_option}_ending_value").value
                - getattr(world.options, f"{multiplier_option}_starting_value").value
            )
            count = difference if name.startswith("Progressive ") else -difference
        else:
            count = item.count

        if count <= 0:
            world.item_table[name].count = 0
            continue

        world.item_table[name].count = count

        if item.id is None:
            continue
        if not is_item_enabled(world, name):
            continue

        for _ in range(count):
            if world.debug:
                print(f"Adding item: {name}")
            itempool.append(world.create_item(name))

    # # Some items may only exist if the player enables certain options.
    # # In our case, If the hammer option is enabled, the sixth item is the Hammer.
    # # Otherwise, we add a filler Confetti Cannon.
    # if world.options.hammer:
    #     # Once again, it is important to stress that even though the Hammer doesn't always exist,
    #     # it must be present in the worlds item_name_to_id.
    #     # Whether it is actually in the itempool is determined purely by whether we create and add the item here.
    #     itempool.append(world.create_item("Hammer"))

    # Archipelago requires that each world submits as many locations as it submits items.
    # This is where we can use our filler and trap items.
    # APQuest has two of these: The Confetti Cannon and the Math Trap.
    # (Unfortunately, Archipelago is a bit ambiguous about its terminology here:
    #  "filler" is an ItemClassification separate from "trap", but in a lot of its functions,
    #  Archipelago will use "filler" to just mean "an additional item created to fill out the itempool".
    #  "Filler" in this sense can technically have any ItemClassification,
    #  but most commonly ItemClassification.filler or ItemClassification.trap.
    #  Starting here, the word "filler" will be used to collectively refer to APQuest's Confetti Cannon and Math Trap,
    #  which are ItemClassification.filler and ItemClassification.trap respectively.)
    # Creating filler items works the same as any other item. But there is a question:
    # How many filler items do we actually need to create?
    # In regions.py, we created either six or seven locations depending on the "extra_starting_chest" option.
    # In this function, we have created five or six items depending on whether the "hammer" option is enabled.
    # We *could* have a really complicated if-else tree checking the options again, but there is a better way.
    # We can compare the size of our itempool so far to the number of locations in our world.

    # The length of our itempool is easy to determine, since we have it as a list.
    number_of_items = len(itempool)

    # The number of locations is also easy to determine, but we have to be careful.
    # Just calling len(world.get_locations()) would report an incorrect number, because of our *event locations*.
    # What we actually want is the number of *unfilled* locations. Luckily, there is a helper method for this:
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))

    # Now, we just subtract the number of items from the number of locations to get the number of empty item slots.
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items

    # Finally, we create that many filler items and add them to the itempool.
    # To create our filler, we could just use world.create_item("Confetti Cannon").
    # But there is an alternative that works even better for most worlds, including APQuest.
    # As discussed above, our world must have a get_filler_item_name() function defined,
    # which must return the name of an infinitely repeatable filler item.
    # Defining this function enables the use of a helper function called world.create_filler().
    # You can just use this function directly to create as many filler items as you need to complete your itempool.
    # itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]

    for _ in range(needed_number_of_filler_items):
        name = get_random_filler_item_name(world)
        id = FILLER_ID_START + filler_items.index(name)
        classification = ItemClassification.filler
        itempool.append(PokeclickerItem(name, classification, id, world.player))

    # But... is that the right option for your game? Let's explore that.
    # For some games, the concepts of "regular itempool filler" and "additionally created filler" are different.
    # These games might want / require specific amounts of specific filler items in their regular pool.
    # To achieve this, they will have to intentionally create the correct quantities using world.create_item().
    # They may still use world.create_filler() to fill up the rest of their itempool with "repeatable filler",
    # after creating their "specific quantity" filler and still having room left over.

    # But there are many other games which *only* have infinitely repeatable filler items.
    # They don't care about specific amounts of specific filler items, instead only caring about the proportions.
    # In this case, world.create_filler() can just be used for the entire filler itempool.
    # APQuest is one of these games:
    # Regardless of whether it's filler for the regular itempool or additional filler for item links / etc.,
    # we always just want a Confetti Cannon or a Math Trap depending on the "trap_chance" option.
    # We defined this behavior in our get_random_filler_item_name() function, which in world.py,
    # we'll bind to world.get_filler_item_name(). So, we can just use world.create_filler() for all of our filler.

    # Anyway. With our world's itempool finalized, we now need to submit it to the multiworld itempool.
    # This is how the generator actually knows about the existence of our items.
    world.multiworld.itempool += itempool

    # # Sometimes, you might want the player to start with certain items already in their inventory.
    # # These items are called "precollected items".
    # # They will be sent as soon as they connect for the first time (depending on your client's item handling flag).
    # # Players can add precollected items themselves via the generic "start_inventory" option.
    # # If you want to add your own precollected items, you can do so via world.push_precollected().
    # if world.options.start_with_one_confetti_cannon:
    #     # We're adding a filler item, but you can also add progression items to the player's precollected inventory.
    #     starting_confetti_cannon = world.create_item("Confetti Cannon")
    #     world.push_precollected(starting_confetti_cannon)
    if world.options.use_scripts and not world.options.include_scripts_as_items:
        for item in item_groups.get("Scripts", []):
            # Scripts are excluded from the pool in this mode, but still start unlocked.
            if is_item_enabled(world, item, ignored_groups=("Scripts",)):
                for _ in range(world.item_table[item].count):
                    world.push_precollected(world.create_item(item))

def handle_goal(world: PokeclickerWorld):
    goal = str(world.options.goal).strip("Goal(").strip(")")
    world.location_data[goal].place_item = world.location_data[goal].original_item
    world.location_id_to_alias[world.location_data[goal].id] = "Goal"

def set_place_items(world: PokeclickerWorld):
    # Early Town Map
    world.multiworld.early_items[world.player]["Town Map"] = world.options.early_town_map

    # Early Dungeon Ticket
    if world.options.early_dungeon_ticket:
        if world.options.dexsanity.value == 4:
            world.multiworld.early_items[world.player]["Dungeon Ticket"] = world.options.early_dungeon_ticket
        else:
            locations = ["Blue 1", "Purchase the Dungeon Ticket in Viridian City"]
            location_name = world.random.choice(locations)
            world.location_data[location_name].place_item = "Dungeon Ticket"

    # Dexsanity
    if world.options.dexsanity.value == 2: # Per Region
        for location in world.location_data.values():
            if "Pokemon Locations" in location.groups:
                region = location.region.split(" ")[0]
                if region == "Route":
                    region = "Kanto"
                location.place_item_category = [f"{region} Pokemon"]
                if world.options.shiny_sanity.value and world.options.shinies_with_normal_pokemon.value:
                    location.place_item_category.append(f"Shiny {region} Pokemon")
            if "Shiny Pokemon Locations" in location.groups:
                region = location.region.split(" ")[0]
                if region == "Route":
                    region = "Kanto"
                location.place_item_category = [f"Shiny {region} Pokemon"]
                if world.options.shiny_sanity.value and world.options.shinies_with_normal_pokemon.value:
                    location.place_item_category.append(f"{region} Pokemon")
    if world.options.dexsanity.value == 3: # Shuffled
        for location in world.location_data.values():
            if "Pokemon Locations" in location.groups:
                location.place_item_category = ["Pokemon"]
                if world.options.shiny_sanity.value and world.options.shinies_with_normal_pokemon.value:
                    location.place_item_category.append("Shiny Pokemon")
            if "Shiny Pokemon Locations" in location.groups:
                location.place_item_category = ["Shiny Pokemon"]
                if world.options.shiny_sanity.value and world.options.shinies_with_normal_pokemon.value:
                    location.place_item_category.append("Pokemon")

    # Badge Randomization
    if world.options.badge_randomization.value == 0:
        for location_name in world.location_name_groups["Gyms"]:
            world.location_data[location_name].place_item = world.location_data[location_name].original_item

    # No Click Attack
    if world.options.no_click_attack and world.options.dexsanity.value >= 2:
        world.location_data["Capture Bulbasaur"].place_item_category = ["Kanto Pokemon"]
        world.location_data["Capture Charmander"].place_item_category = ["Kanto Pokemon"]
        world.location_data["Capture Squirtle"].place_item_category = ["Kanto Pokemon"]
        world.location_data["Capture Pikachu"].place_item_category = ["Kanto Pokemon"]

def debug(world: PokeclickerWorld):
    """Print the enabled Pokémon locations and Pokémon items for this player."""
    pokemon_locations = sorted(
        location.name
        for location in world.multiworld.get_locations(player=world.player)
        if "Pokemon Locations" in world.location_data[location.name].groups
    )
    pokemon_items = sorted(
        item.name
        for item in world.multiworld.itempool
        if item.player == world.player
        and item.name in world.item_table
        and "Pokemon" in world.item_table[item.name].groups
    )

    print(f"Pokeclicker Pokémon pool debug for player {world.player} (Dexsanity: {world.options.dexsanity})")
    print(f"Enabled Pokémon locations ({len(pokemon_locations)}):")
    for location_name in pokemon_locations:
        print(f"  {location_name}")

    print(f"Available Pokémon items ({len(pokemon_items)}):")
    for item_name in pokemon_items:
        print(f"  {item_name}")

    print(f"Pokémon location/item difference: {len(pokemon_locations) - len(pokemon_items):+d}")

def _evolution_predecessor_forbids(world: PokeclickerWorld) -> dict[str, set[str]]:
    from .pokemon_data import POKEMON_RULES

    forbids: dict[str, set[str]] = {}
    for location_name, location in world.location_data.items():
        if "Pokemon Locations" not in location.groups or not location.original_item:
            continue

        pokemon = POKEMON_RULES.get(location.original_item)
        if pokemon is None:
            continue

        predecessors = set()
        for evolution in pokemon.get("evolution", ()):
            predecessor = evolution.get("prev")
            if isinstance(predecessor, str) and predecessor in world.item_table:
                predecessors.add(predecessor)
        if predecessors:
            forbids[location_name] = predecessors

    return forbids

def pre_place_items(world):
    def _as_list(value):
        if value is None:
            return []
        if isinstance(value, list):
            return value
        return [value]

    evolution_predecessor_forbids = _evolution_predecessor_forbids(world)

    # Handle item forbidding
    manual_locations_with_forbid = {name: location for name, location in world.location_data.items() if location.dont_place_item or location.dont_place_item_category}
    locations_with_forbid = [
        location
        for location in world.multiworld.get_unfilled_locations(player=world.player)
        if location.name in manual_locations_with_forbid or location.name in evolution_predecessor_forbids
    ]
    for location in locations_with_forbid:
        manual_location = manual_locations_with_forbid.get(location.name)
        forbidden_item_names = set(evolution_predecessor_forbids.get(location.name, ()))

        if manual_location and manual_location.dont_place_item:
            forbidden_item_names.update(i for i in world.item_table.keys() if i in manual_location.dont_place_item)

        if manual_location and manual_location.dont_place_item_category:
            forbidden_item_names.update(
                item_name
                for item_name, item_data in world.item_table.items()
                if set(item_data.groups).intersection(manual_location.dont_place_item_category)
            )

        if forbidden_item_names:
            forbid_items_for_player(location, forbidden_item_names, world.player)

    # Handle specific item placements using fill_restrictive
    manual_locations_with_placements = {name: location for name, location in world.location_data.items() if location.place_item or location.place_item_category}
    locations_with_placements = [l for l in world.multiworld.get_unfilled_locations(player=world.player) if l.name in manual_locations_with_placements.keys()]
    for location in locations_with_placements:
        location_data = manual_locations_with_placements[location.name]
        eligible_items = []
        eligible_item_names = []
        forbidden_item_names = list(evolution_predecessor_forbids.get(location.name, ()))
        place_messages = []
        forbid_messages = []

        #First we get possible items names
        if location_data.place_item:
            place_item_names = _as_list(location_data.place_item)
            eligible_item_names += place_item_names
            place_messages.append('", "'.join(place_item_names))

        if location_data.place_item_category:
            eligible_item_names += [
                item_name
                for item_name, item_data in world.item_table.items()
                if set(item_data.groups).intersection(location_data.place_item_category)
            ]
            place_messages.append('", "'.join(location_data.place_item_category) + " category(ies)")

        # Second we check for forbidden items names
        if location_data.dont_place_item:
            dont_place_item_names = _as_list(location_data.dont_place_item)
            forbidden_item_names += dont_place_item_names
            forbid_messages.append('", "'.join(dont_place_item_names) + ' items')

        if location_data.dont_place_item_category:
            forbidden_item_names += [
                item_name
                for item_name, item_data in world.item_table.items()
                if set(item_data.groups).intersection(location_data.dont_place_item_category)
            ]
            forbid_messages.append('", "'.join(location_data.dont_place_item_category) + ' category(ies)')

        # If we forbid some names, check for those in the possible names and remove them
        if forbidden_item_names:
            eligible_item_names = [name for name in eligible_item_names if name not in forbidden_item_names]

        if eligible_item_names:
            eligible_items = [item for item in world.multiworld.itempool if item.player == world.player and item.name in eligible_item_names]

        if len(eligible_items) == 0:
            nl = "\n"
            if forbidden_item_names:
                raise Exception(f'Could not find a suitable item to place at "{location.name}".\n    No items that match "{f"{nl}     or ".join(place_messages)}"\n    Maybe because of forbidden "{f"{nl}     or ".join(forbid_messages)}"')
            raise Exception(f'Could not find a suitable item to place at "{location.name}". \n    No items that match "{f"{nl}     or ".join(place_messages)}"')

        item_to_place = world.random.choice(eligible_items)
        if world.debug:
            print(f'Placing {item_to_place} at location "{location.name}"')
        location.place_locked_item(item_to_place)

        # remove the item we're about to place from the pool so it isn't placed twice
        world.multiworld.itempool.remove(item_to_place)
