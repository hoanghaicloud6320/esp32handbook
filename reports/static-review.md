# Gate 7 · Rà soát Volume I

**Phạm vi:** đọc nguồn theo tag, rà soát thủ công hợp đồng API, kiểm tra tĩnh tài liệu và chuẩn bị thư mục ví dụ. Không có lần build, simulation, upload, đo điện hoặc log phần cứng. Các kết quả quan sát trong hướng dẫn lab là kết quả mong đợi.

| Chương | Điểm đã đối chiếu | Trạng thái |
|---|---|---|
| [00](../docs/volume-1/chapters/00.md) | Tag, gói framework và SDK theo MCU được tách riêng. | STATICALLY REVIEWED |
| [01](../docs/volume-1/chapters/01.md) | Đối chiếu 4 board env, dung lượng flash và từng OTA slot. | STATICALLY REVIEWED |
| [02](../docs/volume-1/chapters/02.md) | Esp.cpp đọc ID flash và dùng MALLOC_CAP_INTERNAL cho heap. | STATICALLY REVIEWED |
| [03](../docs/volume-1/chapters/03.md) | Đối chiếu ba họ CPU và ràng buộc cache/ISR. | STATICALLY REVIEWED |
| [04](../docs/volume-1/chapters/04.md) | Sáu bảng header và ba bảng SoC phân biệt vị trí vật lý, GPIO và alias. | STATICALLY REVIEWED |
| [05](../docs/volume-1/chapters/05.md) | main.cpp gọi setup trước vòng loop trong một task. | STATICALLY REVIEWED |
| [06](../docs/volume-1/chapters/06.md) | Mode input, pull ngoài cho pad chỉ input và debounce theo thời gian. | STATICALLY REVIEWED |
| [07](../docs/volume-1/chapters/07.md) | Xác nhận kiểu signed của mV, bool của DAC/LEDC và không có dacRead trong header. | STATICALLY REVIEWED |
| [08](../docs/volume-1/chapters/08.md) | Kiểm tra phép chia nguyên trong delay và busy wait trong delayMicroseconds. | STATICALLY REVIEWED |
| [09](../docs/volume-1/chapters/09.md) | Kiểm tra task handle, đường FromISR và tuổi thọ callback. | STATICALLY REVIEWED |
| [10](../docs/volume-1/chapters/10.md) | Đối chiếu HardwareSerial.begin, thứ tự rxPin/txPin và partial read. | STATICALLY REVIEWED |
| [11](../docs/volume-1/chapters/11.md) | Kiểm tra repeated START và số byte thực nhận trong Wire.cpp. | STATICALLY REVIEWED |
| [12](../docs/volume-1/chapters/12.md) | SPI.begin trả bool; transaction bao trọn CS và transfer. | STATICALLY REVIEWED |
| [13](../docs/volume-1/chapters/13.md) | Kiểm tra feature guards và lớp TinyUSB host/device của 4.0.0. | STATICALLY REVIEWED |
| [14](../docs/volume-1/chapters/14.md) | Đối chiếu PCNT/MCPWM vắng trên C3 và buffer có thể còn dùng khi RMT timeout. | STATICALLY REVIEWED |
| [15](../docs/volume-1/chapters/15.md) | Đối chiếu I2S begin, TWAI frame lifetime và giới hạn touch. | STATICALLY REVIEWED |
| [16](../docs/volume-1/chapters/16.md) | IDF dùng byte cho stack depth, task deletion cần tự trả tài nguyên. | STATICALLY REVIEWED |
| [17](../docs/volume-1/chapters/17.md) | Phân biệt mutex inheritance, ISR và critical section đa core. | STATICALLY REVIEWED |
| [18](../docs/volume-1/chapters/18.md) | Queue copy byte; queue 1 item cho snapshot, stream buffer theo SPSC. | STATICALLY REVIEWED |
| [19](../docs/volume-1/chapters/19.md) | Phân biệt total heap, largest block và miền DMA. | STATICALLY REVIEWED |
| [20](../docs/volume-1/chapters/20.md) | Event link/IP bàn giao về một socket owner, tách retry và DNS. | STATICALLY REVIEWED |
| [21](../docs/volume-1/chapters/21.md) | So API BLE 4.0.0 và GATT server với Tagged Server example. | STATICALLY REVIEWED |
| [22](../docs/volume-1/chapters/22.md) | Kiểm tra lỗi DNS, errno, partial I/O, half-close và EOF. | STATICALLY REVIEWED |
| [23](../docs/volume-1/chapters/23.md) | poll qua select trong IDF; readiness callback có deadline và bounded buffer. | STATICALLY REVIEWED |
| [24](../docs/volume-1/chapters/24.md) | Kiểm tra giới hạn frame, backpressure, scope của TCP ACK và HTTP body framing. | STATICALLY REVIEWED |
| [25](../docs/volume-1/chapters/25.md) | Chế độ read-only cho ví dụ, LittleFS mount không tự format. | STATICALLY REVIEWED |
| [26](../docs/volume-1/chapters/26.md) | Kiểm tra timer wake đơn vị µs, phân biệt resume và boot mới. | STATICALLY REVIEWED |
| [27](../docs/volume-1/chapters/27.md) | Tách ELF, reset reason, PC và liveness của task đăng ký TWDT. | STATICALLY REVIEWED |
| [28](../docs/volume-1/chapters/28.md) | Đối chiếu port, request, cấu trúc snapshot, queue và callback/task ownership. | STATICALLY REVIEWED |

## Theo target

| Env | Config/partition | Firmware build | PCB/runtime |
|---|---|---|---|
| esp32_classic | So manifest esp32dev, default.csv | Chưa chạy | PROVISIONAL / UNVERIFIED |
| esp32s3_n16r8 | Override flash 16 MiB, qio_opi, CSV 16 MiB | Chưa chạy | PROVISIONAL / UNVERIFIED |
| esp32s3_n4r2 | Override flash 4 MiB, qio_qspi, default.csv | Chưa chạy | PROVISIONAL / UNVERIFIED |
| esp32c3_supermini | So manifest C3 DevKitM-1, default.csv | Chưa chạy | PROVISIONAL / UNVERIFIED |

Giới hạn còn lại và bằng chứng để đóng từng mục được lưu trong [điểm mở](unresolved-issues.md).

## Kết quả kiểm tra cuối · 2026-12-10

Các lệnh thực sự đã chạy từ thư mục repo trên Windows:

```powershell
python scripts/fetch-sources.py
python scripts/reference-headers.py
python scripts/index-declarations.py
python scripts/check-volume.py
```

Đã đối chiếu 158 hash nguồn trong cache, tạo ba sơ đồ connector và các bảng GPIO, lập 188 mục khai báo theo header với 0 symbol yêu cầu bị thiếu. Kiểm tra cuối xác nhận 29 chương, 8 phụ lục, 4 env và các phân vùng flash nằm trong giới hạn profile. Mỗi ví dụ trong 16 ví dụ được chuẩn bị bằng lệnh prepare-example trong thư mục tạm, có main.cpp trùng khớp bản nguồn; thử lại với thư mục đã tồn tại bị từ chối đúng thiết kế. Các liên kết nội bộ đều phân giải được. Kết quả tổng hợp: STATIC CHECK PASS.

Chưa chạy pio run hoặc các lệnh nạp. Không có số liệu thời gian thực, kích thước binary hoặc công suất đo được. Bằng chứng phần cứng còn cần gồm ảnh hai mặt, mã module, revision và schematic. Các giới hạn này đã được ghi trong từng profile.

### Bổ sung sơ đồ SuperMini · 2026-12-10

Đối chiếu 18 chân mép và 20 pad GPIO mặt hàn trên mẫu S3FH4R2, 16 chân mép trên mẫu C3FN4. Đã render và kiểm tra hướng nhìn, thứ tự chân, cụm nguồn và nhãn ở cả ba SVG mới. Kiểm tra tĩnh toàn tập đạt với 6 hình, 213 liên kết nội bộ và 161 hash nguồn. PCB thực tế của người đọc vẫn ở mức PROVISIONAL.
