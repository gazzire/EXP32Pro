![EXP32Pro](capa-exp32pro-animado.gif)

# EXP32Pro

Free ESP32 expert skill for coding agents. All chips, from ESP32 to ESP32-P4.

[Ler em Português](README.pt-BR.md)

## What is inside
- Working rules: back up before flashing, prove before saying it works.
- Data for the nine chips.
- Flash backup, partition table reader and reverse engineering guide.
- Check for passwords written in the code.
- Button finder sketch and board profiles.

## Home automation
Ready sketches that warn you on Telegram: [recipes](skills/esp32pro/automation/README.md).
- [Power outage](skills/esp32pro/automation/power_outage/README.md): when it went out and for how long.
- [Fridge door](skills/esp32pro/automation/fridge_door/README.md): door left open.
- [Freezer temperature](skills/esp32pro/automation/freezer_temperature/README.md): too warm for too long.
- [Water leak](skills/esp32pro/automation/water_leak/README.md): water on the floor.
- [Water tank](skills/esp32pro/automation/water_tank/README.md): almost empty or full.

## Install (Claude Code)
```
git clone https://github.com/gazzire/EXP32Pro
```
Copy `skills/esp32pro` to `~/.claude/skills/`, then type `/esp32pro`.

## Five examples
1. `/esp32pro back up the program on my board`
2. `/esp32pro which chip fits a camera project?`
3. `/esp32pro find the pins of my buttons`
4. `/esp32pro what is inside this firmware dump?`
5. `/esp32pro check my sketch for passwords before I publish it`

## Tests
```
python -m unittest discover -s tests
```
MIT license.
