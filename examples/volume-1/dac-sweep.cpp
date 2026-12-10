#include <Arduino.h>
#include <soc/soc_caps.h>
#if !CONFIG_IDF_TARGET_ESP32 || !SOC_DAC_SUPPORTED
#error "This example requires classic ESP32 with its internal DAC."
#endif

// GPIO25 -> GPIO32 and 10 kOhm -> GPIO33 -> diode anode; cathode -> GND.
void setup() {
  Serial.begin(115200);
  delay(1500);
  analogReadResolution(12);
  analogSetPinAttenuation(32, ADC_11db);
  analogSetPinAttenuation(33, ADC_11db);
  Serial.println("code,source_mV,diode_mV,current_uA");
  for (unsigned code = 0; code < 256; ++code) {
    if (!dacWrite(25, static_cast<uint8_t>(code))) {
      Serial.println("DAC write failed");
      break;
    }
    delay(20);
    int32_t src = analogReadMilliVolts(32);
    int32_t diode = analogReadMilliVolts(33);
    Serial.printf("%u,%ld,%ld,%.1f\n", code, (long)src, (long)diode,
                  (src - diode) / 10.0);
  }
  dacWrite(25, 0);
  dacDisable(25);
}
void loop() { delay(1000); }
