#include <Arduino.h>
#include <SPI.h>
#include "lab_config.h"
#if !defined(LAB_SCK) || !defined(LAB_MOSI) || !defined(LAB_MISO) || !defined(LAB_SS)
#error "Select four free verified pins, jumper MOSI to MISO, disconnect other targets."
#endif
static bool active;
void setup() {
  Serial.begin(115200);
  active = SPI.begin(LAB_SCK, LAB_MISO, LAB_MOSI, LAB_SS);
  if (!active) Serial.println("SPI initialization failed");
}
void loop() {
  if (active) {
    SPI.beginTransaction(SPISettings(1000000, MSBFIRST, SPI_MODE0));
    uint8_t reply = SPI.transfer(uint8_t(0xa5));
    SPI.endTransaction();
    Serial.println(reply == 0xa5 ? "loopback OK" : "loopback mismatch");
  }
  delay(1000);
}
