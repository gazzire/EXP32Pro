import pathlib, unittest

AUTO = pathlib.Path(__file__).parents[1] / "skills" / "esp32pro" / "automation"


class AutomationBaseTest(unittest.TestCase):
    def test_certificate_is_checked(self):
        code = (AUTO / "notify.h").read_text(encoding="utf-8")
        self.assertIn("useBuiltinCACertBundle", code)
        self.assertNotIn("setInsecure", code)

    def test_example_secrets_are_empty(self):
        text = (AUTO / "secrets.example.h").read_text(encoding="utf-8")
        for name in ("WIFI_SSID", "WIFI_PASS", "TELEGRAM_TOKEN", "TELEGRAM_CHAT_ID"):
            self.assertIn(f'#define {name} ""', text)

    def test_recipe_copies_match(self):
        for name in ("notify.h", "secrets.example.h"):
            for copy in AUTO.glob(f"*/{name}"):
                self.assertEqual(copy.read_text(encoding="utf-8"), (AUTO / name).read_text(encoding="utf-8"), copy)
