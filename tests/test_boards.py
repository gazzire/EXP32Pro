import pathlib, unittest

BOARDS = pathlib.Path(__file__).parents[1] / "skills" / "esp32pro" / "boards"


class BoardsTest(unittest.TestCase):
    def test_every_board_warns_and_builds(self):
        files = list(BOARDS.glob("*.md"))
        self.assertTrue(files)
        for f in files:
            text = f.read_text(encoding="utf-8")
            self.assertIn("--fqbn", text, f.name)
            self.assertIn("back it up", text, f.name)
