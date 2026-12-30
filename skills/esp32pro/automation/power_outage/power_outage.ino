// Power outage alert: tells when the mains go away and how long it lasted.
#include "notify.h"

#if CONFIG_IDF_TARGET_ESP32
const int PIN_SENSE = 34;
#else
const int PIN_SENSE = 1;
#endif
const int ON_MILLIVOLTS = 1500;  // about 3000 mV with power, 0 mV without

Stable power = {true, true, 0, 5000};  // ignore blinks shorter than 5 s
unsigned long lostAt = 0;

void setup() {
  Serial.begin(115200);
  notifyBegin();
}

void loop() {
  if (power.changed(analogReadMilliVolts(PIN_SENSE) > ON_MILLIVOLTS)) {
    if (!power.value) {
      lostAt = millis();
      notify("Power is out!");
    } else {
      notify("Power is back after " + String((millis() - lostAt) / 60000) + " min.");
    }
  }
  notifyLoop();
  delay(50);
}
