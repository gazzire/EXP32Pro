import pathlib, unittest

ROOT = pathlib.Path(__file__).parents[1]


class ReadmeTest(unittest.TestCase):
    def test_both_languages_link_each_other(self):
        self.assertIn("(README.pt-BR.md)", (ROOT / "README.md").read_text(encoding="utf-8"))
        self.assertIn("(README.md)", (ROOT / "README.pt-BR.md").read_text(encoding="utf-8"))
