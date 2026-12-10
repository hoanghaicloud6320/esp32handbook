#include <Arduino.h>
#include "lab_config.h"
#ifndef LAB_ADC_PIN
#error "Set LAB_ADC_PIN to a verified, free ADC1 input."
#endif
void setup() {
  Serial.begin(115200);
  analogReadResolution(12);
}
void loop() {
  uint16_t raw = analogRead(LAB_ADC_PIN);
  int32_t mv = analogReadMilliVolts(LAB_ADC_PIN);
  Serial.printf("raw=%u calibrated_mV=%ld (two successive samples)\n", raw, (long)mv);
  delay(500);
}
