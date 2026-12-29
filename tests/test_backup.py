import pathlib, sys, unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "skills" / "esp32pro" / "scripts"))
import backup


class BackupTest(unittest.TestCase):
    def test_command(self):
        self.assertEqual(backup.command("COM6", "a.bin", "esptool"),
                         ["esptool", "--port", "COM6", "read-flash", "0", "ALL", "a.bin"])

    def test_never_overwrites(self):
        self.assertEqual(backup.main(["COM6", __file__]), 1)
