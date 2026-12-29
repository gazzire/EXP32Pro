import pathlib, unittest

SKILL = pathlib.Path(__file__).parents[1] / "skills" / "esp32pro" / "SKILL.md"


class SkillTest(unittest.TestCase):
    def test_frontmatter(self):
        text = SKILL.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\nname: esp32pro\n"))
        self.assertIn("\ndescription: ", text)
