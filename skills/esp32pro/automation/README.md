# Home automation recipes

Each folder is a ready sketch that sends a Telegram message when something happens.

- `notify.h` handles Wi-Fi, clock and messages. Messages wait in a queue while the network is down, with the time of the event.
- The queue is in memory: a reset or a dead battery loses it.
- Passwords and the bot token go in `secrets.h`, which Git ignores.
- Recipes compile for ESP32 and ESP32-C3. They have not been tested with real sensors.
- ESP32-H2 and ESP32-P4 have no Wi-Fi: these recipes do not run on them.
- Low voltage only. Do not wire anything to mains power; use a ready-made USB charger.

## Making a new recipe
Read the sensor, pass the reading through `Stable` to ignore glitches, call `notify()` on changes, and call `notifyLoop()` on every loop. Check the pins on your board first.
