# Chạy các ví dụ Volume I

**STATICALLY REVIEWED · tất cả các ví dụ chưa được biên dịch, mô phỏng hoặc chạy trên board.** Mỗi file .cpp là một entry point hoàn chỉnh. Mẫu PlatformIO mặc định chạy [diagnostics](../../templates/platformio/src/main.cpp). Chương có snippet rút gọn sẽ ghi các điều kiện giả định cạnh snippet.

Từ gốc repo, tạo thư mục mới bằng lệnh dưới đây. Mở thư mục mới trong VS Code. Điền `include/lab_config.h` nếu ví dụ cần chân hoặc thông tin mạng. Lệnh chuẩn bị chỉ sao chép mã. Dùng quy trình cài Core riêng của [chương 00](../../docs/volume-1/chapters/00.md) cho lần build tùy chọn.

```powershell
python scripts/prepare-example.py tcp-events ..\tcp-lab
Set-Location ..\tcp-lab
pio run -e esp32s3_n16r8
```

| Ví dụ | Board | Cách thử thủ công và kết quả mong đợi |
|---|---|---|
| Diagnostics (dự án mẫu) | A–D | Chỉ cần console; chọn đúng đường UART/USB. Log lặp 3 s cho phép mở monitor muộn. So chip, bus bộ nhớ và số byte với sơ đồ/module. |
| button-irq | A–D | Nút nối GND, pull ngoài ví dụ 10 kΩ lên 3V3 trên input đã kiểm tra. Mỗi lần nhấn sinh ít nhất một cạnh xuống; bounce có thể làm count tăng thêm. |
| status-ledc | A–D | Scope ở output và GND: khoảng 5 kHz; duty đổi xấp xỉ 25/75% mỗi giây. |
| i2c-register | A–D | Cần target 3,3 V có thanh ghi đọc an toàn, địa chỉ 7 bit, pull SDA/SCL phù hợp. So giá trị với datasheet. NACK/short read có thông báo. |
| spi-loopback | A–D | Ngắt ngoại vi khác, nối MOSI với MISO; chọn SCK/MOSI/MISO/SS trong header. Log phải là loopback OK. |
| adc-meter | A–D | LAB_ADC_PIN là chân ADC1 rảnh. Đưa nguồn chuẩn nằm trong dải attenuation, đo đồng hồ song song. Raw và mV là hai lần lấy mẫu liên tiếp. |
| uart-loopback | A–D | Chọn LAB_TX/LAB_RX rảnh có hướng phù hợp, nối TX1 với RX1. UART0/USB dùng cho monitor; 0x5A được nhận lại. |
| pcnt-window | A/B/C | LAB_INPUT_PIN nhận xung logic 3,3 V, chung GND. Ở 100 Hz, số đếm tăng khoảng 50 mỗi lần đọc 0,5 s. Bộ đếm phần cứng trở về 0 khi chạm giới hạn 30000; đây là bài thử trong cửa sổ hữu hạn. C3 bị chặn bằng capability guard. |
| i2s-capture | A–D | Nguồn I2S bên ngoài phải nhận clock từ ESP và gửi dữ liệu 16-bit stereo standard I2S. Đặt LAB_BCLK, LAB_WS, LAB_I2S_DIN. Gần 64000 byte mỗi giây, kể cả khi data line yên; số byte chỉ chứng minh nhịp/buffer, cần kiểm tra nội dung riêng. |
| pulse | A–D | Đầu đo trở kháng cao, GND chung, output rảnh. Trigger cạnh lên để thấy xung 12 µs; chuỗi được gửi lại khoảng 100 ms. |
| usb-cdc | B/C | Connector native đã xác minh. Thêm `build_unflags = -DARDUINO_USB_MODE=1` cho env S3; bổ sung `-DARDUINO_USB_MODE=0 -DARDUINO_USB_CDC_ON_BOOT=0` vào build_flags hiện có. Sau enumeration mở cổng CDC; thấy dòng ESP32-S3 CDC. |
| ble-read | A–D khi stack BLE enabled | Scan tên Handbook, khám phá custom service rồi đọc characteristic, dữ liệu UTF-8 là “Volume I”. |
| tcp-events | A–D | Kết nối AP ESP32-Handbook bằng mật khẩu lab trong header; mở tối đa ba kết nối TCP đến địa chỉ in trong console, port 4242. Mỗi byte được echo, client thứ tư bị đóng. Idle 30 s giải phóng slot. |
| tcp-client | A–D | Cần STA và TCP echo server do bạn quản; có thể dùng board thứ hai chạy tcp-events. Điền LAB_SSID/PASSWORD/HOST/SERVICE. Log echo matched sau khi nhận đủ 7 byte. |
| udp-snapshot | A–D | Cùng wiring nút như button-irq. Trên AP lab, gửi ba byte GET tới port 4243; trả sequence, ms, mức pin. Nhấn giữ nút qua ít nhất một chu kỳ lấy mẫu 20 ms để quan sát mức 0. |
| preferences-read | A–D | Không cần dây, chỉ đọc. Nếu namespace chưa tồn tại sẽ báo unavailable. Nếu có, hiển thị trạng thái key và giá trị/default. |
| timer-wake | A–D | Chỉ dùng timer, mở console. Sau thông báo ngủ khoảng 10 s, thấy boot mới và wake cause tương ứng timer. CDC có thể ngắt và enumerate lại. |

Dùng Python trên máy nối AP để thử mạng. Thay HOST bằng địa chỉ in trên board tương ứng. Hai phép thử dùng firmware khác nhau.

```python
import socket
HOST = "192.168.4.1"  # thay bằng địa chỉ AP quan sát được
with socket.create_connection((HOST, 4242), timeout=3) as tcp:
    data = b"hello\n"
    tcp.sendall(data)
    result = bytearray()
    while len(result) < len(data):
        block = tcp.recv(len(data) - len(result))
        if not block:
            raise EOFError("peer closed early")
        result.extend(block)
    print(bytes(result))
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as udp:
    udp.settimeout(3)
    udp.sendto(b"GET", (HOST, 4243))
    print(udp.recvfrom(80))
```

Cấu hình chân bắt buộc dùng guard để tránh điều khiển chân flash hoặc strap theo phỏng đoán. Đọc [profile và danh sách điểm mở](../../reports/unresolved-issues.md) trước khi nối dây. Không có thủ tục nào tự upload hoặc xóa flash.

**dac-sweep · chỉ Classic.** Chuẩn bị như các ví dụ khác, với tên dac-sweep. Đấu GPIO25/32/33, điện trở 10 kΩ và diode theo [chương 07](../../docs/volume-1/chapters/07.md). Mở console 115200 rồi reset để thu đủ 256 dòng CSV. Chưa chạy trên board.
