# F · Mẫu C/C++ dùng lại

**Parser theo dòng.** Giữ một [LineFramer](../../../patterns/line-framer.h) cho mỗi connection. Sau recv thành công gọi `parser.feed(buf,n,onLine)`. Buffer 128 byte, delimiter LF, giữ nguyên CR nếu đến từ CRLF. Dòng dài hơn 128 byte bị bỏ đến hết LF. Reset cả parser trên reconnect. Callback nhận vùng nhớ mượn chỉ còn hợp lệ đến khi parser tiếp tục xử lý.

| Đầu vào qua nhiều lần đọc | Callback mong đợi |
|---|---|
| “ab” rồi “c\\n” | Một dòng “abc” |
| “a\\nb\\n” | Hai dòng độc lập |
| “\\n” | Một dòng rỗng |
| 129 byte + LF rồi “ok\\n” | Chỉ nhận “ok” |
| EOF trong “part” | Hủy phần dang dở khi đóng peer |

**Một owner cho socket.** Giữ fd = −1 khi chưa sở hữu. Tạo → kiểm tra → chuyển ownership rõ ràng. Chỉ owner dispatch, shutdown và close. Sau close gán −1 trước khi tái sử dụng slot. [Ví dụ select với backpressure theo peer](../../../examples/volume-1/tcp-events.cpp).

**Producer nhanh, consumer chậm.** Snapshot dùng queue dài 1. Nếu phải giữ lịch sử, dùng ring buffer với head/tail và chính sách khi đầy. Một writer/reader ở hai core vẫn cần atomic acquire/release cho indices hoặc primitive RTOS đã hỗ trợ. Lưu counter drop ở owner để có số liệu thật. [Ví dụ snapshot](../../../examples/volume-1/udp-snapshot.cpp).

**Mốc thời gian.** Dùng `uint32_t(now - last) >= period` cho khoảng thời gian trong một vòng wrap. Đặt last=now để bỏ nhịp cũ; cập nhật theo bội số period để giữ pha. Với deadline I/O, tính lại thời gian còn trước mỗi lần chờ thay vì khởi động lại timeout toàn phần sau từng byte. [TCP client có deadline](../../../examples/volume-1/tcp-client.cpp).
