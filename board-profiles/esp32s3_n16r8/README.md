# ESP32-S3 N16R8

**PROVISIONAL · PCB thực tế chưa định danh.** Mẫu dùng board ID `esp32-s3-devkitc-1`. Giả định module WROOM-1-N16R8, flash Quad 16 MiB, PSRAM Octal 8 MiB. Giữ GPIO26–37 cho bộ nhớ. Đối chiếu mã module và đường USB trước khi dùng.

| Mặc định phần mềm | GPIO theo thứ tự |
|---|---|
| UART TX/RX | 43/44 |
| I2C SDA/SCL | 8/9 |
| SPI SCK/MISO/MOSI/SS | 12/13/11/10 |

Để hoàn tất hồ sơ, lưu ảnh rõ hai mặt với đầu USB hướng lên, mã module/chip và revision, số chân từng hàng, tên in cạnh mỗi chân, sơ đồ đúng nhà sản xuất. Khi ngắt mọi nguồn, đối chiếu GND, EN và đường tới linh kiện bằng đo thông mạch nếu phù hợp. Ghi riêng chip USB–UART, cổng native USB và chân chỉ nối nội bộ. Xác nhận đường nguồn bằng sơ đồ trước khi cấp điện. [Tra bảng chân và sơ đồ tham chiếu](../../docs/volume-1/appendices/B.md).
