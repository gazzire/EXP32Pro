"""Show the data of one ESP32 chip, or of all of them: python chip.py c3"""
import json, pathlib, sys

CHIPS = json.loads((pathlib.Path(__file__).parents[1] / "data" / "chips.json").read_text(encoding="utf-8"))


def find(query):
    key = query.lower().replace("-", "").replace("esp32", "")
    return [c for c in CHIPS if c["name"].lower().replace("-", "").replace("esp32", "") == key]


if __name__ == "__main__":
    found = find(sys.argv[1]) if len(sys.argv) > 1 else CHIPS
    print(json.dumps(found, indent=2) if found else "unknown chip")
    sys.exit(0 if found else 1)
