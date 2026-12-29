import pathlib, sys, unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "skills" / "esp32pro" / "scripts"))
import secrets_check


class SecretsTest(unittest.TestCase):
    def test_finds(self):
        code = 'const char *WIFI_PASS = "example-value";\n#define API_TOKEN "abcdef"\n'
        self.assertEqual(secrets_check.scan(code), [(1, "WIFI_PASS"), (2, "API_TOKEN")])

    def test_ignores(self):
        self.assertEqual(secrets_check.scan('const char *WIFI_PASS = SECRET_PASS;\nprint("password");'), [])
