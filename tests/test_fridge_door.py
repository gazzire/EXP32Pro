import pathlib, re, unittest

FOLDER = pathlib.Path(__file__).parents[1] / "skills" / "esp32pro" / "automation" / "fridge_door"
CODE = (FOLDER / "fridge_door.ino").read_text(encoding="utf-8")
DOC = (FOLDER / "README.md").read_text(encoding="utf-8")


class RecipeTest(unittest.TestCase):
    def test_documented_pins(self):
        for block in re.findall(r"const int PIN_\w+ = (\d+);", CODE):
            self.assertRegex(DOC, rf"GPIO{block}\b")

    def test_uses_the_shared_base(self):
        for call in ("notifyBegin()", "notifyLoop()", "notify("):
            self.assertIn(call, CODE)

    def test_waits_before_warning(self):
        self.assertIn("INPUT_PULLUP", CODE)
        limit = int(re.search(r"LIMIT_MS = (\d+);", CODE).group(1))
        self.assertGreaterEqual(limit, 30000)
