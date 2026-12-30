# Water tank level

## Parts
- ESP32 board and USB power
- Two float switches (low voltage contact type)

## Wiring
- Mount one float near the bottom and one near the top, so each contact closes when water lifts it.
- Each float between its pin and GND.
- Low float: GPIO27 on ESP32, GPIO6 on ESP32-C3. High float: GPIO26 on ESP32, GPIO7 on ESP32-C3.

## Set up
1. In Telegram, create a bot with @BotFather and send it any message.
2. Get your chat id from `https://api.telegram.org/bot<TOKEN>/getUpdates`. Do not share that link.
3. Copy `secrets.example.h` to `secrets.h` and fill it in.
4. Compile and upload (back up the board first):
```
arduino-cli compile --fqbn esp32:esp32:esp32c3:CDCOnBoot=cdc --upload -p <port> .
```

## Notes
- This recipe only warns; it does not switch a pump. Keep an overflow drain.
- A broken low float wire reads as empty, so it is noticed.
- Keep the wires away from mains cables.
- Compiles for ESP32 and ESP32-C3; not tested with real sensors.
