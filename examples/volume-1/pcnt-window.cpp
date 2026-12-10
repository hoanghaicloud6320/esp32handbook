#include <Arduino.h>
#include <soc/soc_caps.h>
#include "lab_config.h"
#if !SOC_PCNT_SUPPORTED
#error "PCNT is unavailable on this SoC."
#elif !defined(LAB_INPUT_PIN)
#error "Set LAB_INPUT_PIN to a verified free counter input."
#else
#include <driver/pulse_cnt.h>
static pcnt_unit_handle_t unit;
static pcnt_channel_handle_t channel;
static bool enabled, started;

// Retain the handles for the lifetime of the counter. Roll back partial initialization.
static esp_err_t configureCounter() {
  pcnt_unit_config_t counts{};
  counts.low_limit = -30000;
  counts.high_limit = 30000;
  pcnt_chan_config_t input{};
  input.edge_gpio_num = LAB_INPUT_PIN;
  input.level_gpio_num = -1;
  esp_err_t result = pcnt_new_unit(&counts, &unit);
  if (result == ESP_OK) result = pcnt_new_channel(unit, &input, &channel);
  if (result == ESP_OK) result = pcnt_channel_set_edge_action(
      channel, PCNT_CHANNEL_EDGE_ACTION_INCREASE, PCNT_CHANNEL_EDGE_ACTION_HOLD);
  if (result == ESP_OK) result = pcnt_unit_enable(unit);
  if (result == ESP_OK) {
    enabled = true;
    result = pcnt_unit_clear_count(unit);
  }
  if (result == ESP_OK) result = pcnt_unit_start(unit);
  if (result == ESP_OK) started = true;
  else {
    if (enabled) pcnt_unit_disable(unit);
    if (channel) pcnt_del_channel(channel);
    if (unit) pcnt_del_unit(unit);
  }
  return result;
}
void setup() {
  Serial.begin(115200);
  esp_err_t result = configureCounter();
  if (result != ESP_OK) Serial.printf("PCNT error %d\n", (int)result);
}
void loop() {
  if (started) {
    int count = 0;
    if (pcnt_unit_get_count(unit, &count) == ESP_OK) Serial.printf("edges=%d\n", count);
    else Serial.println("counter read failed");
  }
  delay(500);
}
#endif
