# Các điểm còn mở

| Mục | Trạng thái | Bằng chứng cần bổ sung |
|---|---|---|
| Pinout, điện nguồn, connector, LED trên A–D | PROVISIONAL | Ảnh hai mặt, revision, mã module và schematic đúng PCB |
| B/C · bus bộ nhớ | PROVISIONAL | Đối chiếu mã linh kiện, dung lượng flash đọc từ ID và dung lượng PSRAM allocator thấy |
| Kết quả build, compiler flags, sdkconfig cuối cùng | UNVERIFIED | Build riêng trên từng env và lưu lệnh, phiên bản cùng log |
| Thời gian thực, RF, wake và điện năng | UNVERIFIED | Đo với đúng board, pin và nguồn sử dụng |

Các mục này chỉ hạn chế kết luận tương ứng. Quy trình mặc định dùng kiểm tra tĩnh.

Hai profile SuperMini đã có hình theo mẫu Nologo. Khi so PCB thực tế, kiểm tra số hàng chân, nhãn 5V/GND, mã chip và vị trí TX/RX theo [phụ lục B](../docs/volume-1/appendices/B.md).
