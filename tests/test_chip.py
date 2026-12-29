import pathlib, sys, unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "skills" / "esp32pro" / "scripts"))
import chip


class ChipTest(unittest.TestCase):
    def test_nine_chips(self):
        self.assertEqual(len(chip.CHIPS), 9)

    def test_find(self):
        self.assertEqual(chip.find("c3")[0]["boot_gpio"], 9)
        self.assertEqual(chip.find("ESP32")[0]["name"], "ESP32")
        self.assertEqual(chip.find("esp32-s3")[0]["cores"], 2)
        self.assertEqual(chip.find("z9"), [])
