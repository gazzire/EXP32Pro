import pathlib, re, unittest

FOLDER = pathlib.Path(__file__).parents[1] / "skills" / "esp32pro" / "automation" / "power_outage"
CODE = (FOLDER / "power_outage.ino").read_text(encoding="utf-8")
DOC = (FOLDER / "README.md").read_text(encoding="utf-8")


class RecipeTest(unittest.TestCase):
    def test_documented_pins(self):
        for block in re.findall(r"const int PIN_\w+ = (\d+);", CODE):
            self.assertRegex(DOC, rf"GPIO{block}\b")

    def test_uses_the_shared_base(self):
        for call in ("notifyBegin()", "notifyLoop()", "notify("):
            self.assertIn(call, CODE)

    def test_sense_voltage_is_safe(self):
        volts = 5.25 * 33 / (22 + 33)
        self.assertLess(volts, 3.3)
        self.assertIn("22 k", DOC)
        self.assertIn("33 k", DOC)
