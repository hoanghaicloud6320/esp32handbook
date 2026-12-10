# G · Winsock2, Linux và ESP32

| Chi tiết cần sửa khi port | Windows | Linux | ESP32 |
|---|---|---|---|
| Khởi tạo / kết thúc | WSAStartup / WSACleanup | N/A | Đưa interface lên và chờ IP |
| Handle không hợp lệ | INVALID_SOCKET | −1 | −1 |
| Read/write | recv/send, buffer char*, len int | recv/send, size_t, ssize_t | Dùng subset BSD của lwIP |
| Độ dài sockaddr | int theo API Winsock | socklen_t | socklen_t |
| Mã lỗi | WSAGetLastError ngay sau lỗi | errno | errno; DNS dùng mã EAI |
| Chuyển non-blocking | ioctlsocket(FIONBIO) | fcntl(F_SETFL) | fcntl hoặc ioctl hỗ trợ trên socket |
| Chưa sẵn sàng | WSAEWOULDBLOCK | EAGAIN/EWOULDBLOCK | EAGAIN/EWOULDBLOCK |
| select | nfds bị bỏ qua, fd_set chứa SOCKET | nfds=maxfd+1 | nfds=maxfd+1; chú ý giới hạn fd_set/SDK |
| Timeout SO_RCVTIMEO | DWORD millisecond | timeval | timeval qua BSD API của IDF |
| Đóng | shutdown(SD_SEND), closesocket | shutdown(SHUT_WR), close | shutdown(SHUT_WR), close |
| Mô hình nhiều kết nối | select/WSAPoll, overlapped + IOCP | select/poll/epoll | select; poll gọi select nội bộ |
| Peer đóng TCP có trật tự | recv trả 0 khi len > 0 | như Windows | như Windows |

Các platform dùng chung TCP stream, UDP datagram, network byte order, partial I/O và DNS lookup. So sánh từng option/flag với header đích; không sao chép toàn bộ flags từ Linux. [Chương thực hành BSD](../chapters/22.md) · [Winsock select](https://learn.microsoft.com/en-us/windows/win32/api/winsock2/nf-winsock2-select) · [IDF lwIP](https://github.com/espressif/esp-idf/blob/v6.1.1/docs/en/api-guides/lwip.rst).
