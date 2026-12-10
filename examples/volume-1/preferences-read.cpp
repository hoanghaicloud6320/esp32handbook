#include <Arduino.h>
#include <Preferences.h>
void setup() { Serial.begin(115200); }
void loop() {
  Preferences p;
  if (p.begin("meter", true)) {
    bool present = p.isKey("period_ms");
    Serial.printf("present=%d period_ms=%lu\n", present, (unsigned long)p.getUInt("period_ms", 1000));
    p.end();
  } else Serial.println("namespace unavailable (read only)");
  delay(3000);
}
