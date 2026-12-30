// Freezer alarm: warns when it stays too warm. NTC 10k with a 33k resistor.
#include <math.h>
#include "notify.h"

#if CONFIG_IDF_TARGET_ESP32
const int PIN_NTC = 34;
#else
const int PIN_NTC = 1;
#endif
const float SERIES_OHMS = 33000.0;
const float NTC_OHMS = 10000.0;  // at 25 C
const float BETA = 3950.0;
const float SUPPLY_MV = 3300.0;
const float LIMIT_C = -12.0;
const unsigned long HOLD_MS = 30UL * 60000UL;  // ignore door openings and defrost

Stable warm = {false, false, 0, HOLD_MS};
unsigned long readAt = 0;
bool broken = false;

float readCelsius() {
  float mv = 0;
  for (int i = 0; i < 16; i++) mv += analogReadMilliVolts(PIN_NTC);
  mv /= 16;
  if (mv < 50 || mv > SUPPLY_MV - 150) return NAN;  // short or unplugged probe
  float ohms = SERIES_OHMS * mv / (SUPPLY_MV - mv);
  return 1.0 / (1.0 / 298.15 + log(ohms / NTC_OHMS) / BETA) - 273.15;
}

void setup() {
  Serial.begin(115200);
  notifyBegin();
}

void loop() {
  if (millis() - readAt > 2000) {
    readAt = millis();
    float c = readCelsius();
    if (isnan(c)) {
      if (!broken) notify("Freezer probe not reading. Check the wire.");
      broken = true;
    } else {
      broken = false;
      Serial.printf("temperature=%.1f\n", c);
      if (warm.changed(c > LIMIT_C))
        notify(String(warm.value ? "Freezer too warm: " : "Freezer cold again: ") + String(c, 1) + " C");
    }
  }
  notifyLoop();
  delay(20);
}
