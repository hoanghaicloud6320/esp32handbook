# Nguồn kỹ thuật · đối chiếu ngày 2026-12-09

| Dùng để trả lời | Nguồn chính | Phạm vi bằng chứng |
|---|---|---|
| Platform chọn gói nào cho MCU? | [platform.json](https://github.com/platformio/platform-espressif32/blob/v9.0.0/platform.json), [platform.py](https://github.com/platformio/platform-espressif32/blob/v9.0.0/platform.py), [builder](https://github.com/platformio/platform-espressif32/blob/v9.0.0/builder/main.py) | Tag 9.0.0; builder đọc memory_type, CSV và board config |
| API nào có thực? | [Chỉ mục khai báo kèm số dòng](api/declarations.md) | Arduino 4.0.0, IDF 6.1.1, esp-lwIP theo gitlink |
| Tại sao API có hành vi này? | Liên kết cuối từng [chương](../docs/volume-1/README.md), gồm mã .cpp/.c khi liên quan | Theo implementation tại tag; đọc thêm compile guard khi đổi target |
| Pin nào tồn tại trên chip? | [Classic](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf), [S3](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf), [C3](https://www.espressif.com/sites/default/files/documentation/esp32-c3_datasheet_en.pdf) | Pin Definition, strapping, Electrical Characteristics; chưa suy layout PCB |
| Mã N16R8 của WROOM-1 là loại bộ nhớ nào? | [S3-WROOM-1/1U datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) | Bảng ordering information. Áp dụng sau khi xác nhận đúng mã module |
| Header nằm ở đâu? | [Bảng connector và sơ đồ tự dựng](../docs/volume-1/appendices/B.md) | Tên kit/revision và Header Block của Espressif. Cache theo hash vì URL tài liệu kit có thể cập nhật |
| Khác biệt của IDF FreeRTOS? | [IDF FreeRTOS](https://github.com/espressif/esp-idf/blob/v6.1.1/docs/en/api-reference/system/freertos_idf.rst) | Stack theo byte, scheduler và affinity |
| ESP32 hỗ trợ những socket calls nào? | [IDF lwIP](https://github.com/espressif/esp-idf/blob/v6.1.1/docs/en/api-guides/lwip.rst), [lwIP sockets](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h) | VFS, select/poll, socket options, concurrency |
| HTTP và TLS | [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112), [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446) | Wire protocol; triển khai xác thực và handshake phải tùy SDK |

[source-evidence.json](source-evidence.json) lưu URL và SHA-256 của nội dung đã truy xuất. Chạy `python scripts/fetch-sources.py` trên Windows để khôi phục cache cần cho các script tĩnh. Các nguồn registry/PyPI và trang web của hãng là snapshot theo ngày; metadata có thể thay đổi. Bản chỉ mục đã phát hành vẫn đọc được trong VS Code khi offline.

## Sơ đồ SuperMini

Hai mẫu tham chiếu được chọn từ dòng Nologo. GPIO và kiến trúc chip theo datasheet Espressif; trang hướng dẫn S3 của Nologo có đoạn mô tả nhầm kiến trúc CPU. Các hình SVG vẽ lại vị trí chân. [Nologo S3](https://www.nologo.tech/en/product/esp32/esp32s3supermini/esp32S3SuperMini.html) · [Nologo C3](https://www.nologo.tech/en/product/esp32/esp32c3SuperMini/esp32C3SuperMini.html) · [Bảng, hướng nhìn và ảnh đối chiếu](../docs/volume-1/appendices/B.md).
