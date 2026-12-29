# Spotpear ESP32-C3 1.44"

- Screen: ST7735, 128x128. MOSI 4, SCLK 3, CS 2, DC 0, RST 5. Adafruit library: `INITR_144GREENTAB`.
- Buttons on the silkscreen: IO8 (tested), IO10 (not tested), BOOT (GPIO9), RESET.
- Free holes: IO1, IO6, IO7, IO20, IO21.
- Build: `arduino-cli compile --fqbn esp32:esp32:esp32c3:CDCOnBoot=cdc <sketch> --upload -p <port>`
- Flashing erases the factory program: back it up first.
