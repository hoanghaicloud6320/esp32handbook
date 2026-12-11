# Bàn giao bản in Volume I · 2026-12-10

Nguồn Git 0b6dbea54a8c. README của Volume I xác nhận sáu phần, 29 chương 00–28 và tám phụ lục A–H. Nhãn mục lục của một số phụ lục rút gọn so với H1. Giữ H1 đầy đủ và thứ tự README trong bản in. Phạm vi nguồn gồm 30 khối fenced code (27 cpp, một powershell, hai text), 190 dòng, 23 bảng/355 hàng, 218 liên kết và 7 SVG (6 sơ đồ chân và một đồ thị ADC/DAC). Công thức trình bày trong văn bản. Mẫu PlatformIO liên kết từ chương 01 là tệp tham khảo. Không có chỉ thị include mã trong nguồn đã kiểm kê.

## Triển khai và môi trường

Manifest và mẫu xuất bản trong publishing, lệnh dựng trong scripts/build_book.py. Bản mẫu dùng chương 01, 07 và phụ lục B. Build và dist được loại khỏi Git và khỏi phép quét liên kết tài liệu của scripts/check-volume.py. Các tệp chương, phụ lục, hình gốc, profile và ví dụ giữ nguyên.

Máy thiếu Quarto, Pandoc, XeLaTeX và makeindex. Thay thế bằng Markdown-it-py 4.3.0, WeasyPrint 70.0 với Pango 1.58.0, Pygments 2.21.0 và Beautiful Soup 4.15.0 trên CPython 3.12.14. Đọc lại PDF bằng PyMuPDF 2.2. Poppler 26.11.0 kết xuất ảnh thang xám. Requirements khóa cả phụ thuộc bắc cầu. Phông Noto Serif 2.015, Noto Sans 2.015, JetBrains Mono 2.211 lấy từ kho google/fonts, giấy phép kèm theo.

## Vấn đề đã xử lý

Bản thử dùng phông hệ thống có lỗi trích xuất dấu tiếng Việt. Dùng phông đóng gói và tắt một số phép thay glyph OpenType, sau đó đối chiếu trực tiếp văn bản trong PDF với nội dung dàn trang. Thu hẹp khoảng cách cuối đoạn và khoảng cách trong chỉ mục. Riêng chương 14 giảm khoảng cách dọc để giữ các nguồn đối chiếu trên trang chương. Khổ giấy, lề và cỡ chữ nội dung vẫn theo thiết kế chung.

## Kiểm định

Bộ kiểm tra tĩnh hiện có trả về PASS. Bộ kiểm tra xuất bản đối chiếu thứ tự, mã nguyên văn trước/sau tô cú pháp, sự hiện diện của tài sản và nội dung đoạn văn, tiêu đề, ô bảng, chú thích, khối mã trong PDF đã ghi. Kiểm tra số trang đích của các liên kết trong PDF, kích thước trang, bbox chữ theo lề ngang, phông nhúng và glyph thiếu. Sách có 159 tài liệu tham khảo, 148 mục chỉ mục, 71 trang A4.

Đã đọc các trang đại diện trên ảnh thang xám, gồm bìa, hướng dẫn, mục lục, chương 07, 14, 15, 22, phần ngắt của khối mã, đồ thị ADC/DAC, sơ đồ SuperMini và connector, bảng dài lặp tiêu đề, ghi chú trạng thái, danh mục nguồn và chỉ mục. Đây là kiểm tra theo mẫu trên màn hình. Lần xuất này chưa có bản in thử vật lý. Mức xác minh phần cứng vẫn theo từng nguồn.

Hai lần dựng đầy đủ liên tiếp từ cùng nguồn và môi trường cho cùng 557.517 byte. SHA-256: dfcd83b74bd3e7c02d19ee19d0f0aa7d3257d79c73d5b382dc5d6cf11212ce74. Thời gian chuẩn để đóng gói font lấy từ commit nguồn qua SOURCE_DATE_EPOCH.

## Bản tự chứa · 2026-12-11

Bản 71 trang và bộ dựng trước sửa đổi được lưu ở commit 9e236f2. Bản mở rộng kiểm tra toàn bộ 29 chương và 8 phụ lục. Phạm vi đầu vào trực tiếp giữ 30 khối mã/190 dòng, 23 bảng và 7 hình SVG. Bổ sung 32 nguồn đã khai báo để người đọc thao tác từ sách. Danh sách chi tiết theo chương được tái tạo trong reader-audit.json của mỗi lần dựng đầy đủ.

| Nhu cầu của người đọc | Nguồn biên soạn | Vị trí trong bản 100 trang |
|---|---|---|
| Dựng project trống, cài Core, chọn env, build/nạp/monitor | publishing/start-project.md và chương 00 | Chương 00, tr. 8–9 |
| Tạo cấu hình cho cả bốn board và nhận biết log đầu tiên | reports/compatibility-matrix.md, templates/platformio/platformio.ini và src/main.cpp | Chương 01, tr. 11 và chương 02, tr. 13 |
| Nhận diện board, giới hạn xác minh, thứ tự chân | Bốn board-profiles, các bảng và hình gốc | Chương 04, tr. 15–17, phụ lục B–C |
| Tạo lại 17 chương trình thực hành | Các tệp .cpp được chương dẫn tới trong examples/volume-1 | Mã đầy đủ tại từng chương tương ứng, tr. 20–60 |
| Tra chữ ký và header API | references/api/declarations.md | Phụ lục A, từ tr. 63 |
| Điền macro, dùng parser, đấu nối, đối chiếu đầu ra và thử TCP/UDP | lab_config.h, patterns/line-framer.h và quy trình thử examples/volume-1/README.md | Phụ lục F, từ tr. 87 |
| Kiểm tra version và giới hạn | VERSION_MANIFEST.md, references/source-index.md, reports/unresolved-issues.md | Phụ lục H, tr. 91–93 |

Đã rà soát hướng dẫn và mã khi giả định người đọc chỉ có sách, công cụ chuẩn cùng thiết bị phù hợp. Kiểm tra tĩnh đạt cho bảo toàn nội dung, cấu hình bốn board và phụ thuộc nội bộ. PDF đạt kiểm tra tự động và kiểm tra theo mẫu thang xám cho hướng dẫn project trống, cấu hình, diagnostics, board profiles, mã thực hành, khai báo API, sơ đồ chân, cách thử và chỉ mục. Bản cuối có 185 mục chỉ mục. Hướng dẫn khởi tạo cần Internet để cài các gói PlatformIO chính thức lần đầu. Các thông số PCB còn PROVISIONAL phải xác nhận trên board của người đọc. Phạm vi kiểm định là xuất bản, chưa biên dịch firmware, đo phần cứng hoặc in thử trên giấy.

Hai lần dựng toàn bộ cho PDF giống nhau từng byte, dung lượng 720.518 byte, SHA-256 ba408c8e282c5195996fb8587372cdea79f41d87e83817bc39777295fef66442. Hai phép thử loại một profile và loại mã dac-sweep đều bị chặn. Kiểm tra 202 liên kết ngoài trong PDF xác nhận không có liên kết đến file cục bộ hoặc kho handbook.
