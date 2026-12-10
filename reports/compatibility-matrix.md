# Ma trận theo môi trường

| Environment | Cơ sở build | Cấu hình đề xuất | Kiểm chứng |
|---|---|---|---|
| esp32_classic | esp32dev | 4 MiB, UART | Board manifest SOURCE VERIFIED; PCB PROVISIONAL; chưa build/nạp |
| esp32s3_n16r8 | esp32-s3-devkitc-1 | 16 MiB QIO + OPI PSRAM | Board manifest SOURCE VERIFIED; PCB PROVISIONAL; chưa build/nạp |
| esp32s3_n4r2 | esp32-s3-devkitc-1 | 4 MiB QIO + Quad PSRAM | Board manifest SOURCE VERIFIED; PCB PROVISIONAL; chưa build/nạp |
| esp32c3_supermini | esp32-c3-devkitm-1 | 4 MiB, USB Serial/JTAG nếu PCB nối | Board manifest SOURCE VERIFIED; PCB PROVISIONAL; chưa build/nạp |

Xem [ma trận peripheral](../docs/volume-1/appendices/C.md). Không có log biên dịch hay đo điện.
