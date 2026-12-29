"""List the partition table of a flash dump: python partitions.py copy.bin"""
import struct, sys

TYPES = {0: "app", 1: "data"}


def parse(dump, offset=0x8000):
    found = []
    for start in range(offset, offset + 0xC00, 32):
        entry = dump[start:start + 32]
        if len(entry) < 32 or entry[:2] != b"\xaa\x50":
            break
        kind, sub, address, size, label = struct.unpack("<BBII16s", entry[2:28])
        found.append({"label": label.split(b"\0")[0].decode("ascii", "replace"),
                      "type": TYPES.get(kind, hex(kind)), "subtype": sub,
                      "offset": address, "size": size})
    return found


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], "rb") as f:
        table = parse(f.read())
    for p in table:
        print(f"{p['label']:16} {p['type']:5} sub={p['subtype']:<3} offset={p['offset']:#08x} size={p['size']:#08x}")
    if not table:
        sys.exit("no partition table at 0x8000 (encrypted flash or another offset)")
