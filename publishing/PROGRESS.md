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
