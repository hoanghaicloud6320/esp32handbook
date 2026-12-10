#include <Arduino.h>
#include <Wire.h>
#include "lab_config.h"
#if !defined(LAB_SDA) || !defined(LAB_SCL) || !defined(LAB_I2C_ADDRESS) || !defined(LAB_I2C_REG)
#error "Set verified SDA, SCL, 7-bit address and a readable 8-bit register."
#endif
static_assert(LAB_I2C_ADDRESS >= 0x08 && LAB_I2C_ADDRESS <= 0x77, "Use a normal 7-bit target address");
static bool active;
void setup() {
  Serial.begin(115200);
  active = Wire.begin(LAB_SDA, LAB_SCL, 100000);
  if (active) Wire.setTimeOut(50);
  else Serial.println("I2C initialization failed");
}
void loop() {
  if (active) {
    Wire.beginTransmission(uint8_t(LAB_I2C_ADDRESS));
    bool ready = Wire.write(uint8_t(LAB_I2C_REG)) == 1;
    uint8_t status = Wire.endTransmission(!ready);
    if (ready && status == 0 && Wire.requestFrom(uint8_t(LAB_I2C_ADDRESS), size_t(1), true) == 1) {
      int value = Wire.read();
      if (value >= 0) Serial.printf("register=0x%02x\n", value);
    } else Serial.printf("incomplete read (TX status=%u)\n", status);
  }
  delay(500);
}
