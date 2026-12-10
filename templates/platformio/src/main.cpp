#include <Arduino.h>
#include <esp_system.h>
#include <esp_arduino_version.h>
#include <soc/soc_caps.h>

void setup() {
  Serial.begin(115200);
}

void loop() {
  Serial.printf("profile=%s chip=%s rev=%u cores=%u cpu=%u MHz\n",
                PIOENV_NAME, ESP.getChipModel(), ESP.getChipRevision(),
                ESP.getChipCores(), ESP.getCpuFreqMHz());
#if defined(__riscv)
  Serial.println("arch=RISC-V");
#else
  Serial.println("arch=Xtensa");
#endif
  Serial.printf("flash_id_bytes=%lu profile_flash_MiB=%u psram_total=%lu psram_free=%lu\n",
                (unsigned long)ESP.getFlashChipSize(), HANDBOOK_FLASH_MIB,
                (unsigned long)ESP.getPsramSize(), (unsigned long)ESP.getFreePsram());
  Serial.printf("internal_heap=%lu free=%lu largest=%lu reset=%d\n",
                (unsigned long)ESP.getHeapSize(), (unsigned long)ESP.getFreeHeap(),
                (unsigned long)ESP.getMaxAllocHeap(), (int)esp_reset_reason());
  Serial.printf("arduino=%s idf=%s GCC=%s C++=%ld UARTs=%u\n",
                ESP_ARDUINO_VERSION_STR, ESP.getSdkVersion(), __VERSION__,
                (long)__cplusplus, (unsigned)SOC_UART_NUM);
#if SOC_USB_OTG_SUPPORTED
  Serial.println("SoC: USB OTG");
#endif
#if SOC_USB_SERIAL_JTAG_SUPPORTED
  Serial.println("SoC: USB Serial/JTAG");
#endif
  delay(3000);
}
