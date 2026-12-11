## Từ thư mục trống đến dòng log đầu tiên

Tạo một thư mục mới, chẳng hạn `esp-lab`, rồi chọn **File → Open Folder** trong VS Code. Mở terminal PowerShell tại thư mục đó. Tạo hai thư mục con `src` và `include`. Mọi đường dẫn trong các bước dưới đây đều tính từ thư mục project bạn vừa tạo.

1. Xác định mã in trên chip/module và hướng connector theo [bốn profile phần cứng](../docs/volume-1/chapters/04.md) và [bảng chân](../docs/volume-1/appendices/B.md). Nếu PCB khác hình tham chiếu, bắt đầu bằng diagnostics qua console và xác minh sơ đồ trước khi nối ngoại vi.
2. Tạo `platformio.ini` ở gốc project. Giữ các cờ trên cùng dòng sau mỗi khóa `build_flags =`, kể cả khi dòng dài tự ngắt trên giấy. Chép nguyên [cấu hình bốn environment](../templates/platformio/platformio.ini). Các board ID và hai bảng phân vùng mặc định đi kèm gói đã khóa. Cả bốn cấu hình dùng framework Arduino với SDK và thư viện đi kèm. Project mẫu dùng được các tệp của gói chuẩn, không cần tạo board JSON, partition CSV hoặc sdkconfig riêng.
3. Tạo `src/main.cpp` và chép [chương trình diagnostics](../templates/platformio/src/main.cpp). Cài Python có lệnh `py` trên Windows. Trong terminal của project, thực hiện các lệnh cài Core và build ở mục Thực hành của chương này. Lần đầu cần Internet để PlatformIO cài platform, framework và toolchain.
4. Thay tên environment ở mọi lệnh bằng tên tương ứng với board A, B, C hoặc D trong bảng ở [chương 01](../docs/volume-1/chapters/01.md). Ví dụ dưới đây dùng board A. Sau khi build thành công, cắm đúng cổng USB có đường dữ liệu. Chỉ chạy lệnh upload khi đã kiểm tra board đích và chấp nhận thay firmware hiện tại.

```powershell
.\.venv\Scripts\pio device list
.\.venv\Scripts\pio run -e esp32_classic -t upload
.\.venv\Scripts\pio device monitor -e esp32_classic
```

Nếu có nhiều cổng, thêm `--upload-port COM7` vào lệnh upload hoặc `--port COM7` vào lệnh monitor, thay COM7 bằng cổng quan sát được. Đóng monitor trước khi nạp lại. Diagnostics in tên profile, model, revision, dung lượng flash và PSRAM mỗi ba giây ở 115200 baud. So sánh kết quả với profile đã chọn. Console trống, cổng biến mất hoặc PSRAM bằng 0 được phân tích ở [chương 02](../docs/volume-1/chapters/02.md).

### Chuyển sang một bài thực hành

Giữ nguyên cấu hình project. Thay toàn bộ `src/main.cpp` bằng **một** chương trình hoàn chỉnh có tên bài ở đầu phần mã. Nếu chương trình dùng `lab_config.h`, tạo [include/lab_config.h](../examples/volume-1/lab_config.h) và điền chân hoặc giá trị mạng riêng theo sơ đồ đã xác nhận. Các dấu ba chấm trong dòng chú thích là vị trí cho giá trị của bạn. Bảng [đấu nối và kết quả mong đợi](../examples/volume-1/README.md) ghi điều kiện riêng của từng bài, kể cả cờ USB cho bài CDC. Sau mỗi lần đổi bài, build, nạp và mở monitor cho cùng environment. Các đoạn mã ngắn ở mục giải thích API minh họa thao tác trong ngữ cảnh đã nêu. Dùng chương trình có nhãn **src/main.cpp** khi cần một entry point hoàn chỉnh.
