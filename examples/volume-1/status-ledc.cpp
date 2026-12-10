#include <Arduino.h>
#include "lab_config.h"
#ifndef LAB_OUTPUT_PIN
#error "Choose a verified free output and attach a scope or current-limited LED."
#endif
static bool active;
void setup() {
  Serial.begin(115200);
  active = ledcAttach(LAB_OUTPUT_PIN, 5000, 8);
  if (!active) Serial.println("LEDC attach failed");
}
void loop() {
  static bool high = false;
  if (active) {
    high = !high;
    if (!ledcWrite(LAB_OUTPUT_PIN, high ? 192 : 64)) {
      Serial.println("LEDC write failed");
      ledcDetach(LAB_OUTPUT_PIN); active = false;
    }
  }
  delay(1000);
}
