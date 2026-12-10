# B · Chân vật lý và giới hạn sử dụng

Chọn hình theo mẫu PCB. Với hai SuperMini, đặt mặt có vỏ kim loại của USB-C hướng về phía bạn và miệng cổng hướng lên. Ba chân nguồn ở góc trên bên phải là mốc nhận dạng thứ hai. Hình mặt hàn S3 có hướng nhìn riêng. Bốn profile vẫn ở mức PROVISIONAL đối với board thực tế của người đọc.

| Board đích | Bằng chứng vật lý hiện có | Bảng tham chiếu |
|---|---|---|
| A · D0WD-V3 | Chưa có module/revision thực | DevKitC V4 với WROOM-32E |
| B · S3 N16R8 | Cấu hình bộ nhớ có điều kiện theo mã module | DevKitC-1 v1.1, loại trừ chân bộ nhớ Octal |
| C · S3 N4R2 SuperMini | Mẫu Nologo ESP32-S3FH4R2, mỗi cạnh 9 chân | [Mặt USB-C](../assets/s3-supermini.svg) · [20 pad GPIO mặt hàn](../assets/s3-supermini-back.svg) |
| D · C3 SuperMini | Mẫu Nologo ESP32-C3FN4, mỗi cạnh 8 chân | [Mặt USB-C](../assets/c3-supermini.svg) |

## Hướng, pull, PWM, ngắt và wake

GPIO input có thể làm nguồn ngắt; pad output hợp lệ có thể nối LEDC qua matrix nếu channel còn trống. Trên Classic, GPIO34–39 chỉ vào và không có pull nội. GPIO đã có mạch kéo ngoài hoặc tải onboard cần đánh giá ngay cả khi phần mềm chưa cấu hình. Chân nguồn, EN/RST và GND không có khả năng GPIO. EN tích cực cao; kéo thấp reset chip. Các tín hiệu I2C/SPI/UART mặc định được liệt kê trong từng [profile](../../../reports/compatibility-matrix.md); USB D+/D− của PHY tích hợp là cố định.

| Họ | Thường có thể chọn sau khi xác nhận net | Cần thận trọng | Dành cho bộ nhớ / không đưa ra |
|---|---|---|---|
| A | GPIO18,19,21–23,25–27,32,33 khi bus/analog tương ứng chưa dùng | Strap 0,2,5,12,15; UART0 1/3; JTAG 12–15; GPIO34–39 chỉ vào | 6–11 flash; 16/17 tùy module PSRAM; chỉ dùng chân thực xuất hiện trên PCB |
| B/C | 4–7,15–18 nếu net trống | Strap 0,3,45,46; USB D−19/D+20; JTAG 39–42; UART0 43/44; GPIO38 hoặc 48 có thể nối RGB | Giữ 26–32 cho bộ nhớ; tránh thêm 33–37 với Octal; không suy chân header từ tên S3 |
| D | 0,1,3,10 sau khi so PCB | Strap 2,8,9; USB D−18/D+19; JTAG 4–7; UART0 20/21; 11 có vai trò VDD_SPI tùy cấu hình | 12–17 dùng bus flash theo thiết kế; xem module trước khi định dùng |

RTC GPIO trong bảng chỉ ra miền low-power. Wake còn phụ thuộc nguồn wake, mode ngủ và mức kích. Classic dùng tập RTC IO cho EXT0/EXT1; S3 có RTC IO 0–21; C3 dùng GPIO deep-sleep wake được hỗ trợ trên GPIO0–5. Chân đã bị board kéo mức vẫn có thể đánh thức tức thì. Xem [chương 26](../chapters/26.md). Các cột ADC/DAC/touch rỗng (—) nghĩa là không có ánh xạ trong bảng connector đang trích; tra datasheet nếu cần chức năng khác.


## ESP32-S3 SuperMini · Nologo

![Mặt USB-C và hai hàng chân của ESP32-S3 SuperMini](../assets/s3-supermini.svg)

| Hàng tính từ USB-C | Nhãn bên trái | Tín hiệu | Nhãn bên phải | Tín hiệu |
|---|---|---|---|---|
| 1 | TX | GPIO43 · UART0 TX | 5V | 5 V |
| 2 | RX | GPIO44 · UART0 RX | GND | GND |
| 3 | 1 | GPIO1 | 3V3 | 3,3 V |
| 4 | 2 | GPIO2 | 13 | GPIO13 · MISO |
| 5 | 3 | GPIO3 · strap | 12 | GPIO12 · SCK |
| 6 | 4 | GPIO4 | 11 | GPIO11 · MOSI |
| 7 | 5 | GPIO5 | 10 | GPIO10 · SS |
| 8 | 6 | GPIO6 | 9 | GPIO9 · SCL |
| 9 | 7 | GPIO7 | 8 | GPIO8 · SDA |

GPIO48 nối LED theo Nologo. Hình kế tiếp dành cho các pad hàn trực tiếp trên PCB S3FH4R2. Lật board quanh trục dọc, giữ mép USB-C phía trên. GPIO33–37 có ràng buộc bộ nhớ khác trên bản Octal như N16R8.

![Các pad hàn mặt sau S3FH4R2](../assets/s3-supermini-back.svg)

Đối chiếu ngày 2026-12-10. [Trang sản phẩm Nologo](https://www.nologo.tech/en/product/esp32/esp32s3supermini/esp32S3SuperMini.html) · [Hình đối chiếu vị trí chân](https://projedefteri.com/en/blog/esp32-s3-supermini-pinout-guide/).

## ESP32-C3 SuperMini · Nologo

![Mặt USB-C và hai hàng chân của ESP32-C3 SuperMini](../assets/c3-supermini.svg)

| Hàng tính từ USB-C | Nhãn bên trái | Tín hiệu | Nhãn bên phải | Tín hiệu |
|---|---|---|---|---|
| 1 | 5 | GPIO5 · MISO | 5V | 5 V |
| 2 | 6 | GPIO6 · MOSI | G | GND |
| 3 | 7 | GPIO7 · SS | 3.3 | 3,3 V |
| 4 | 8 | GPIO8 · SDA / LED / strap | 4 | GPIO4 · SCK |
| 5 | 9 | GPIO9 · SCL / BOOT | 3 | GPIO3 |
| 6 | 10 | GPIO10 | 2 | GPIO2 · strap |
| 7 | 20 | GPIO20 · UART0 RX | 1 | GPIO1 |
| 8 | 21 | GPIO21 · UART0 TX | 0 | GPIO0 |

LED xanh nối GPIO8 và nút BOOT dùng GPIO9 trên mẫu này. Nếu thấy cụm 5V/GND/3V3 ở bên trái khi mép USB ở trên, hãy kiểm tra xem bạn có đang nhìn mặt hàn hay không.

Đối chiếu ngày 2026-12-10. [Trang sản phẩm Nologo](https://www.nologo.tech/en/product/esp32/esp32c3SuperMini/esp32C3SuperMini.html) · [Hình đối chiếu vị trí chân](https://github.com/sigmdel/supermini_esp32c3_sketches/blob/213f383cbd7939d213e90e85b6332e887be8afba/images/pinout_top_big.png).

## ESP32-DevKitC V4

![Thứ tự chân theo số connector](../assets/esp32.svg)

| Vị trí | Nhãn trên kit | Loại theo hãng | GPIO / chức năng cố định hoặc mặc định |
|---|---|---|---|
| J2.1 | 3V3 | P | — |
| J2.2 | EN | I | — |
| J2.3 | VP | I | GPIO36, ADC1_CH0 |
| J2.4 | VN | I | GPIO39, ADC1_CH3 |
| J2.5 | IO34 | I | GPIO34, ADC1_CH6 |
| J2.6 | IO35 | I | GPIO35, ADC1_CH7 |
| J2.7 | IO32 | I/O | GPIO32, ADC1_CH4 |
| J2.8 | IO33 | I/O | GPIO33, ADC1_CH5 |
| J2.9 | IO25 | I/O | GPIO25, ADC2_CH8, DAC_1 |
| J2.10 | IO26 | I/O | GPIO26, ADC2_CH9, DAC_2 |
| J2.11 | IO27 | I/O | GPIO27, ADC2_CH7 |
| J2.12 | IO14 | I/O | GPIO14, ADC2_CH6, MTMS |
| J2.13 | IO12 | I/O | GPIO12, ADC2_CH5, MTDI |
| J2.14 | GND | G | — |
| J2.15 | IO13 | I/O | GPIO13, ADC2_CH4, MTCK |
| J2.16 | D2 | I/O | GPIO9 |
| J2.17 | D3 | I/O | GPIO10 |
| J2.18 | CMD | I/O | GPIO11 |
| J2.19 | 5V | P | — |
| J3.1 | GND | G | — |
| J3.2 | IO23 | I/O | GPIO23 |
| J3.3 | IO22 | I/O | GPIO22 |
| J3.4 | TX | I/O | GPIO1, U0TXD |
| J3.5 | RX | I/O | GPIO3, U0RXD |
| J3.6 | IO21 | I/O | GPIO21 |
| J3.7 | GND | G | — |
| J3.8 | IO19 | I/O | GPIO19 |
| J3.9 | IO18 | I/O | GPIO18 |
| J3.10 | IO5 | I/O | GPIO5 |
| J3.11 | IO17 | I/O | GPIO17 |
| J3.12 | IO16 | I/O | GPIO16 |
| J3.13 | IO4 | I/O | GPIO4, ADC2_CH0 |
| J3.14 | IO0 | I/O | GPIO0, ADC2_CH1 |
| J3.15 | IO2 | I/O | GPIO2, ADC2_CH2 |
| J3.16 | IO15 | I/O | GPIO15, ADC2_CH3, MTDO |
| J3.17 | D1 | I/O | GPIO8 |
| J3.18 | D0 | I/O | GPIO7 |
| J3.19 | CLK | I/O | GPIO6 |

[Ảnh mặt linh kiện có chú thích của Espressif](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/_images/esp32-devkitc-v4-functional-overview.png)

Nguồn phần cứng theo đúng kit và revision, bảng Header Block. [Hướng dẫn của Espressif](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html)

## ESP32-S3-DevKitC-1 v1.1

![Thứ tự chân theo số connector](../assets/esp32s3.svg)

| Vị trí | Nhãn trên kit | Loại theo hãng | GPIO / chức năng cố định hoặc mặc định |
|---|---|---|---|
| J1.1 | 3V3 | P | — |
| J1.2 | 3V3 | P | — |
| J1.3 | RST | I | — |
| J1.4 | 4 | I/O/T | RTC_GPIO4, GPIO4, TOUCH4, ADC1_CH3 |
| J1.5 | 5 | I/O/T | RTC_GPIO5, GPIO5, TOUCH5, ADC1_CH4 |
| J1.6 | 6 | I/O/T | RTC_GPIO6, GPIO6, TOUCH6, ADC1_CH5 |
| J1.7 | 7 | I/O/T | RTC_GPIO7, GPIO7, TOUCH7, ADC1_CH6 |
| J1.8 | 15 | I/O/T | RTC_GPIO15, GPIO15, ADC2_CH4 |
| J1.9 | 16 | I/O/T | RTC_GPIO16, GPIO16, ADC2_CH5 |
| J1.10 | 17 | I/O/T | RTC_GPIO17, GPIO17, U1TXD, ADC2_CH6 |
| J1.11 | 18 | I/O/T | RTC_GPIO18, GPIO18, U1RXD, ADC2_CH7 |
| J1.12 | 8 | I/O/T | RTC_GPIO8, GPIO8, TOUCH8, ADC1_CH7 |
| J1.13 | 3 | I/O/T | RTC_GPIO3, GPIO3, TOUCH3, ADC1_CH2 |
| J1.14 | 46 | I/O/T | GPIO46 |
| J1.15 | 9 | I/O/T | RTC_GPIO9, GPIO9, TOUCH9, ADC1_CH8 |
| J1.16 | 10 | I/O/T | RTC_GPIO10, GPIO10, TOUCH10, ADC1_CH9 |
| J1.17 | 11 | I/O/T | RTC_GPIO11, GPIO11, TOUCH11, ADC2_CH0 |
| J1.18 | 12 | I/O/T | RTC_GPIO12, GPIO12, TOUCH12, ADC2_CH1 |
| J1.19 | 13 | I/O/T | RTC_GPIO13, GPIO13, TOUCH13, ADC2_CH2 |
| J1.20 | 14 | I/O/T | RTC_GPIO14, GPIO14, TOUCH14, ADC2_CH3 |
| J1.21 | 5V | P | — |
| J1.22 | G | G | — |
| J3.1 | G | G | — |
| J3.2 | TX | I/O/T | U0TXD, GPIO43 |
| J3.3 | RX | I/O/T | U0RXD, GPIO44 |
| J3.4 | 1 | I/O/T | RTC_GPIO1, GPIO1, TOUCH1, ADC1_CH0 |
| J3.5 | 2 | I/O/T | RTC_GPIO2, GPIO2, TOUCH2, ADC1_CH1 |
| J3.6 | 42 | I/O/T | MTMS, GPIO42 |
| J3.7 | 41 | I/O/T | MTDI, GPIO41 |
| J3.8 | 40 | I/O/T | MTDO, GPIO40 |
| J3.9 | 39 | I/O/T | MTCK, GPIO39 |
| J3.10 | 38 | I/O/T | GPIO38 |
| J3.11 | 37 | I/O/T | GPIO37 |
| J3.12 | 36 | I/O/T | GPIO36 |
| J3.13 | 35 | I/O/T | GPIO35 |
| J3.14 | 0 | I/O/T | RTC_GPIO0, GPIO0 |
| J3.15 | 45 | I/O/T | GPIO45 |
| J3.16 | 48 | I/O/T | GPIO48 |
| J3.17 | 47 | I/O/T | GPIO47 |
| J3.18 | 21 | I/O/T | RTC_GPIO21, GPIO21 |
| J3.19 | 20 | I/O/T | RTC_GPIO20, GPIO20, ADC2_CH9, USB_D+ |
| J3.20 | 19 | I/O/T | RTC_GPIO19, GPIO19, ADC2_CH8, USB_D- |
| J3.21 | G | G | — |
| J3.22 | G | G | — |

[Ảnh mặt linh kiện có chú thích của Espressif](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/_images/ESP32-S3-DevKitC-1_v2-annotated-photo.png)

Nguồn phần cứng theo đúng kit và revision, bảng Header Block. [Hướng dẫn của Espressif](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html)

## ESP32-C3-DevKitM-1

![Thứ tự chân theo số connector](../assets/esp32c3.svg)

| Vị trí | Nhãn trên kit | Loại theo hãng | GPIO / chức năng cố định hoặc mặc định |
|---|---|---|---|
| J1.1 | GND | G | — |
| J1.2 | 3V3 | P | — |
| J1.3 | 3V3 | P | — |
| J1.4 | IO2 | I/O/T | GPIO2, ADC1_CH2 |
| J1.5 | IO3 | I/O/T | GPIO3, ADC1_CH3 |
| J1.6 | GND | G | — |
| J1.7 | RST | I | — |
| J1.8 | GND | G | — |
| J1.9 | IO0 | I/O/T | GPIO0, ADC1_CH0 |
| J1.10 | IO1 | I/O/T | GPIO1, ADC1_CH1 |
| J1.11 | IO10 | I/O/T | GPIO10 |
| J1.12 | GND | G | — |
| J1.13 | 5V | P | — |
| J1.14 | 5V | P | — |
| J1.15 | GND | G | — |
| J3.1 | GND | G | — |
| J3.2 | TX | I/O/T | GPIO21, U0TXD |
| J3.3 | RX | I/O/T | GPIO20, U0RXD |
| J3.4 | GND | G | — |
| J3.5 | IO9 | I/O/T | GPIO9 |
| J3.6 | IO8 | I/O/T | GPIO8 |
| J3.7 | GND | G | — |
| J3.8 | IO7 | I/O/T | GPIO7, MTDO |
| J3.9 | IO6 | I/O/T | GPIO6, MTCK |
| J3.10 | IO5 | I/O/T | GPIO5, ADC2_CH0, MTDI |
| J3.11 | IO4 | I/O/T | GPIO4, ADC1_CH4, MTMS |
| J3.12 | GND | G | — |
| J3.13 | IO18 | I/O/T | GPIO18, USB_D- |
| J3.14 | IO19 | I/O/T | GPIO19, USB_D+ |
| J3.15 | GND | G | — |

[Ảnh mặt linh kiện có chú thích của Espressif](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c3/_images/esp32-c3-devkitm-1-v1-annotated-photo.png)

Nguồn phần cứng theo đúng kit và revision, bảng Header Block. [Hướng dẫn của Espressif](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c3/esp32-c3-devkitm-1/user_guide.html)

## ESP32 · Các GPIO trên chip

Các chân số có input/interrupt; GPIO có output có thể dùng PWM nếu còn tài nguyên. Cột pull nói về phần cứng pad; khả năng sử dụng thực tế còn phụ thuộc strap và linh kiện trên PCB. RTC/wake cần kiểm tra mode ở chương 26. Dấu — biểu thị không có mục tương ứng trong nguồn.

| GPIO | Hướng | Pull nội | ADC / DAC | RTC | Alias variant (T = touch) | Ghi chú chip |
|---|---|---|---|---|---|---|
| 0 | I/O | PU/PD | ADC2_CH1 | RTC_GPIO11 | T1 | — |
| 1 | I/O | PU/PD | — | — | TX | TXD |
| 2 | I/O | PU/PD | ADC2_CH2 | RTC_GPIO12 | T2 | — |
| 3 | I/O | PU/PD | — | — | RX | RXD |
| 4 | I/O | PU/PD | ADC2_CH0 | RTC_GPIO10 | T0 | — |
| 5 | I/O | PU/PD | — | — | SS | — |
| 6 | I/O | PU/PD | — | — | — | SPI0/1 |
| 7 | I/O | PU/PD | — | — | — | SPI0/1 |
| 8 | I/O | PU/PD | — | — | — | SPI0/1 |
| 9 | I/O | PU/PD | — | — | — | SPI0/1 |
| 10 | I/O | PU/PD | — | — | — | SPI0/1 |
| 11 | I/O | PU/PD | — | — | — | SPI0/1 |
| 12 | I/O | PU/PD | ADC2_CH5 | RTC_GPIO15 | T5 | JTAG |
| 13 | I/O | PU/PD | ADC2_CH4 | RTC_GPIO14 | T4 | JTAG |
| 14 | I/O | PU/PD | ADC2_CH6 | RTC_GPIO16 | T6 | JTAG |
| 15 | I/O | PU/PD | ADC2_CH3 | RTC_GPIO13 | T3 | JTAG |
| 16 | I/O | PU/PD | — | — | — | SPI0/1 |
| 17 | I/O | PU/PD | — | — | — | SPI0/1 |
| 18 | I/O | PU/PD | — | — | SCK | — |
| 19 | I/O | PU/PD | — | — | MISO | — |
| 21 | I/O | PU/PD | — | — | SDA | — |
| 22 | I/O | PU/PD | — | — | SCL | — |
| 23 | I/O | PU/PD | — | — | MOSI | — |
| 25 | I/O | PU/PD | ADC2_CH8, DAC index 0 | RTC_GPIO6 | DAC1 | — |
| 26 | I/O | PU/PD | ADC2_CH9, DAC index 1 | RTC_GPIO7 | DAC2 | — |
| 27 | I/O | PU/PD | ADC2_CH7 | RTC_GPIO17 | T7 | — |
| 32 | I/O | PU/PD | ADC1_CH4 | RTC_GPIO9 | T9 | — |
| 33 | I/O | PU/PD | ADC1_CH5 | RTC_GPIO8 | T8 | — |
| 34 | I | — | ADC1_CH6 | RTC_GPIO4 | — | GPI |
| 35 | I | — | ADC1_CH7 | RTC_GPIO5 | — | GPI |
| 36 | I | — | ADC1_CH0 | RTC_GPIO0 | — | GPI |
| 37 | I | — | ADC1_CH1 | RTC_GPIO1 | — | GPI |
| 38 | I | — | ADC1_CH2 | RTC_GPIO2 | — | GPI |
| 39 | I | — | ADC1_CH3 | RTC_GPIO3 | — | GPI |

[Bảng GPIO trong IDF v6.1.1](https://github.com/espressif/esp-idf/blob/v6.1.1/docs/en/api-reference/peripherals/gpio/esp32.inc) · [Alias của variant](https://github.com/espressif/arduino-esp32/blob/4.0.0/variants/esp32/pins_arduino.h)

## ESP32S3 · Các GPIO trên chip

Các chân số có input/interrupt; GPIO có output có thể dùng PWM nếu còn tài nguyên. Cột pull nói về phần cứng pad; khả năng sử dụng thực tế còn phụ thuộc strap và linh kiện trên PCB. RTC/wake cần kiểm tra mode ở chương 26. Dấu — biểu thị không có mục tương ứng trong nguồn.

| GPIO | Hướng | Pull nội | ADC / DAC | RTC | Alias variant (T = touch) | Ghi chú chip |
|---|---|---|---|---|---|---|
| 0 | I/O | PU/PD | — | RTC_GPIO0 | — | — |
| 1 | I/O | PU/PD | ADC1_CH0 | RTC_GPIO1 | T1 | — |
| 2 | I/O | PU/PD | ADC1_CH1 | RTC_GPIO2 | T2 | — |
| 3 | I/O | PU/PD | ADC1_CH2 | RTC_GPIO3 | T3 | — |
| 4 | I/O | PU/PD | ADC1_CH3 | RTC_GPIO4 | T4 | — |
| 5 | I/O | PU/PD | ADC1_CH4 | RTC_GPIO5 | T5 | — |
| 6 | I/O | PU/PD | ADC1_CH5 | RTC_GPIO6 | T6 | — |
| 7 | I/O | PU/PD | ADC1_CH6 | RTC_GPIO7 | T7 | — |
| 8 | I/O | PU/PD | ADC1_CH7 | RTC_GPIO8 | SDA, T8 | — |
| 9 | I/O | PU/PD | ADC1_CH8 | RTC_GPIO9 | SCL, T9 | — |
| 10 | I/O | PU/PD | ADC1_CH9 | RTC_GPIO10 | SS, T10 | — |
| 11 | I/O | PU/PD | ADC2_CH0 | RTC_GPIO11 | MOSI, T11 | — |
| 12 | I/O | PU/PD | ADC2_CH1 | RTC_GPIO12 | SCK, T12 | — |
| 13 | I/O | PU/PD | ADC2_CH2 | RTC_GPIO13 | MISO, T13 | — |
| 14 | I/O | PU/PD | ADC2_CH3 | RTC_GPIO14 | T14 | — |
| 15 | I/O | PU/PD | ADC2_CH4 | RTC_GPIO15 | — | — |
| 16 | I/O | PU/PD | ADC2_CH5 | RTC_GPIO16 | — | — |
| 17 | I/O | PU/PD | ADC2_CH6 | RTC_GPIO17 | — | — |
| 18 | I/O | PU/PD | ADC2_CH7 | RTC_GPIO18 | — | — |
| 19 | I/O | PU/PD | ADC2_CH8 | RTC_GPIO19 | — | USB-JTAG |
| 20 | I/O | PU/PD | ADC2_CH9 | RTC_GPIO20 | — | USB-JTAG |
| 21 | I/O | PU/PD | — | RTC_GPIO21 | — | — |
| 26 | I/O | PU/PD | — | — | — | SPI0/1 |
| 27 | I/O | PU/PD | — | — | — | SPI0/1 |
| 28 | I/O | PU/PD | — | — | — | SPI0/1 |
| 29 | I/O | PU/PD | — | — | — | SPI0/1 |
| 30 | I/O | PU/PD | — | — | — | SPI0/1 |
| 31 | I/O | PU/PD | — | — | — | SPI0/1 |
| 32 | I/O | PU/PD | — | — | — | SPI0/1 |
| 33 | I/O | PU/PD | — | — | — | SPI0/1 |
| 34 | I/O | PU/PD | — | — | — | SPI0/1 |
| 35 | I/O | PU/PD | — | — | — | SPI0/1 |
| 36 | I/O | PU/PD | — | — | — | SPI0/1 |
| 37 | I/O | PU/PD | — | — | — | SPI0/1 |
| 38 | I/O | PU/PD | — | — | — | — |
| 39 | I/O | PU/PD | — | — | — | — |
| 40 | I/O | PU/PD | — | — | — | — |
| 41 | I/O | PU/PD | — | — | — | — |
| 42 | I/O | PU/PD | — | — | — | — |
| 43 | I/O | PU/PD | — | — | TX | — |
| 44 | I/O | PU/PD | — | — | RX | — |
| 45 | I/O | PU/PD | — | — | — | — |
| 46 | I/O | PU/PD | — | — | — | — |
| 47 | I/O | PU/PD | — | — | — | — |
| 48 | I/O | PU/PD | — | — | — | — |

[Bảng GPIO trong IDF v6.1.1](https://github.com/espressif/esp-idf/blob/v6.1.1/docs/en/api-reference/peripherals/gpio/esp32s3.inc) · [Alias của variant](https://github.com/espressif/arduino-esp32/blob/4.0.0/variants/esp32s3/pins_arduino.h)

## ESP32C3 · Các GPIO trên chip

Các chân số có input/interrupt; GPIO có output có thể dùng PWM nếu còn tài nguyên. Cột pull nói về phần cứng pad; khả năng sử dụng thực tế còn phụ thuộc strap và linh kiện trên PCB. RTC/wake cần kiểm tra mode ở chương 26. Dấu — biểu thị không có mục tương ứng trong nguồn.

| GPIO | Hướng | Pull nội | ADC / DAC | RTC | Alias variant (T = touch) | Ghi chú chip |
|---|---|---|---|---|---|---|
| 0 | I/O | PU/PD | ADC1_CH0 | LP/RTC | — | RTC |
| 1 | I/O | PU/PD | ADC1_CH1 | LP/RTC | — | RTC |
| 2 | I/O | PU/PD | ADC1_CH2 | LP/RTC | — | RTC |
| 3 | I/O | PU/PD | ADC1_CH3 | LP/RTC | — | RTC |
| 4 | I/O | PU/PD | ADC1_CH4 | LP/RTC | SCK | RTC |
| 5 | I/O | PU/PD | ADC2_CH0 | LP/RTC | MISO | RTC |
| 6 | I/O | PU/PD | — | — | MOSI | — |
| 7 | I/O | PU/PD | — | — | SS | — |
| 8 | I/O | PU/PD | — | — | SDA | — |
| 9 | I/O | PU/PD | — | — | SCL | — |
| 10 | I/O | PU/PD | — | — | — | — |
| 11 | I/O | PU/PD | — | — | — | — |
| 12 | I/O | PU/PD | — | — | — | SPI0/1 |
| 13 | I/O | PU/PD | — | — | — | SPI0/1 |
| 14 | I/O | PU/PD | — | — | — | SPI0/1 |
| 15 | I/O | PU/PD | — | — | — | SPI0/1 |
| 16 | I/O | PU/PD | — | — | — | SPI0/1 |
| 17 | I/O | PU/PD | — | — | — | SPI0/1 |
| 18 | I/O | PU/PD | — | — | — | USB-JTAG |
| 19 | I/O | PU/PD | — | — | — | USB-JTAG |
| 20 | I/O | PU/PD | — | — | RX | — |
| 21 | I/O | PU/PD | — | — | TX | — |

[Bảng GPIO trong IDF v6.1.1](https://github.com/espressif/esp-idf/blob/v6.1.1/docs/en/api-reference/peripherals/gpio/esp32c3.inc) · [Alias của variant](https://github.com/espressif/arduino-esp32/blob/4.0.0/variants/esp32c3/pins_arduino.h)
