#include <Arduino.h>
#include <esp_sleep.h>
void setup() {
  Serial.begin(115200);
  delay(1500);
  Serial.printf("wake cause=%d\n", (int)esp_sleep_get_wakeup_cause());
}
void loop() {
  delay(2000);
  if (esp_sleep_enable_timer_wakeup(10000000ULL) == ESP_OK) {
    Serial.println("sleeping 10 s");
    Serial.flush();
    esp_deep_sleep_start();
  }
  Serial.println("timer wake rejected");
}
