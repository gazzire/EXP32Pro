// Fridge door alert: warns when the door stays open.
#include "notify.h"

#if CONFIG_IDF_TARGET_ESP32
const int PIN_DOOR = 27;
#else
const int PIN_DOOR = 6;
#endif
const unsigned long LIMIT_MS = 60000;   // open this long: warn
const unsigned long REPEAT_MS = 300000;  // then every 5 min

Stable open_ = {false, false, 0, 200};
unsigned long openedAt = 0, warnedAt = 0;
bool warned = false;

void setup() {
  Serial.begin(115200);
  pinMode(PIN_DOOR, INPUT_PULLUP);
  notifyBegin();
}

void loop() {
  if (open_.changed(digitalRead(PIN_DOOR) == HIGH)) {  // magnet away = HIGH
    if (open_.value) openedAt = millis();
    else if (warned) notify("Fridge door closed.");
    warned = false;
  }
  if (open_.value && millis() - openedAt > LIMIT_MS && (!warned || millis() - warnedAt > REPEAT_MS)) {
    warned = true;
    warnedAt = millis();
    notify("Fridge door open for " + String((millis() - openedAt) / 60000) + " min!");
  }
  notifyLoop();
  delay(20);
}
