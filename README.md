# ESP32 — The Minimal API Handbook

**Volume I · Phần cứng, Arduino core, ngoại vi, FreeRTOS và mạng.** Dành cho người đã biết C/C++, thread và Winsock. Bắt đầu bằng [mục lục tiếng Việt](docs/volume-1/README.md), hoặc mở [bản đối chiếu BSD sockets](docs/volume-1/chapters/22.md) nếu đang chuyển mã từ Windows.

| Khi cần | Mở |
|---|---|
| Tạo dự án cho một trong bốn board | [Dự án PlatformIO với diagnostics](templates/platformio/platformio.ini) |
| Xác định có thể dùng một chân hay không | [Bảng chân theo kit, SoC và module](docs/volume-1/appendices/B.md) |
| Chạy một bài thực hành | [Ví dụ và cách quan sát kết quả](examples/volume-1/README.md) |
| Tìm header, overload hoặc giá trị mặc định | [Khai báo theo phiên bản](references/api/declarations.md) |
| Kiểm tra cơ sở của một kết luận | [Manifest](VERSION_MANIFEST.md) · [Nguồn](references/source-index.md) · [Kết quả rà soát](reports/static-review.md) |

Baseline dùng PlatformIO Core 6.2.0, espressif32 9.0.0, Arduino-ESP32 4.0.0 và IDF 6.1.1. Các ví dụ đã rà soát tĩnh, chưa biên dịch hoặc thử trên board. Tên profile phần cứng là giả thiết có điều kiện. Đặc tả cùng FINAL OVERRIDE lưu trong [PROJECT_SPEC.md](PROJECT_SPEC.md); trạng thái nối tiếp trong [PROGRESS.md](PROGRESS.md).

[Đặc tả gốc về phạm vi hai volume](references/writing-block.md) mô tả chi tiết Volume I và chủ đề dành cho Volume II. Quy tắc thực hiện hiện hành nằm trong PROJECT_SPEC.md.
