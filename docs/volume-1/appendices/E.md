# E · Từ điển chẩn đoán

| Dấu hiệu | Phép đo phân biệt | Nhánh xử lý |
|---|---|---|
| `No such file` ở compile | Kiểm tra include path trong lệnh compiler và tag | Tên thư viện/header đã đổi, ví dụ BLE 4.0 dùng BLE.h |
| Undefined reference | Symbol có declaration, thiếu definition hoặc archive | Kiểm tra feature guard, ABI, MCU và link command |
| Chỉ VS Code gạch đỏ | Cùng env build được hay không? | Chọn đúng env, làm mới IntelliSense |
| Nạp thất bại | PC enumerate chưa, ROM log có trả lời không? | Cáp/driver nếu không enumerate; boot strap, reset, COM bị giữ nếu có |
| USB mất khi app chạy | Có UART boot log, connector bridge hay native? | Mode 0 OTG khác mode 1 Serial/JTAG; kiểm tra CDC-on-boot và routing |
| Boot loop khi bật tải | Reset reason + rail 3V3 trong thời điểm tải tăng | Nguồn/cáp/regulator hoặc watchdog nếu rail ổn |
| Invalid partition / image quá lớn | So slot app với binary, offset cuối với flash phát hiện | Sửa CSV/profile dựa trên dung lượng vật lý |
| PSRAM 0 | Đọc mã module và log init sớm | Kiểm tra enable, Quad/Octal, matching SDK; không đoán bằng đổi cờ liên tục |
| GPIO không hoạt động | Đọc schematic và net, kiểm tra periman log | Memory/strap/USB/LED hoặc peripheral khác chiếm chân |
| ADC một giá trị cố định | Dùng nguồn chuẩn an toàn và đo điện áp pad | Sai pad/attenuation, input nổi hoặc channel bận |
| I2C timeout / SPI toàn FF | Đo pull-up, ACK hoặc CS/MISO | I2C: địa chỉ và bus bị giữ; SPI: CS/mode hoặc MISO không có driver |
| Task đứng dù CPU còn rảnh | Thu trạng thái task và timeout lock | Deadlock, chờ queue, sai handle hoặc priority inversion |
| Free heap lớn mà cấp phát lỗi | Đọc largest block đúng capability | Fragmentation hoặc thiếu RAM đủ điều kiện DMA |
| Kết nối Wi-Fi nhưng TCP lỗi | IP, DNS, route, port, errno | Tách name resolution, connect và protocol |
| TCP nhận “thiếu message” | Log count từng recv và trạng thái parser | Tích partial frame; phân biệt EOF với timeout |
| Wake liên tục | Đọc wake cause và mức pad lúc ngủ | Sai polarity, input nổi hoặc nguồn wake đang tác động |

[Mạch chẩn đoán và firmware tham chiếu](../chapters/02.md) · [Bằng chứng cần thu trên PCB](../../../reports/unresolved-issues.md).
