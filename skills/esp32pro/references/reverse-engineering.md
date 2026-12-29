# Reverse engineering an ESP32 firmware

Only on devices you own or are allowed to study.

1. Copy the flash: `scripts/backup.py`.
2. Partitions: `scripts/partitions.py copy.bin`.
3. Readable text (menus, URLs, commands): search the strings of the dump.
4. NVS partition: saved settings, possibly Wi-Fi passwords.
5. Disassemble the app partition in Ghidra (Xtensa or RISC-V, see `scripts/chip.py`).
6. Watch the serial output while using each button or function.

The original source code cannot be recovered. With flash encryption on, the dump is not useful.
