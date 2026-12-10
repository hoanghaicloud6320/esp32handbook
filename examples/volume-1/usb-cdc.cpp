#include <Arduino.h>
#include <soc/soc_caps.h>
#if !SOC_USB_OTG_SUPPORTED
#error "This device-class example requires ESP32-S3 among the handbook boards."
#elif ARDUINO_USB_MODE || ARDUINO_USB_CDC_ON_BOOT
#error "Select OTG mode 0 and CDC-on-boot 0; the example owns the CDC instance."
#else
#include <USB.h>
#include <USBCDC.h>
USBCDC console;
static bool active;
void setup() { console.begin(); active = USB.begin(); }
void loop() {
  if (active && console) console.println("ESP32-S3 CDC");
  delay(1000);
}
#endif
