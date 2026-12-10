# ESP32-C3 SuperMini

**PROVISIONAL · PCB thực tế chưa định danh.** Mẫu dùng board ID `esp32-c3-devkitm-1`. Giả định flash 4 MiB. Kiểm tra mã chip, anten, D−/D+, LED và cực tính, nút BOOT. GPIO8/9 là strap và đồng thời là mặc định I2C của variant.

| Mặc định phần mềm | GPIO theo thứ tự |
|---|---|
| UART TX/RX | 21/20 |
| I2C SDA/SCL | 8/9 |
| SPI SCK/MISO/MOSI/SS | 4/5/6/7 |

Để hoàn tất hồ sơ, lưu ảnh rõ hai mặt với đầu USB hướng lên, mã module/chip và revision, số chân từng hàng, tên in cạnh mỗi chân, sơ đồ đúng nhà sản xuất. Khi ngắt mọi nguồn, đối chiếu GND, EN và đường tới linh kiện bằng đo thông mạch nếu phù hợp. Ghi riêng chip USB–UART, cổng native USB và chân chỉ nối nội bộ. Xác nhận đường nguồn bằng sơ đồ trước khi cấp điện. [Tra bảng chân và sơ đồ tham chiếu](../../docs/volume-1/appendices/B.md).

Mẫu Nologo ESP32-C3FN4 có 8 chân mỗi cạnh, LED xanh ở GPIO8. Khi nhìn mặt USB-C với miệng cổng hướng lên, GPIO5 ở góc trên trái và 5V ở góc trên phải. [Sơ đồ hai hàng chân](../../docs/volume-1/assets/c3-supermini.svg).
