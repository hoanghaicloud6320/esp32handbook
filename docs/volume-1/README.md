# ESP32 · Volume I

Nếu mới cầm board, đọc 00–04 trước khi chọn chân. Nếu đã quen peripheral, dùng phụ lục A để tìm API và B để kiểm tra đường nối. Mỗi chương chỉ ra ngữ cảnh task/ISR, vòng đời tài nguyên và các lỗi có thể quan sát. Các đoạn minh họa có thể giả định biến hoặc hàm do ứng dụng cung cấp. [Dự án ví dụ hoàn chỉnh](../../examples/volume-1/README.md).

## Nền tảng và phần cứng

- [00 · Khóa môi trường phát triển](chapters/00.md)
- [01 · Một dự án PlatformIO cho bốn board](chapters/01.md)
- [02 · Chẩn đoán từ nguồn điện đến firmware](chapters/02.md)
- [03 · Kiến trúc ESP32 và đường đi của dữ liệu](chapters/03.md)
- [04 · Đọc sơ đồ board và chọn chân](chapters/04.md)

## Core API

- [05 · Vòng đời Arduino và ngữ cảnh của loop](chapters/05.md)
- [06 · GPIO, pull-up và nút nhấn](chapters/06.md)
- [07 · Đo điện áp và tạo PWM](chapters/07.md)
- [08 · Đồng hồ, timer và chu kỳ](chapters/08.md)
- [09 · Ngắt và chuyển sự kiện về task](chapters/09.md)

## Ngoại vi

- [10 · UART và Serial](chapters/10.md)
- [11 · I2C và giao dịch đọc thanh ghi](chapters/11.md)
- [12 · SPI, chip select và chia sẻ bus](chapters/12.md)
- [13 · USB trên ESP32-S3 và ESP32-C3](chapters/13.md)
- [14 · RMT, PCNT và MCPWM](chapters/14.md)
- [15 · I2S, TWAI, DMA và cảm ứng điện dung](chapters/15.md)

## FreeRTOS

- [16 · Task, priority và scheduler](chapters/16.md)
- [17 · Đồng bộ và quyền truy cập dữ liệu](chapters/17.md)
- [18 · IPC, queue và event](chapters/18.md)
- [19 · Heap, stack và PSRAM](chapters/19.md)

## Kết nối

- [20 · Wi-Fi và vòng đời của interface](chapters/20.md)
- [21 · Bluetooth Classic và BLE](chapters/21.md)
- [22 · BSD sockets từ Winsock2 đến lwIP](chapters/22.md)
- [23 · I/O bất đồng bộ và vòng lặp sự kiện](chapters/23.md)
- [24 · Các mẫu ứng dụng TCP, UDP, HTTP và TLS](chapters/24.md)

## Kỹ thuật firmware

- [25 · NVS, filesystem và thẻ SD](chapters/25.md)
- [26 · Nguồn, sleep và wake](chapters/26.md)
- [27 · Đọc crash, JTAG, watchdog và profiling](chapters/27.md)
- [28 · Firmware tích hợp theo quyền sở hữu](chapters/28.md)

## Phụ lục

- [A · API tối thiểu](appendices/A.md)
- [B · Chân và sơ đồ connector](appendices/B.md)
- [C · Ma trận khả năng](appendices/C.md)
- [D · Khi nào dùng ESP-IDF](appendices/D.md)
- [E · Từ điển chẩn đoán](appendices/E.md)
- [F · Mẫu C/C++ dùng lại](appendices/F.md)
- [G · So sánh Winsock, POSIX và lwIP](appendices/G.md)
- [H · Phiên bản, nguồn và giới hạn](appendices/H.md)
