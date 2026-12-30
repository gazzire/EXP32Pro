# Freezer temperature alarm

## Parts
- ESP32 board and USB power
- Waterproof NTC 10 k probe (B 3950)
- Resistor 33 k (1 % is better)

## Wiring
- 33 k from 3V3 to the pin; NTC from the pin to GND.
- Pin: GPIO34 on ESP32, GPIO1 on ESP32-C3.

## Set up
1. In Telegram, create a bot with @BotFather and send it any message.
2. Get your chat id from `https://api.telegram.org/bot<TOKEN>/getUpdates`. Do not share that link.
3. Copy `secrets.example.h` to `secrets.h` and fill it in.
4. Compile and upload (back up the board first):
```
arduino-cli compile --fqbn esp32:esp32:esp32c3:CDCOnBoot=cdc --upload -p <port> .
```

## Notes
- Compare with a thermometer and adjust `LIMIT_C`; the ESP32 reading can be off by a few degrees.
- The limit must hold for 30 minutes before the alarm, so a power cut is reported late. Use the power outage recipe for that.
- Compiles for ESP32 and ESP32-C3; not tested with real sensors.
