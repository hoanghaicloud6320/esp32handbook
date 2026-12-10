#include <Arduino.h>
#include <freertos/FreeRTOS.h>
#include <freertos/task.h>
#include "lab_config.h"
#ifndef LAB_INPUT_PIN
#error "Choose a verified free input; use external pull-up to 3V3"
#endif
static void ARDUINO_ISR_ATTR edge(void *owner) {
  BaseType_t wake = pdFALSE;
  vTaskNotifyGiveFromISR(static_cast<TaskHandle_t>(owner), &wake);
  if (wake) portYIELD_FROM_ISR();
}
void setup() {
  Serial.begin(115200);
  pinMode(LAB_INPUT_PIN, INPUT);
  attachInterruptArg(LAB_INPUT_PIN, edge, xTaskGetCurrentTaskHandle(), FALLING);
}
void loop() {
  uint32_t n = ulTaskNotifyTake(pdTRUE, pdMS_TO_TICKS(250));
  if (n) Serial.printf("raw falling edges: %lu\n", (unsigned long)n);
}
