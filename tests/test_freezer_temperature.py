import pathlib, re, unittest

FOLDER = pathlib.Path(__file__).parents[1] / "skills" / "esp32pro" / "automation" / "freezer_temperature"
CODE = (FOLDER / "freezer_temperature.ino").read_text(encoding="utf-8")
DOC = (FOLDER / "README.md").read_text(encoding="utf-8")


class RecipeTest(unittest.TestCase):
    def test_documented_pins(self):
        for block in re.findall(r"const int PIN_\w+ = (\d+);", CODE):
            self.assertRegex(DOC, rf"GPIO{block}\b")

    def test_uses_the_shared_base(self):
        for call in ("notifyBegin()", "notifyLoop()", "notify("):
            self.assertIn(call, CODE)

    def test_reading_range_covers_a_freezer(self):
        import math
        series = float(re.search(r"SERIES_OHMS = ([\d.]+)", CODE).group(1))
        for celsius in (-30, -18, 0, 25):
            ohms = 10000 * math.exp(3950 * (1 / (celsius + 273.15) - 1 / 298.15))
            millivolts = 3300 * ohms / (series + ohms)
            self.assertTrue(50 < millivolts < 3150, (celsius, millivolts))
