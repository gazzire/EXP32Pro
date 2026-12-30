import pathlib, re, unittest

FOLDER = pathlib.Path(__file__).parents[1] / "skills" / "esp32pro" / "automation" / "water_tank"
CODE = (FOLDER / "water_tank.ino").read_text(encoding="utf-8")
DOC = (FOLDER / "README.md").read_text(encoding="utf-8")


class RecipeTest(unittest.TestCase):
    def test_documented_pins(self):
        for block in re.findall(r"const int PIN_\w+ = (\d+);", CODE):
            self.assertRegex(DOC, rf"GPIO{block}\b")

    def test_uses_the_shared_base(self):
        for call in ("notifyBegin()", "notifyLoop()", "notify("):
            self.assertIn(call, CODE)

    def test_both_floats_use_pull_ups(self):
        self.assertIn("pinMode(PIN_LOW, INPUT_PULLUP)", CODE)
        self.assertIn("pinMode(PIN_HIGH, INPUT_PULLUP)", CODE)
