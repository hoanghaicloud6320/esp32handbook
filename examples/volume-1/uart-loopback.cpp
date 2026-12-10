#include <Arduino.h>
#include "lab_config.h"
#if !defined(LAB_RX) || !defined(LAB_TX)
#error "Set LAB_RX and LAB_TX to separate free pins, then jumper them together."
#endif
void setup() {
  Serial.begin(115200);
  Serial1.begin(19200, SERIAL_8N1, LAB_RX, LAB_TX);
  Serial1.setTimeout(100);
}
void loop() {
  const uint8_t token = 0x5a;
  uint8_t result = 0;
  if (Serial1.write(token) == 1 && Serial1.readBytes(&result, 1) == 1 && result == token)
    Serial.println("UART loopback OK");
  else
    Serial.println("UART missing/mismatched byte");
  delay(1000);
}
