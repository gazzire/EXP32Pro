// Press each button and read the serial monitor at 115200.
// Disconnect external modules first: the sketch turns on pull-ups on many pins.
#if defined(CONFIG_IDF_TARGET_ESP32)
const int PINS[] = {0, 2, 4, 5, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 25, 26, 27, 32, 33};
#elif defined(CONFIG_IDF_TARGET_ESP32S2)
const int PINS[] = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 21, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42};
#elif defined(CONFIG_IDF_TARGET_ESP32S3)
const int PINS[] = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 21, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48};
#elif defined(CONFIG_IDF_TARGET_ESP32C2)
const int PINS[] = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 18};
#elif defined(CONFIG_IDF_TARGET_ESP32C3)
const int PINS[] = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 21};
#elif defined(CONFIG_IDF_TARGET_ESP32C5)
const int PINS[] = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 23, 24, 25, 26, 27, 28};
#elif defined(CONFIG_IDF_TARGET_ESP32C6)
const int PINS[] = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 15, 18, 19, 20, 21, 22, 23};
#elif defined(CONFIG_IDF_TARGET_ESP32H2)
const int PINS[] = {0, 1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 13, 14, 22};
#elif defined(CONFIG_IDF_TARGET_ESP32P4)
const int PINS[] = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 26, 27, 32, 33, 34, 35, 36};
#else
#error "chip not listed"
#endif
const int N = sizeof(PINS) / sizeof(PINS[0]);
int last[N];

void setup() {
  Serial.begin(115200);
  delay(1000);
  for (int i = 0; i < N; i++) {
    pinMode(PINS[i], INPUT_PULLUP);
    delay(2);
    last[i] = digitalRead(PINS[i]);
  }
  Serial.println("Press a button");
}

void loop() {
  for (int i = 0; i < N; i++) {
    int now = digitalRead(PINS[i]);
    if (now != last[i]) {
      Serial.printf("GPIO%d %s\n", PINS[i], now == LOW ? "pressed" : "released");
      last[i] = now;
    }
  }
  delay(30);
}
