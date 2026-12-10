# ESP32-S3 N4R2 SuperMini

**PROVISIONAL · PCB thực tế chưa định danh.** Mẫu dùng board ID `esp32-s3-devkitc-1`. Giả định 4 MiB Quad flash và 2 MiB Quad PSRAM. Kiểm tra mã chip, chip flash rời và sơ đồ của đúng PCB. Header DevKitC và LED của variant không định danh SuperMini.

| Mặc định phần mềm | GPIO theo thứ tự |
|---|---|
| UART TX/RX | 43/44 |
| I2C SDA/SCL | 8/9 |
| SPI SCK/MISO/MOSI/SS | 12/13/11/10 |

Để hoàn tất hồ sơ, lưu ảnh rõ hai mặt với đầu USB hướng lên, mã module/chip và revision, số chân từng hàng, tên in cạnh mỗi chân, sơ đồ đúng nhà sản xuất. Khi ngắt mọi nguồn, đối chiếu GND, EN và đường tới linh kiện bằng đo thông mạch nếu phù hợp. Ghi riêng chip USB–UART, cổng native USB và chân chỉ nối nội bộ. Xác nhận đường nguồn bằng sơ đồ trước khi cấp điện. [Tra bảng chân và sơ đồ tham chiếu](../../docs/volume-1/appendices/B.md).

Mẫu dùng để tra vị trí là Nologo ESP32-S3FH4R2 với 9 chân mỗi cạnh, TX và RX ở góc trên trái khi nhìn mặt USB-C. Mã FH4R2 của mẫu chỉ bộ nhớ tích hợp trong package. [Mặt có USB-C](../../docs/volume-1/assets/s3-supermini.svg) · [Mặt hàn](../../docs/volume-1/assets/s3-supermini-back.svg).
