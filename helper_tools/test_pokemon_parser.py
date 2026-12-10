import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from helper_tools import pokemon_parser


class SpecialRoutePokemonTest(unittest.TestCase):
    def generate(self, routes=None):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "output.py"
            routes_path = pokemon_parser.ROUTES_PATH
            if routes is not None:
                routes_path = Path(directory) / "RouteData.ts"
                routes_path.write_text(routes, encoding="utf-8")
            with patch.multiple(pokemon_parser, OUTPUT_PATH=output, ROUTES_PATH=routes_path):
                with contextlib.redirect_stdout(io.StringIO()):
                    pokemon_parser.compile_pokemon_dictionary()
            return output.read_text(encoding="utf-8")

    def pokemon_entry(self, output, name):
        start = output.index(f"    {name!r}: {{")
        return output[start:output.index("\n    },", start) + len("\n    },")]

    def test_weighted_unconditional_pokemon_from_real_routes(self):
        output = self.generate()
        for name in ("Magikarp Grey Bubbles", "Magikarp Grey Patches", "Magikarp Orange Dapples"):
            with self.subTest(name=name):
                entry = self.pokemon_entry(output, name)
                self.assertIn("'heal_league_bridge'", entry)
                self.assertIn("land:", entry)
        self.assertIn("'master_league_pier'", self.pokemon_entry(output, "Magikarp Grey Bubbles"))
        self.assertIn("'great_league_bridge'", self.pokemon_entry(output, "Magikarp Orange Dapples"))

    def test_unconditional_and_conditional_specials_keep_route_semantics(self):
        output = self.generate("""
            new RegionRoute('Test Route', Region.kanto, 1, new RoutePokemon({
                water: ['Magikarp'],
                special: [
                    new SpecialRoutePokemon(['Kabuto', 'Omanyte'], undefined, 1 / 3),
                    new SpecialRoutePokemon(['Aerodactyl'], null, 2),
                    new SpecialRoutePokemon(['Pikachu']),
                    new SpecialRoutePokemon(['Kabutops', 'Armaldo'], new ObtainedPokemonRequirement('Kabutops'), 5),
                    new SpecialRoutePokemon(['Squirtle'], new DayOfWeekRequirement(DayOfWeek.Friday), 9),
                    new SpecialRoutePokemon(['Charmander'], new MultiRequirement([
                        new DayOfWeekRequirement(DayOfWeek.Friday),
                        new ObtainedPokemonRequirement('Kabutops'),
                    ]), 1 / 3),
                ],
            }));
        """)
        for name in ("Kabuto", "Omanyte", "Aerodactyl", "Pikachu", "Squirtle"):
            with self.subTest(name=name):
                entry = self.pokemon_entry(output, name)
                self.assertIn("'test_route'", entry)
                self.assertIn("land:", entry)
        for name in ("Kabutops", "Armaldo", "Charmander"):
            with self.subTest(name=name):
                entry = self.pokemon_entry(output, name)
                self.assertIn("Has('Kabutops')", entry)
                self.assertIn("'test_route'", entry)
                self.assertNotIn("land:", entry)

    def test_unconditional_special_does_not_make_water_require_super_rod(self):
        output = self.generate("""
            new RegionRoute('Test Route', Region.kanto, 1, new RoutePokemon({
                water: ['Magikarp'],
                special: [new SpecialRoutePokemon(['Kabuto'], undefined, 1 / 3)],
            }));
        """)
        magikarp = self.pokemon_entry(output, "Magikarp")
        self.assertIn("land:", magikarp)
        self.assertIn("'test_route'", magikarp)
        self.assertNotIn("water:", magikarp)


if __name__ == "__main__":
    unittest.main()
