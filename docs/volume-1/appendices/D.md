# D · Chọn đường xuống ESP-IDF

| Yêu cầu | Mức thông thường | Khi cần IDF | Hợp đồng cần giữ |
|---|---|---|---|
| Chờ theo chu kỳ | delay hoặc xTaskDelayUntil | esp_timer cho thời gian 64 bit/callback | Callback có deadline, tránh blocking |
| Xung / đếm cạnh | LEDC, RMT | PCNT đếm trong phần cứng | Unit → channel → action → enable/start; cleanup ngược thứ tự |
| PWM đồng bộ | LEDC | MCPWM khi cần nhiều ngõ cùng timebase, dead time và brake | Timer + operator + comparator + generator trong cùng group |
| SPI streaming | SPI.transfer | spi_master khi cần queue DMA | Giữ descriptor/buffer đến completion, chọn RAM và alignment phù hợp |
| Bộ nhớ | RAII, malloc | heap_caps_malloc cho DMA, internal hoặc SPIRAM | Kiểm tra NULL, dùng đúng allocator/deallocator |
| CAN | TWAI controller + transceiver | esp_twai_onchip tạo node, callbacks, transmit | Frame TX sống hết quá trình gửi; phục hồi bus-off có kiểm soát |
| USB | USB/USBHost class có sẵn | Host class riêng khi wrapper chưa hỗ trợ protocol | Ownership PHY, endpoint, VBUS, callback context |
| Quản lý điện | Wi-Fi power save theo vòng đời | esp_sleep cho wake source và power domain | Kiểm tra mã lỗi, điều kiện wake và retention |
| Chẩn đoán | ESP, Serial | esp_reset_reason, esp_task_wdt_status | Diễn giải theo đúng sdkconfig và target |

Khi một thay đổi yêu cầu rebuild component tiền biên dịch, đó là thay đổi baseline của firmware. Lập một project IDF riêng nếu thực sự cần cấu hình đó. [API và header đã đối chiếu](../../../references/api/declarations.md).
