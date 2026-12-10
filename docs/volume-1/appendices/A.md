# A · API tối thiểu để làm việc

| Việc cần làm | CORE | LOOKUP khi cần | Kiểm tra ngay |
|---|---|---|---|
| Nhận dạng phần cứng | ESP.getChipModel, getFlashChipSize | getMaxAllocHeap, esp_reset_reason | Byte flash phát hiện và cấu hình profile |
| Đọc input, tạo cạnh | pinMode, digitalRead, digitalWrite | attachInterruptArg, detachInterrupt | Pull, level lúc boot, debounce |
| ADC và PWM | analogReadMilliVolts, ledcAttach, ledcWrite | analogSetPinAttenuation, ledcDetach | Pin ADC, giới hạn điện áp, kết quả attach |
| Giữ chu kỳ | millis, xTaskDelayUntil | timerBegin, timerAlarm | Đơn vị tick và độ trễ thực tế |
| Serial / I2C / SPI | Serial1.begin; Wire.begin, requestFrom; SPI.beginTransaction, transfer | timeout, buffer và endTransaction | Số byte thực, CS hoặc repeated START |
| Tạo xung có thời lượng | rmtInit, rmtWrite | rmtRead, rmtTransmitCompleted | Đơn vị tick, lifetime symbol |
| Chờ việc giữa các task | xQueueSend, xQueueReceive | notification, event group | Item copy, timeout, ownership |
| Mạng | WiFi.begin, socket, connect, recv, send, close | getaddrinfo, select, getsockopt | IP, partial I/O, errno, deadline |
| Cấu hình bền vững | Preferences.begin/getUInt/end | putUInt, LittleFS.begin(false) | Namespace, byte count, partition |
| Ngủ và đo | millis, esp_sleep_enable_timer_wakeup | esp_timer_get_time, esp_sleep_get_wakeup_cause | µs so với ms, phạm vi giữ RAM |

CORE là nhóm đáng nhớ. LOOKUP là nhóm tra khi dùng. FALLBACK chỉ dùng khi Arduino/FreeRTOS không biểu đạt yêu cầu. OPTIONAL như HID vendor hoặc MCPWM dead time cần tra thêm tài liệu của thiết bị. [Khai báo thực tế theo chương và header](../../../references/api/declarations.md).
