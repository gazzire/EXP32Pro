# Fridge door left open

## Parts
- ESP32 board and USB power
- Magnetic reed switch (normally open) and its magnet

## Wiring
- Reed switch between the pin and GND. Magnet on the door, switch on the body, touching when closed.
- Pin: GPIO27 on ESP32, GPIO6 on ESP32-C3. The internal pull-up is used.

## Set up
1. In Telegram, create a bot with @BotFather and send it any message.
2. Get your chat id from `https://api.telegram.org/bot<TOKEN>/getUpdates`. Do not share that link.
3. Copy `secrets.example.h` to `secrets.h` and fill it in.
4. Compile and upload (back up the board first):
```
arduino-cli compile --fqbn esp32:esp32:esp32c3:CDCOnBoot=cdc --upload -p <port> .
```

## Notes
- A broken wire reads as an open door, so it is noticed.
- Keep the board outside the fridge; only the thin wire goes through the seal if needed.
- Compiles for ESP32 and ESP32-C3; not tested with real sensors.
