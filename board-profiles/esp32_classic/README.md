# ESP32-D0WD-V3

**PROVISIONAL · PCB thực tế chưa định danh.** Mẫu dùng board ID `esp32dev`. 4 MiB tham chiếu theo esp32dev. D0WD-V3 định danh chip, không định danh module, dung lượng SPI flash hay PCB. Xác định WROOM/WROVER, kiểm tra GPIO16/17 nếu module có PSRAM.

| Mặc định phần mềm | GPIO theo thứ tự |
|---|---|
| UART TX/RX | 1/3 |
| I2C SDA/SCL | 21/22 |
| SPI SCK/MISO/MOSI/SS | 18/19/23/5 |

Để hoàn tất hồ sơ, lưu ảnh rõ hai mặt với đầu USB hướng lên, mã module/chip và revision, số chân từng hàng, tên in cạnh mỗi chân, sơ đồ đúng nhà sản xuất. Khi ngắt mọi nguồn, đối chiếu GND, EN và đường tới linh kiện bằng đo thông mạch nếu phù hợp. Ghi riêng chip USB–UART, cổng native USB và chân chỉ nối nội bộ. Xác nhận đường nguồn bằng sơ đồ trước khi cấp điện. [Tra bảng chân và sơ đồ tham chiếu](../../docs/volume-1/appendices/B.md).
