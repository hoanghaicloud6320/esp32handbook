# H · Phiên bản, bằng chứng và giới hạn

[Version manifest](../../../VERSION_MANIFEST.md) khóa Core, development platform, framework và SDK cho toàn bộ sách. [Danh mục nguồn](../../../references/source-index.md) chỉ tới các file đúng tag và các datasheet của hãng. Bằng chứng máy đọc được giữ URL và SHA-256 của nội dung đã truy xuất.

| Trạng thái | Ý nghĩa trong Volume I |
|---|---|
| SOURCE VERIFIED | Đã đối chiếu header, implementation, manifest hoặc tài liệu gốc đúng phạm vi nêu |
| STATICALLY REVIEWED | Đã đọc mã, rà soát interface/ownership/giới hạn hoặc chạy kiểm tra cấu trúc tĩnh |
| PROVISIONAL | Cần xác định thêm module hoặc PCB cụ thể |
| UNVERIFIED | Chưa đủ bằng chứng cho nhận định, phép đo hoặc execution |
| UNSUPPORTED | Hạn chế có căn cứ trên target ghi rõ |
| BLOCKED | Mục phụ thuộc nguồn hoặc quyền chưa có |
| COMPILE VERIFIED / HARDWARE VERIFIED | Dành cho kết quả có log build / bằng chứng trên board thật |

Không có firmware được biên dịch, mô phỏng, nạp hoặc thử trong lần phát hành này. Tên API hiện diện trong header vẫn có thể bị feature guard loại khỏi binary. Các sơ đồ chỉ mô tả kit đã xác định trong tài liệu. [Điểm mở](../../../reports/unresolved-issues.md) · [Quy trình thử thủ công](../../../examples/volume-1/README.md).
