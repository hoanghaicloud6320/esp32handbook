# C · Ma trận theo SoC

| Khả năng | A · ESP32 | B/C · ESP32-S3 | D · ESP32-C3 |
|---|---|---|---|
| CPU trong profile | 2 × Xtensa LX6 | 2 × Xtensa LX7 | 1 × RISC-V |
| Wi-Fi 2,4 GHz / BLE | Có / Có | Có / Có | Có / Có |
| Classic Bluetooth | Có, tùy stack/profile | UNSUPPORTED | UNSUPPORTED |
| UART / I2C controller | 3 / 2 | 3 / 2 | 2 / 1 |
| SPI ngoại vi / ADC / LEDC | Có | Có | Có |
| True DAC | 2 kênh 8 bit | UNSUPPORTED | UNSUPPORTED |
| Touch / PCNT / MCPWM | Có / Có / Có | Có / Có / Có | UNSUPPORTED cho cả ba |
| RMT / I2S / TWAI | Có / Có / Có | Có / Có / Có | Có / Có / Có |
| USB OTG / Serial-JTAG | Không / Không | Có / Có; internal PHY dùng chung | Không / Có |
| SD qua SPI / native SDMMC host | Có / Có | Có / Có | Có / UNSUPPORTED |
| PSRAM của board | UNVERIFIED | 8 hoặc 2 MiB, PROVISIONAL | Không giả định |
| Flash của profile | 4 MiB, PROVISIONAL | B 16 / C 4 MiB, PROVISIONAL | 4 MiB, PROVISIONAL |

Ma trận mô tả silicon. Muốn dùng peripheral còn cần pin được đưa ra, bus rảnh, driver tích hợp và nguồn/mạch thích hợp. `SOC_LEDC_CHANNEL_NUM` là số channel trong nhóm tùy phần cứng; Classic còn có phân nhóm high/low speed. Không ngoại suy số channel đơn giản từ một macro sang mọi board.

[ESP32 soc_caps.h](https://github.com/espressif/esp-idf/blob/v6.1.1/components/soc/esp32/include/soc/soc_caps.h) · [ESP32-S3 soc_caps.h](https://github.com/espressif/esp-idf/blob/v6.1.1/components/soc/esp32s3/include/soc/soc_caps.h) · [ESP32-C3 soc_caps.h](https://github.com/espressif/esp-idf/blob/v6.1.1/components/soc/esp32c3/include/soc/soc_caps.h)
