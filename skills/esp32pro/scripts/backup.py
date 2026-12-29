"""Copy the whole flash to a file before flashing: python backup.py COM6 copy.bin"""
import pathlib, shutil, subprocess, sys


def command(port, output, esptool=None):
    exe = esptool or shutil.which("esptool")
    base = [exe] if exe else [sys.executable, "-m", "esptool"]
    return base + ["--port", port, "read-flash", "0", "ALL", str(output)]


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    if pathlib.Path(argv[1]).exists():
        print("file already exists, choose another name:", argv[1])
        return 1
    return subprocess.call(command(*argv))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
