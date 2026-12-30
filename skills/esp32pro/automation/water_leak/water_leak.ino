// Water leak alert. The probe is powered only while reading, to slow corrosion.
#include "notify.h"

#if CONFIG_IDF_TARGET_ESP32
const int PIN_DRIVE = 27;
const int PIN_SENSE = 26;
#else
const int PIN_DRIVE = 7;
const int PIN_SENSE = 6;
#endif

Stable wet = {false, false, 0, 3000};
unsigned long readAt = 0;

bool readWet() {
  digitalWrite(PIN_DRIVE, HIGH);
  delay(10);
  bool result = digitalRead(PIN_SENSE) == LOW;  // water pulls the sense pin down
  digitalWrite(PIN_DRIVE, LOW);
  return result;
}

void setup() {
  Serial.begin(115200);
  pinMode(PIN_DRIVE, OUTPUT);
  pinMode(PIN_SENSE, INPUT);
  notifyBegin();
}

void loop() {
  if (millis() - readAt > 500) {
    readAt = millis();
    if (wet.changed(readWet())) notify(wet.value ? "Water on the floor!" : "Leak sensor is dry again.");
  }
  notifyLoop();
  delay(20);
}
