# Power outage alert

## Parts
- ESP32 board, 5 V USB charger (the one that "feels" the mains)
- 18650 cell with holder, TP4056 charger module with protection
- MT3608 boost module set to 5.0 V before connecting the board
- Resistors 22 k and 33 k, on/off switch

## Wiring
- Charger 5 V to the TP4056 input; cell on the TP4056 battery pads.
- TP4056 output to the switch, the MT3608, then the board 5V/VIN pin.
- Sense: charger 5 V (before the TP4056) to 22 k to the pin, and 33 k from the pin to GND. All grounds joined.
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
- For the message to leave at once, the router needs its own battery backup. Otherwise it arrives when power and internet return, with the time of the outage.
- Boards started without mains report the outage 5 seconds after boot.
- Replace a swollen or hot cell. Take it out for long storage.
- Compiles for ESP32 and ESP32-C3; not tested with real sensors.
