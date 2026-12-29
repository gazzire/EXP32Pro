"""Find passwords and keys written in the code: python secrets_check.py <folder>"""
import pathlib, re, sys

PATTERN = re.compile(r'\b(\w*(?:PASS|SENHA|SSID|KEY|CHAVE|TOKEN|SECRET)\w*)\b[^;\n=]*?(?:=|\s)\s*"[^"\n]{4,}"', re.I)
SUFFIXES = {".ino", ".c", ".cpp", ".h", ".hpp", ".py"}


def scan(text):
    return [(n, m.group(1)) for n, line in enumerate(text.splitlines(), 1) for m in [PATTERN.search(line)] if m]


def main(folder):
    hits = 0
    for path in sorted(pathlib.Path(folder).rglob("*")):
        if path.suffix.lower() in SUFFIXES and path.name != "secrets.h":
            for line, name in scan(path.read_text(encoding="utf-8", errors="replace")):
                print(f"{path}:{line}: {name} has a value in the code")
                hits += 1
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
