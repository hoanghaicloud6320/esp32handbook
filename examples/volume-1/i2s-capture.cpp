#include <Arduino.h>
#include <ESP_I2S.h>
#include "lab_config.h"
#if !defined(LAB_BCLK) || !defined(LAB_WS) || !defined(LAB_I2S_DIN)
#error "Select clock, word select and data input pins for your external standard-I2S source."
#endif
static I2SClass bus;
static bool active;
void setup() {
  Serial.begin(115200);
  bus.setPins(LAB_BCLK, LAB_WS, -1, LAB_I2S_DIN);
  active = bus.begin(I2S_MODE_STD, 16000, I2S_DATA_BIT_WIDTH_16BIT, I2S_SLOT_MODE_STEREO);
  if (!active) Serial.println("I2S init failed");
}
void loop() {
  if (!active) { delay(250); return; }
  static uint32_t lastReport;
  static size_t received;
  char buffer[256];
  size_t count = bus.readBytes(buffer, sizeof buffer);
  received += count;
  if (uint32_t(millis() - lastReport) >= 1000) {
    Serial.printf("I2S bytes in window=%u\n", (unsigned)received);
    lastReport = millis(); received = 0;
  }
  if (!count) delay(10);
}
