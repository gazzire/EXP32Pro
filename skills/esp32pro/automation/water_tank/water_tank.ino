// Water tank alert: warns when almost empty and when full.
#include "notify.h"

#if CONFIG_IDF_TARGET_ESP32
const int PIN_LOW = 27;
const int PIN_HIGH = 26;
#else
const int PIN_LOW = 6;
const int PIN_HIGH = 7;
#endif

// 20 s: waves do not count
Stable lowWet = {true, true, 0, 20000};
Stable highWet = {false, false, 0, 20000};

void setup() {
  Serial.begin(115200);
  pinMode(PIN_LOW, INPUT_PULLUP);
  pinMode(PIN_HIGH, INPUT_PULLUP);
  notifyBegin();
}

void loop() {
  if (lowWet.changed(digitalRead(PIN_LOW) == LOW))
    notify(lowWet.value ? "Tank is filling again." : "Tank almost empty!");
  if (highWet.changed(digitalRead(PIN_HIGH) == LOW) && highWet.value)
    notify("Tank is full.");
  notifyLoop();
  delay(50);
}
