import ast
import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from helper_tools import pokemon_parser


class FarmWanderersTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "output.py"
            with patch.object(pokemon_parser, "OUTPUT_PATH", output):
                with contextlib.redirect_stdout(io.StringIO()):
                    pokemon_parser.compile_pokemon_dictionary()
            module = ast.parse(output.read_text(encoding="utf-8"))
        rules = next(
            node.value for node in module.body
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "POKEMON_RULES"
                    for target in node.targets)
        )
        cls.pokemon = {
            key.value: value for key, value in zip(rules.keys, rules.values)
        }

    def berries_for(self, name):
        entry = self.pokemon[name]
        berries = next(
            value for key, value in zip(entry.keys, entry.values)
            if isinstance(key, ast.Name) and key.id == "farm_wandering"
        )
        return ast.literal_eval(berries)

    def test_specific_wanderers_and_escaped_names(self):
        self.assertIn("Tanga Berry", self.berries_for("Shuckle (Corked)"))
        self.assertIn("Coba Berry", self.berries_for("Farfetch'd"))

    def test_base_and_color_wanderers(self):
        self.assertIn("Cheri Berry", self.berries_for("Tangela"))
        self.assertIn("Tanga Berry", self.berries_for("Tangela"))
        self.assertIn("Tanga Berry", self.berries_for("Burmy (Plant)"))
        self.assertNotIn("Cheri Berry", self.berries_for("Burmy (Plant)"))


if __name__ == "__main__":
    unittest.main()
