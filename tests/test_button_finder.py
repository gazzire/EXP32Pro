import json, pathlib, re, unittest

SKILL = pathlib.Path(__file__).parents[1] / "skills" / "esp32pro"


class ButtonFinderTest(unittest.TestCase):
    def test_every_chip_and_no_usb_pins(self):
        code = (SKILL / "firmware" / "button_finder" / "button_finder.ino").read_text(encoding="utf-8")
        for c in json.loads((SKILL / "data" / "chips.json").read_text(encoding="utf-8")):
            target = c["name"].replace("-", "")
            m = re.search(rf"IDF_TARGET_{target}\)\nconst int PINS\[\] = \{{([^}}]*)\}}", code)
            self.assertIsNotNone(m, target)
            pins = {int(p) for p in m.group(1).split(",")}
            self.assertFalse(pins & set(c["usb_gpio"] or []), target)
            self.assertIn(c["boot_gpio"], pins, target)
