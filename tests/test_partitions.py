import pathlib, struct, sys, unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "skills" / "esp32pro" / "scripts"))
import partitions


class PartitionsTest(unittest.TestCase):
    def test_parse(self):
        entry = b"\xaa\x50" + struct.pack("<BBII16sI", 1, 2, 0x9000, 0x6000, b"nvs", 0)
        dump = b"\xff" * 0x8000 + entry + b"\xff" * 32
        self.assertEqual(partitions.parse(dump),
                         [{"label": "nvs", "type": "data", "subtype": 2, "offset": 0x9000, "size": 0x6000}])

    def test_empty(self):
        self.assertEqual(partitions.parse(b"\xff" * 0x9000), [])
