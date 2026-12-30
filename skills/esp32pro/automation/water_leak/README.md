# Water leak sensor

## Parts
- ESP32 board and USB power
- Resistor 470 k
- Two bare stainless wires or a small probe board, a few millimetres apart on the floor

## Wiring
- 470 k between the drive pin and the sense pin.
- Probe 1 to the sense pin, probe 2 to GND.
- Drive pin: GPIO27 on ESP32, GPIO7 on ESP32-C3. Sense pin: GPIO26 on ESP32, GPIO6 on ESP32-C3.

## Set up
1. In Telegram, create a bot with @BotFather and send it any message.
2. Get your chat id from `https://api.telegram.org/bot<TOKEN>/getUpdates`. Do not share that link.
3. Copy `secrets.example.h` to `secrets.h` and fill it in.
4. Compile and upload (back up the board first):
```
arduino-cli compile --fqbn esp32:esp32:esp32c3:CDCOnBoot=cdc --upload -p <port> .
```

## Notes
- Test with a few drops of tap water. Very pure water may not be detected.
- Keep the board well above the floor.
- Compiles for ESP32 and ESP32-C3; not tested with real sensors.
