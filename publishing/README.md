# Dựng bản in ESP32 Handbook

Chạy từ thư mục gốc của kho. Cần Git, CPython 3.12, Pango và các thư viện phụ thuộc của Pango. Trên Windows, thêm thư mục bin chứa pango-view.exe vào PATH, hoặc đặt WEASYPRINT_DLL_DIRECTORIES tới thư mục DLL của Pango. Môi trường kiểm tra dùng MSYS2 UCRT64. Quy trình cài đặt Pango cho mỗi hệ điều hành có trong [hướng dẫn của WeasyPrint](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html). Poppler pdftoppm dùng để kiểm tra trực quan.

Khởi tạo môi trường riêng một lần trong PowerShell có CPython trên PATH.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r publishing/requirements.txt
```

Dựng lại toàn bộ sách bằng một lệnh trong môi trường đã kích hoạt.

```powershell
python scripts/build_book.py --volume 1
```

Thêm `--sample-only` để kiểm tra riêng mẫu. Mỗi lần chạy có thư mục riêng trong `build/volume-1/`. File JSON cạnh PDF trung gian ghi hash nguồn, số khối mã, dòng mã, bảng, hàng, hình, liên kết và số trang đích. Thông báo lỗi trả về mã thoát khác 0. PDF hoàn chỉnh chỉ chuyển sang `dist/ESP32-Handbook-Volume-1.pdf` sau khi vượt kiểm tra. Việc mở tệp bằng chương trình khóa quyền ghi trên Windows có thể cản bước thay thế.

## Nguồn và dàn trang

`volume-1.json` chỉ định nguồn, thứ tự, metadata, mẫu đại diện, danh sách hình, từ khóa chỉ mục và đường dẫn xuất. Bộ dựng đối chiếu từng phần và từng đường dẫn với mục lục trong README của tập. Dùng tiêu đề H1 nguyên văn của chương và phụ lục, kể cả khi nhãn liên kết mục lục viết tắt. Nội dung hướng dẫn mở đầu lấy từ đoạn đầu của chính README. Với tập mới, cung cấp manifest cùng cấu trúc, các định danh tệp duy nhất và nội dung tương ứng.

Markdown-it đọc CommonMark với bảng pipe. Pygments tô đậm từ khóa và phân biệt chú thích bằng sắc xám. Bộ dựng đối chiếu từng khối mã sau tô cú pháp với nguồn, phân giải ảnh từ vị trí tệp Markdown và giữ nguyên SVG. Liên kết đến chương hoặc hình trong sách nhận số trang thực. Manifest reader-sources.json đặt từng cấu hình, chương trình, header, profile và hướng dẫn vào một mục in duy nhất. Liên kết đến nguồn nội bộ phải dẫn đến mục đó hoặc bộ dựng dừng. Các liên kết tới SDK và tài liệu hãng nhận số tài liệu tham khảo. URL kho sách chỉ dùng để ghi nhận nguồn.

WeasyPrint dàn trang với CSS paged media. Lượt đầu xác định trang của mỗi điểm chỉ mục. Lượt sau chèn danh sách theo alphabet, gộp các lần xuất hiện cùng trang và kiểm tra tất cả đích trang còn khớp. Chỉ mục lấy từ khóa được chọn và tên khai báo trong dữ liệu API, tìm trong lời giải thích, tiêu đề và bảng. Các ví dụ mã đứng riêng không tạo mục chỉ mục. Trang mới bắt đầu cho mỗi chương, lề trong 28 mm, ngoài 17 mm, trên và dưới 20 mm. Noto Serif, Noto Sans và JetBrains Mono đi cùng bộ dựng dưới giấy phép OFL trong thư mục fonts. Các SVG giữ phông theo tác giả.

## Kiểm định

Bộ dựng kiểm tra mục lục nguồn, tài sản, mã, liên kết, bookmark, số trang, khổ A4, lề ngang và font nhúng. Nó đọc lại đoạn văn, ô bảng, mã và chú thích trong lớp văn bản PDF để bắt sai dấu hoặc thiếu nội dung. Khi đối chiếu PDF, khoảng trắng dàn trang được bỏ qua. Kiểm tra nguồn mã trước đó giữ cả khoảng trắng và xuống dòng. Tệp render.log phải rỗng.

Khi thay đổi mẫu hoặc nguồn, mở bản mẫu và các trang đại diện của bản hoàn chỉnh ở chế độ thang xám. Chú ý các trang có bảng dài, chuyển chương, sơ đồ chân và chỉ mục. Có thể kết xuất một trang bằng `pdftoppm -gray -png -singlefile -f 7 -l 7 input.pdf page-7`. Kết quả kiểm tra trực quan của lần bàn giao được lưu trong PROGRESS.md tại thư mục này.

## Kiểm tra sách tự chứa

Reader-audit.json trong thư mục build ghi các nguồn phụ thuộc của từng chương, SHA-256 và mục đích trong sách. Đối chiếu trường target với destinations trong complete.json để lấy trang thực tế. Báo cáo sample-reader.json chỉ áp dụng cho mẫu. Kết quả phát hành cần cả kiểm tra bản đầy đủ và kiểm tra trực quan.

Khi thêm bài, khai báo tệp nguồn và chương đích trong reader-sources.json. In một entry point cho mỗi bài, cập nhật điều kiện thử và kết quả mong đợi. Bộ dựng kiểm tra các header, macro LAB_, setup/loop, profile tương ứng với mỗi environment, khóa cấu hình dùng chung và đích liên kết. Khi thêm header SDK, đối chiếu với baseline trước khi đưa vào danh sách thư viện có sẵn. Khi thêm chỉ dẫn bằng văn xuôi, rà lại thao tác từ góc nhìn người chỉ có sách giấy.
