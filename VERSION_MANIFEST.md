# Baseline của Volume I · 2026-12-09

| Thành phần | Phiên bản khóa / căn cứ |
|---|---|
| PlatformIO Core | 6.2.0, metadata PyPI |
| Development platform | platformio/espressif32@9.0.0 |
| Framework | platformio/framework-arduinoespressif32@4.40000.0 tương ứng Arduino-ESP32 4.0.0 |
| SDK nhị phân theo MCU | platformio/framework-arduinoespressif32-{esp32,esp32s3,esp32c3}-libs@4.0.0 |
| ESP-IDF | v6.1.1 tích hợp trong Arduino |
| Xtensa / RISC-V | toolchain-xtensa-esp-elf / toolchain-riscv32-esp, GCC 15.2.0+20251204 theo platform.json |
| FreeRTOS | cây FreeRTOS-Kernel của IDF v6.1.1, tree a7f74bb0207cada0f3d819825698658d9664cbba |
| lwIP | espressif/esp-lwip, commit c6f2f878e7b0f86033214b85547d579be43351e3 |
| Môi trường rà soát | Windows, PowerShell, Python 3.14.6. Không cài PlatformIO. |

SOURCE VERIFIED cho lựa chọn qua metadata. Không có manifest cài đặt thực tế, lệnh compiler hoặc log link trên máy này. Cờ chuẩn ngôn ngữ do builder và tệp flags của gói SDK quyết định. Khi build riêng, lưu `pio run -v`, `pio pkg list -e <env>`, kết quả `__VERSION__`, `__cplusplus` (diagnostics), và `__STDC_VERSION__` từ translation unit C. Không suy từ IntelliSense. Mức khóa áp dụng cho platform, framework, SDK và compiler theo manifest; các công cụ phụ thuộc gián tiếp theo dải của nhà phát hành chưa có snapshot cài đặt.

[Platform manifest](https://github.com/platformio/platform-espressif32/blob/v9.0.0/platform.json) · [Arduino release](https://github.com/espressif/arduino-esp32/releases/tag/4.0.0) · [PyPI Core](https://pypi.org/project/platformio/6.2.0/) · [Danh mục nguồn và SHA-256](references/source-evidence.json)

## Định danh chính xác

| Source tag | Commit truy xuất từ GitHub |
|---|---|
| PlatformIO Core v6.2.0 | 9999a438566310060f78b4ee483e9b06182a208d |
| platform-espressif32 v9.0.0 | cf8990ac3fe923a5b3676e3f80784be4639027a5 |
| Arduino-ESP32 4.0.0 | bc8ab15634eb0402d39e1e259a5a4a29be3e6e1c |
| ESP-IDF v6.1.1 | 051e4c4eb20346e043cdd47bc388fde75ff8af63 |

Header task.h của FreeRTOS-Kernel trong IDF ghi V10.5.1. Header init.h ở gitlink esp-lwIP ghi major/minor/revision 2.2.0 cùng cờ development. Commit xác định đúng nhánh Espressif dùng ở đây.

| Gói được công bố | Phiên bản | SHA-256 của archive theo registry |
|---|---|---|
| espressif32 | 9.0.0 | 056320e671bb6865c610fe91862831b630f47ec45f0eaacdb2ce19f92731442d |
| framework-arduinoespressif32 | 4.40000.0 | 57d395638cb72a72f762ba7c1ab0770a7277f410dee0a61368953cd11efd8787 |
| framework-arduinoespressif32-esp32-libs | 4.0.0 | b1b835996db829ec82fbacaaf7c6cb20b4a5b13d88f238ce9d32190f4edffb16 |
| framework-arduinoespressif32-esp32s3-libs | 4.0.0 | 012d14d357144f070587cb2d28599b91bbb361da09c9ede1615dca018e7c2b3d |
| framework-arduinoespressif32-esp32c3-libs | 4.0.0 | ccc50e99a45de878b44b1297369423e388db70c62649fecd8a94ad5aaa375843 |

Đây là checksum do registry công bố. Tệp nhị phân của toolchain và framework chưa được tải để kiểm tra trong đợt biên soạn.
