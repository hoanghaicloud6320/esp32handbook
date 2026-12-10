#include <Arduino.h>
#include <esp32-hal-rmt.h>
#include "lab_config.h"
#ifndef LAB_OUTPUT_PIN
#error "Choose a verified free output in lab_config.h"
#endif
static rmt_data_t symbols[1];
static bool active;
void setup() {
  Serial.begin(115200);
  symbols[0].level0 = 1; symbols[0].duration0 = 12;
  symbols[0].level1 = 0; symbols[0].duration1 = 32;
  active = rmtInit(LAB_OUTPUT_PIN, RMT_TX_MODE, RMT_MEM_NUM_BLOCKS_1, 1000000);
  if (!active) Serial.println("RMT setup failed");
}
void loop() {
  if (active && rmtTransmitCompleted(LAB_OUTPUT_PIN)) {
    if (!rmtWrite(LAB_OUTPUT_PIN, symbols, 1, 20)) Serial.println("RMT pending/error");
  }
  delay(100);
}
