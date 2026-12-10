# Khai báo trong baseline

Tra theo chương. Mỗi liên kết đi tới dòng khai báo của tag/commit đã kiểm tra ngày 2026-12-09. Macro hiển thị phần tham số; overload và feature guard xem tại header. Với sockets, tên nội bộ lwip_* giúp tìm implementation; các ví dụ dùng tên BSD qua VFS. Hợp đồng hoạt động, lỗi, đơn vị và thứ tự khởi tạo được giải thích trong chương tương ứng.

<a id="ch02"></a>
## [Chương 02](../../docs/volume-1/chapters/02.md)

- `const char *getChipModel();` · [Esp.h, L79](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/Esp.h#L79)
- `uint8_t getChipCores();` · [Esp.h, L80](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/Esp.h#L80)
- `uint32_t getCpuFreqMHz();` · [Esp.h, L81](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/Esp.h#L81)
- `uint32_t getFlashChipSize();` · [Esp.h, L91](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/Esp.h#L91)
- `uint32_t getFreePsram();` · [Esp.h, L74](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/Esp.h#L74)
- `uint32_t getHeapSize();` · [Esp.h, L67](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/Esp.h#L67)
- `uint32_t getMaxAllocHeap();` · [Esp.h, L70](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/Esp.h#L70)

<a id="ch05"></a>
## [Chương 05](../../docs/volume-1/chapters/05.md)

- `void delay(uint32_t);` · [esp32-hal.h, L172](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal.h#L172)
- `unsigned long millis();` · [esp32-hal.h, L171](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal.h#L171)

<a id="ch06"></a>
## [Chương 06](../../docs/volume-1/chapters/06.md)

- `void pinMode(uint8_t pin, uint8_t mode);` · [esp32-hal-gpio.h, L74](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-gpio.h#L74)
- `int digitalRead(uint8_t pin);` · [esp32-hal-gpio.h, L76](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-gpio.h#L76)
- `void digitalWrite(uint8_t pin, uint8_t val);` · [esp32-hal-gpio.h, L75](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-gpio.h#L75)

<a id="ch07"></a>
## [Chương 07](../../docs/volume-1/chapters/07.md)

- `uint16_t analogRead(uint8_t pin);` · [esp32-hal-adc.h, L48](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-adc.h#L48)
- `int32_t analogReadMilliVolts(uint8_t pin);` · [esp32-hal-adc.h, L60](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-adc.h#L60)
- `void analogReadResolution(uint8_t bits);` · [esp32-hal-adc.h, L69](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-adc.h#L69)
- `void analogSetPinAttenuation(uint8_t pin, adc_attenuation_t attenuation);` · [esp32-hal-adc.h, L81](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-adc.h#L81)
- `bool ledcAttach(uint8_t pin, uint32_t freq, uint8_t resolution);` · [esp32-hal-ledc.h, L89](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-ledc.h#L89)
- `bool ledcWrite(uint8_t pin, uint32_t duty);` · [esp32-hal-ledc.h, L116](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-ledc.h#L116)
- `bool ledcDetach(uint8_t pin);` · [esp32-hal-ledc.h, L176](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-ledc.h#L176)
- `bool dacWrite(uint8_t pin, uint8_t value);` · [esp32-hal-dac.h, L19](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-dac.h#L19)
- `bool dacDisable(uint8_t pin);` · [esp32-hal-dac.h, L20](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-dac.h#L20)

<a id="ch08"></a>
## [Chương 08](../../docs/volume-1/chapters/08.md)

- `unsigned long micros();` · [esp32-hal.h, L170](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal.h#L170)
- `unsigned long millis();` · [esp32-hal.h, L171](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal.h#L171)
- `void delay(uint32_t);` · [esp32-hal.h, L172](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal.h#L172)
- `void delayMicroseconds(uint32_t us);` · [esp32-hal.h, L173](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal.h#L173)
- `hw_timer_t *timerBegin(uint32_t frequency);` · [esp32-hal-timer.h, L35](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-timer.h#L35)
- `void timerAttachInterrupt(hw_timer_t *timer, void (*userFunc)(void));` · [esp32-hal-timer.h, L50](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-timer.h#L50)
- `void timerAlarm(hw_timer_t *timer, uint64_t alarm_value, bool autoreload, uint64_t reload_count);` · [esp32-hal-timer.h, L54](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-timer.h#L54)
- `void timerEnd(hw_timer_t *timer);` · [esp32-hal-timer.h, L36](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-timer.h#L36)

<a id="ch09"></a>
## [Chương 09](../../docs/volume-1/chapters/09.md)

- `void attachInterruptArg(uint8_t pin, void (*)(void *), void *arg, int mode);` · [esp32-hal-gpio.h, L79](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-gpio.h#L79)
- `void detachInterrupt(uint8_t pin);` · [esp32-hal-gpio.h, L80](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-gpio.h#L80)
- `#define ulTaskNotifyTake( xClearCountOnExit, xTicksToWait )` · [task.h, L2529](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/task.h#L2529)
- `#define vTaskNotifyGiveFromISR( xTaskToNotify, pxHigherPriorityTaskWoken )` · [task.h, L2429](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/task.h#L2429)

<a id="ch10"></a>
## [Chương 10](../../docs/volume-1/chapters/10.md)

- `void begin( unsigned long baud, uint32_t config = SERIAL_8N1, int8_t rxPin = -1, int8_t txPin = -1, bool invert = false, unsigned long timeout_ms = 20000UL, uint8_t rxfifo_full_thrhd = 120 );` · [HardwareSerial.h, L327](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L327)
- `void end(void);` · [HardwareSerial.h, L331](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L331)
- `int available(void);` · [HardwareSerial.h, L333](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L333)
- `int read(void);` · [HardwareSerial.h, L336](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L336)
- `size_t read(uint8_t *buffer, size_t size);` · [HardwareSerial.h, L337](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L337)
- `inline size_t read(char *buffer, size_t size);` · [HardwareSerial.h, L338](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L338)
- `size_t write(uint8_t);` · [HardwareSerial.h, L348](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L348)
- `size_t write(const uint8_t *buffer, size_t size);` · [HardwareSerial.h, L349](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L349)
- `inline size_t write(const char *buffer, size_t size);` · [HardwareSerial.h, L350](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L350)
- `inline size_t write(const char *s);` · [HardwareSerial.h, L353](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L353)
- `inline size_t write(unsigned long n);` · [HardwareSerial.h, L356](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L356)
- `inline size_t write(long n);` · [HardwareSerial.h, L359](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L359)
- `inline size_t write(unsigned int n);` · [HardwareSerial.h, L362](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L362)
- `inline size_t write(int n);` · [HardwareSerial.h, L365](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L365)
- `size_t setRxBufferSize(size_t new_size);` · [HardwareSerial.h, L420](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L420)
- `size_t readBytes(uint8_t *buffer, size_t length);` · [HardwareSerial.h, L342](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L342)
- `size_t readBytes(char *buffer, size_t length);` · [HardwareSerial.h, L343](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/HardwareSerial.h#L343)

<a id="ch11"></a>
## [Chương 11](../../docs/volume-1/chapters/11.md)

- `bool begin() override final;` · [Wire.h, L89](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Wire/src/Wire.h#L89)
- `bool begin(uint8_t address) override final;` · [Wire.h, L93](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Wire/src/Wire.h#L93)
- `bool begin(int sda, int scl, uint32_t frequency = 0);` · [Wire.h, L121](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Wire/src/Wire.h#L121)
- `bool begin(uint8_t slaveAddr, int sda, int scl, uint32_t frequency);` · [Wire.h, L123](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Wire/src/Wire.h#L123)
- `void beginTransmission(uint8_t address) override;` · [Wire.h, L108](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Wire/src/Wire.h#L108)
- `size_t write(uint8_t) override;` · [Wire.h, L133](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Wire/src/Wire.h#L133)
- `size_t write(const uint8_t *, size_t) override;` · [Wire.h, L134](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Wire/src/Wire.h#L134)
- `uint8_t endTransmission(bool stopBit) override;` · [Wire.h, L109](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Wire/src/Wire.h#L109)
- `uint8_t endTransmission() override;` · [Wire.h, L110](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Wire/src/Wire.h#L110)
- `size_t requestFrom(uint8_t address, size_t len, bool stopBit) override;` · [Wire.h, L112](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Wire/src/Wire.h#L112)
- `size_t requestFrom(uint8_t address, size_t len) override;` · [Wire.h, L113](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Wire/src/Wire.h#L113)
- `void setTimeOut(uint16_t timeOutMillis);` · [Wire.h, L128](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Wire/src/Wire.h#L128)
- `bool end() override;` · [Wire.h, L102](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Wire/src/Wire.h#L102)

<a id="ch12"></a>
## [Chương 12](../../docs/volume-1/chapters/12.md)

- `bool begin(int8_t sck = -1, int8_t miso = -1, int8_t mosi = -1, int8_t ss = -1);` · [SPI.h, L64](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/SPI/src/SPI.h#L64)
- `void beginTransaction(SPISettings settings);` · [SPI.h, L76](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/SPI/src/SPI.h#L76)
- `void transfer(void *data, uint32_t size);` · [SPI.h, L78](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/SPI/src/SPI.h#L78)
- `uint8_t transfer(uint8_t data);` · [SPI.h, L79](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/SPI/src/SPI.h#L79)
- `void endTransaction(void);` · [SPI.h, L77](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/SPI/src/SPI.h#L77)
- `void end();` · [SPI.h, L65](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/SPI/src/SPI.h#L65)

<a id="ch13"></a>
## [Chương 13](../../docs/volume-1/chapters/13.md)

- `bool begin();` · [USB.h, L96](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/USB.h#L96)
- `bool begin();` · [USBHost.h, L57](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/USBHost.h#L57)
- `void task();` · [USBHost.h, L71](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/USBHost.h#L71)
- `void begin(unsigned long baud = 0);` · [USBHostSerial.h, L50](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/USB/src/USBHostSerial.h#L50)
- `void begin(unsigned long baud = 0);` · [USBCDC.h, L79](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/USBCDC.h#L79)
- `bool begin(uint32_t block_count, uint16_t block_size);` · [USBMSC.h, L41](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/USBMSC.h#L41)
- `void onRead(msc_read_cb cb);` · [USBMSC.h, L49](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/USBMSC.h#L49)
- `void onWrite(msc_write_cb cb);` · [USBMSC.h, L50](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/USBMSC.h#L50)

<a id="ch14"></a>
## [Chương 14](../../docs/volume-1/chapters/14.md)

- `bool rmtInit(int pin, rmt_ch_dir_t channel_direction, rmt_reserve_memsize_t memsize, uint32_t frequency_Hz);` · [esp32-hal-rmt.h, L82](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-rmt.h#L82)
- `bool rmtWrite(int pin, rmt_data_t *data, size_t num_rmt_symbols, uint32_t timeout_ms);` · [esp32-hal-rmt.h, L113](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-rmt.h#L113)
- `bool rmtRead(int pin, rmt_data_t *data, size_t *num_rmt_symbols, uint32_t timeout_ms);` · [esp32-hal-rmt.h, L179](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-rmt.h#L179)
- `bool rmtTransmitCompleted(int pin);` · [esp32-hal-rmt.h, L159](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-rmt.h#L159)
- `bool rmtDeinit(int pin);` · [esp32-hal-rmt.h, L238](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-rmt.h#L238)
- `esp_err_t pcnt_new_unit(const pcnt_unit_config_t *config, pcnt_unit_handle_t *ret_unit);` · [pulse_cnt.h, L114](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_driver_pcnt/include/driver/pulse_cnt.h#L114)
- `esp_err_t pcnt_new_channel(pcnt_unit_handle_t unit, const pcnt_chan_config_t *config, pcnt_channel_handle_t *ret_chan);` · [pulse_cnt.h, L373](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_driver_pcnt/include/driver/pulse_cnt.h#L373)
- `esp_err_t pcnt_channel_set_edge_action(pcnt_channel_handle_t chan, pcnt_channel_edge_action_t pos_act, pcnt_channel_edge_action_t neg_act);` · [pulse_cnt.h, L399](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_driver_pcnt/include/driver/pulse_cnt.h#L399)
- `esp_err_t pcnt_unit_start(pcnt_unit_handle_t unit);` · [pulse_cnt.h, L220](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_driver_pcnt/include/driver/pulse_cnt.h#L220)
- `esp_err_t pcnt_unit_get_count(pcnt_unit_handle_t unit, int *value);` · [pulse_cnt.h, L267](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_driver_pcnt/include/driver/pulse_cnt.h#L267)
- `esp_err_t mcpwm_comparator_set_compare_value(mcpwm_cmpr_handle_t cmpr, uint32_t cmp_ticks);` · [mcpwm_cmpr.h, L115](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_driver_mcpwm/include/driver/mcpwm_cmpr.h#L115)

<a id="ch15"></a>
## [Chương 15](../../docs/volume-1/chapters/15.md)

- `void setPins(int8_t bclk, int8_t ws, int8_t dout, int8_t din = -1, int8_t mclk = -1);` · [ESP_I2S.h, L57](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/ESP_I2S/src/ESP_I2S.h#L57)
- `bool begin(i2s_mode_t mode, uint32_t rate, i2s_data_bit_width_t bits_cfg, i2s_slot_mode_t ch, int8_t slot_mask = -1, i2s_role_t role = I2S_ROLE_MASTER);` · [ESP_I2S.h, L71](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/ESP_I2S/src/ESP_I2S.h#L71)
- `size_t readBytes(char *buffer, size_t size);` · [ESP_I2S.h, L77](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/ESP_I2S/src/ESP_I2S.h#L77)
- `size_t write(const void *buffer, size_t size);` · [ESP_I2S.h, L78](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/ESP_I2S/src/ESP_I2S.h#L78)
- `size_t write(const uint8_t *buffer, size_t size) override;` · [ESP_I2S.h, L79](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/ESP_I2S/src/ESP_I2S.h#L79)
- `size_t write(uint8_t d);` · [ESP_I2S.h, L96](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/ESP_I2S/src/ESP_I2S.h#L96)
- `bool end();` · [ESP_I2S.h, L75](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/ESP_I2S/src/ESP_I2S.h#L75)
- `esp_err_t twai_node_enable(twai_node_handle_t node);` · [esp_twai.h, L24](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_driver_twai/include/esp_twai.h#L24)
- `esp_err_t twai_node_transmit(twai_node_handle_t node, const twai_frame_t *frame, int timeout_ms);` · [esp_twai.h, L125](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_driver_twai/include/esp_twai.h#L125)
- `esp_err_t twai_new_node_onchip(const twai_onchip_node_config_t *node_config, twai_node_handle_t *node_ret);` · [esp_twai_onchip.h, L58](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_driver_twai/include/esp_twai_onchip.h#L58)
- `touch_value_t touchRead(uint8_t pin);` · [esp32-hal-touch.h, L60](https://github.com/espressif/arduino-esp32/blob/4.0.0/cores/esp32/esp32-hal-touch.h#L60)

<a id="ch16"></a>
## [Chương 16](../../docs/volume-1/chapters/16.md)

- `BaseType_t xTaskCreate( TaskFunction_t pxTaskCode, const char * const pcName, const configSTACK_DEPTH_TYPE usStackDepth, void * const pvParameters, UBaseType_t uxPriority, TaskHandle_t * const pxCreatedTask );` · [task.h, L370](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/task.h#L370)
- `void vTaskDelay( const TickType_t xTicksToDelay );` · [task.h, L833](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/task.h#L833)
- `BaseType_t xTaskDelayUntil( TickType_t * const pxPreviousWakeTime, const TickType_t xTimeIncrement );` · [task.h, L895](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/task.h#L895)
- `void vTaskDelete( TaskHandle_t xTaskToDelete );` · [task.h, L784](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/task.h#L784)
- `BaseType_t xTaskCreatePinnedToCore( TaskFunction_t pxTaskCode, const char * const pcName, const uint32_t ulStackDepth, void * const pvParameters, UBaseType_t uxPriority, TaskHandle_t * const pxCreatedTask, const BaseType_t xCoreID );` · [idf_additions.h, L63](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/esp_additions/include/freertos/idf_additions.h#L63)

<a id="ch17"></a>
## [Chương 17](../../docs/volume-1/chapters/17.md)

- `#define xSemaphoreCreateMutex()` · [semphr.h, L678](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/semphr.h#L678)
- `#define xSemaphoreTake( xSemaphore, xBlockTime )` · [semphr.h, L279](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/semphr.h#L279)
- `#define xSemaphoreGive( xSemaphore )` · [semphr.h, L428](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/semphr.h#L428)
- `#define vSemaphoreDelete( xSemaphore )` · [semphr.h, L1042](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/semphr.h#L1042)

<a id="ch18"></a>
## [Chương 18](../../docs/volume-1/chapters/18.md)

- `#define xQueueCreate( uxQueueLength, uxItemSize )` · [queue.h, L149](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/queue.h#L149)
- `#define xQueueSend( xQueue, pvItemToQueue, xTicksToWait )` · [queue.h, L469](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/queue.h#L469)
- `BaseType_t xQueueReceive( QueueHandle_t xQueue, void * const pvBuffer, TickType_t xTicksToWait );` · [queue.h, L825](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/queue.h#L825)
- `#define xQueueOverwrite( xQueue, pvItemToQueue )` · [queue.h, L545](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/queue.h#L545)
- `EventBits_t xEventGroupWaitBits( EventGroupHandle_t xEventGroup, const EventBits_t uxBitsToWaitFor, const BaseType_t xClearOnExit, const BaseType_t xWaitForAllBits, TickType_t xTicksToWait );` · [event_groups.h, L280](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/event_groups.h#L280)
- `size_t xStreamBufferSend( StreamBufferHandle_t xStreamBuffer, const void * pvTxData, size_t xDataLengthBytes, TickType_t xTicksToWait );` · [stream_buffer.h, L363](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/stream_buffer.h#L363)
- `size_t xStreamBufferReceive( StreamBufferHandle_t xStreamBuffer, void * pvRxData, size_t xBufferLengthBytes, TickType_t xTicksToWait );` · [stream_buffer.h, L535](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/stream_buffer.h#L535)

<a id="ch19"></a>
## [Chương 19](../../docs/volume-1/chapters/19.md)

- `void *heap_caps_malloc(size_t size, uint32_t caps);` · [esp_heap_caps.h, L103](https://github.com/espressif/esp-idf/blob/v6.1.1/components/heap/include/esp_heap_caps.h#L103)
- `void heap_caps_free( void *ptr);` · [esp_heap_caps.h, L115](https://github.com/espressif/esp-idf/blob/v6.1.1/components/heap/include/esp_heap_caps.h#L115)
- `size_t heap_caps_get_largest_free_block( uint32_t caps );` · [esp_heap_caps.h, L253](https://github.com/espressif/esp-idf/blob/v6.1.1/components/heap/include/esp_heap_caps.h#L253)
- `UBaseType_t uxTaskGetStackHighWaterMark( TaskHandle_t xTask );` · [task.h, L1512](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/task.h#L1512)

<a id="ch20"></a>
## [Chương 20](../../docs/volume-1/chapters/20.md)

- `bool begin(bool tryConnect = false);` · [WiFiSTA.h, L50](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiSTA.h#L50)
- `wl_status_t begin( const char *wpa2_ssid, wpa2_auth_method_t method, const char *wpa2_identity = NULL, const char *wpa2_username = NULL, const char *wpa2_password = NULL, const char *ca_pem = NULL, const char *client_crt = NULL, const char *client_key = NULL, int ttls_phase2_type = -1, int32_t channel = 0, const uint8_t *bssid = 0, bool tryConnect = true );` · [WiFiSTA.h, L133](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiSTA.h#L133)
- `wl_status_t begin( const String &wpa2_ssid, wpa2_auth_method_t method, const String &wpa2_identity = (const char *)NULL, const String &wpa2_username = (const char *)NULL, const String &wpa2_password = (const char *)NULL, const String &ca_pem = (const char *)NULL, const String &client_crt = (const char *)NULL, const String &client_key = (const char *)NULL, int ttls_phase2_type = -1, int32_t channel = 0, const uint8_t *bssid = 0, bool tryConnect = true );` · [WiFiSTA.h, L138](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiSTA.h#L138)
- `wl_status_t begin(const char *ssid, const char *passphrase = NULL, int32_t channel = 0, const uint8_t *bssid = NULL, bool tryConnect = true);` · [WiFiSTA.h, L150](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiSTA.h#L150)
- `wl_status_t begin();` · [WiFiSTA.h, L155](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiSTA.h#L155)
- `wl_status_t status();` · [WiFiSTA.h, L95](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiSTA.h#L95)
- `wl_status_t status();` · [WiFiSTA.h, L185](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiSTA.h#L185)
- `bool disconnect(bool eraseap = false, unsigned long timeout = 0);` · [WiFiSTA.h, L78](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiSTA.h#L78)
- `bool disconnect(bool wifioff = false, bool eraseap = false, unsigned long timeoutLength = 100);` · [WiFiSTA.h, L169](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiSTA.h#L169)
- `bool reconnect();` · [WiFiSTA.h, L79](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiSTA.h#L79)
- `bool reconnect();` · [WiFiSTA.h, L167](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiSTA.h#L167)
- `bool setAutoReconnect(bool autoReconnect);` · [WiFiSTA.h, L84](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiSTA.h#L84)
- `bool setAutoReconnect(bool autoReconnect);` · [WiFiSTA.h, L174](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiSTA.h#L174)
- `bool softAP( const char *ssid, const char *passphrase = NULL, int channel = 1, int ssid_hidden = 0, int max_connection = 4, bool ftm_responder = false, wifi_auth_mode_t auth_mode = WIFI_AP_DEFAULT_AUTH_MODE, wifi_cipher_type_t cipher = WIFI_AP_DEFAULT_CIPHER );` · [WiFiAP.h, L92](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiAP.h#L92)
- `bool softAP( const String &ssid, const String &passphrase = emptyString, int channel = 1, int ssid_hidden = 0, int max_connection = 4, bool ftm_responder = false, wifi_auth_mode_t auth_mode = WIFI_AP_DEFAULT_AUTH_MODE, wifi_cipher_type_t cipher = WIFI_AP_DEFAULT_CIPHER );` · [WiFiAP.h, L96](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiAP.h#L96)
- `bool softAPdisconnect(bool wifioff = false);` · [WiFiAP.h, L104](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiAP.h#L104)
- `IPAddress softAPIP();` · [WiFiAP.h, L111](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/WiFi/src/WiFiAP.h#L111)
- `network_event_handle_t onEvent(NetworkEventCb cbEvent, arduino_event_id_t event = ARDUINO_EVENT_MAX);` · [NetworkEvents.h, L168](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Network/src/NetworkEvents.h#L168)
- `network_event_handle_t onEvent(NetworkEventFuncCb cbEvent, arduino_event_id_t event = ARDUINO_EVENT_MAX);` · [NetworkEvents.h, L179](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Network/src/NetworkEvents.h#L179)
- `network_event_handle_t onEvent(NetworkEventSysCb cbEvent, arduino_event_id_t event = ARDUINO_EVENT_MAX);` · [NetworkEvents.h, L191](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Network/src/NetworkEvents.h#L191)

<a id="ch21"></a>
## [Chương 21](../../docs/volume-1/chapters/21.md)

- `BTStatus begin(const String &deviceName = "");` · [BLE.h, L91](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/BLE/src/BLE.h#L91)
- `BLEServer createServer();` · [BLE.h, L202](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/BLE/src/BLE.h#L202)
- `BLEAdvertising getAdvertising();` · [BLE.h, L216](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/BLE/src/BLE.h#L216)
- `BLEService createService(const BLEUUID &uuid, uint32_t numHandles = 15, uint8_t instId = 0);` · [BLEServer.h, L123](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/BLE/src/server/BLEServer.h#L123)
- `BTStatus start();` · [BLEServer.h, L159](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/BLE/src/server/BLEServer.h#L159)
- `BTStatus startAdvertising();` · [BLEServer.h, L218](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/BLE/src/server/BLEServer.h#L218)
- `BLECharacteristic createCharacteristic(const BLEUUID &uuid, BLEProperty properties, BLEPermission permissions);` · [BLEService.h, L78](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/BLE/src/gatt/BLEService.h#L78)
- `void addServiceUUID(const BLEUUID &uuid);` · [BLEAdvertising.h, L61](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/BLE/src/advertising/BLEAdvertising.h#L61)
- `BTStatus start(uint32_t durationMs = 0);` · [BLEAdvertising.h, L182](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/BLE/src/advertising/BLEAdvertising.h#L182)
- `BTStatus begin(const String &localName = "ESP32", bool isInitiator = false);` · [BluetoothSerial.h, L57](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/BluetoothSerial/src/BluetoothSerial.h#L57)

<a id="ch22"></a>
## [Chương 22](../../docs/volume-1/chapters/22.md)

- `int lwip_socket(int domain, int type, int protocol);` · [sockets.h, L615](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h#L615)
- `int lwip_bind(int s, const struct sockaddr *name, socklen_t namelen);` · [sockets.h, L596](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h#L596)
- `int lwip_listen(int s, int backlog);` · [sockets.h, L604](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h#L604)
- `int lwip_accept(int s, struct sockaddr *addr, socklen_t *addrlen);` · [sockets.h, L595](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h#L595)
- `int lwip_connect(int s, const struct sockaddr *name, socklen_t namelen);` · [sockets.h, L603](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h#L603)
- `ssize_t lwip_send(int s, const void *dataptr, size_t size, int flags);` · [sockets.h, L611](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h#L611)
- `ssize_t lwip_recv(int s, void *mem, size_t len, int flags);` · [sockets.h, L605](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h#L605)
- `ssize_t lwip_sendto(int s, const void *dataptr, size_t size, int flags, const struct sockaddr *to, socklen_t tolen);` · [sockets.h, L613](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h#L613)
- `ssize_t lwip_recvfrom(int s, void *mem, size_t len, int flags, struct sockaddr *from, socklen_t *fromlen);` · [sockets.h, L608](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h#L608)
- `int lwip_getsockopt (int s, int level, int optname, void *optval, socklen_t *optlen);` · [sockets.h, L600](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h#L600)
- `int lwip_setsockopt (int s, int level, int optname, const void *optval, socklen_t optlen);` · [sockets.h, L601](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h#L601)
- `int lwip_shutdown(int s, int how);` · [sockets.h, L597](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h#L597)
- `int lwip_close(int s);` · [sockets.h, L602](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h#L602)
- `int lwip_getaddrinfo(const char *nodename, const char *servname, const struct addrinfo *hints, struct addrinfo **res);` · [netdb.h, L126](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/netdb.h#L126)
- `void lwip_freeaddrinfo(struct addrinfo *ai);` · [netdb.h, L125](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/netdb.h#L125)

<a id="ch23"></a>
## [Chương 23](../../docs/volume-1/chapters/23.md)

- `int lwip_fcntl(int s, int cmd, int val);` · [sockets.h, L626](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h#L626)
- `int lwip_select(int maxfdp1, fd_set *readset, fd_set *writeset, fd_set *exceptset, struct timeval *timeout);` · [sockets.h, L619](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h#L619)
- `int lwip_poll(struct pollfd *fds, nfds_t nfds, int timeout);` · [sockets.h, L623](https://github.com/espressif/esp-lwip/blob/c6f2f878e7b0f86033214b85547d579be43351e3/src/include/lwip/sockets.h#L623)

<a id="ch25"></a>
## [Chương 25](../../docs/volume-1/chapters/25.md)

- `bool begin(const char *name, bool readOnly = false, const char *partition_label = NULL);` · [Preferences.h, L44](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Preferences/src/Preferences.h#L44)
- `size_t putUInt(const char *key, uint32_t value);` · [Preferences.h, L55](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Preferences/src/Preferences.h#L55)
- `uint32_t getUInt(const char *key, uint32_t defaultValue = 0);` · [Preferences.h, L75](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Preferences/src/Preferences.h#L75)
- `void end();` · [Preferences.h, L45](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/Preferences/src/Preferences.h#L45)
- `bool begin(bool formatOnFail = false, const char *basePath = "/littlefs", uint8_t maxOpenFiles = 10, const char *partitionLabel = "spiffs");` · [LittleFS.h, L29](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/LittleFS/src/LittleFS.h#L29)
- `void end();` · [LittleFS.h, L33](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/LittleFS/src/LittleFS.h#L33)
- `bool begin( uint8_t ssPin = SS, SPIClass &spi = SPI, uint32_t frequency = 4000000, const char *mountpoint = "/sd", uint8_t max_files = 5, bool format_if_empty = false );` · [SD.h, L30](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/SD/src/SD.h#L30)
- `bool begin( const char *mountpoint = "/sdcard", bool mode1bit = false, bool format_if_mount_failed = false, int sdmmc_frequency = BOARD_MAX_SDMMC_FREQ, uint8_t maxOpenFiles = 5 );` · [SD_MMC.h, L69](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/SD_MMC/src/SD_MMC.h#L69)
- `File open(const char *path, const char *mode = FILE_READ, const bool create = false);` · [FS.h, L91](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/FS/src/FS.h#L91)
- `File open(const String &path, const char *mode = FILE_READ, const bool create = false);` · [FS.h, L92](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/FS/src/FS.h#L92)
- `void close();` · [FS.h, L70](https://github.com/espressif/arduino-esp32/blob/4.0.0/libraries/FS/src/FS.h#L70)

<a id="ch26"></a>
## [Chương 26](../../docs/volume-1/chapters/26.md)

- `esp_err_t esp_sleep_enable_timer_wakeup(uint64_t time_in_us);` · [esp_sleep.h, L216](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_hw_support/include/esp_sleep.h#L216)
- `esp_err_t esp_light_sleep_start(void);` · [esp_sleep.h, L706](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_hw_support/include/esp_sleep.h#L706)
- `void esp_deep_sleep_start(void) __attribute__((__noreturn__));` · [esp_sleep.h, L692](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_hw_support/include/esp_sleep.h#L692)
- `esp_sleep_wakeup_cause_t esp_sleep_get_wakeup_cause(void) __attribute__((deprecated("use esp_sleep_get_wakeup_causes instead")));` · [esp_sleep.h, L777](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_hw_support/include/esp_sleep.h#L777)

<a id="ch27"></a>
## [Chương 27](../../docs/volume-1/chapters/27.md)

- `esp_err_t esp_task_wdt_add(TaskHandle_t task_handle);` · [esp_task_wdt.h, L90](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_system/include/esp_task_wdt.h#L90)
- `esp_err_t esp_task_wdt_reset(void);` · [esp_task_wdt.h, L118](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_system/include/esp_task_wdt.h#L118)
- `esp_err_t esp_task_wdt_status(TaskHandle_t task_handle);` · [esp_task_wdt.h, L170](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_system/include/esp_task_wdt.h#L170)
- `int64_t esp_timer_get_time(void);` · [esp_timer.h, L325](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_timer/include/esp_timer.h#L325)

<a id="ch28"></a>
## [Chương 28](../../docs/volume-1/chapters/28.md)

- `BaseType_t xQueuePeek( QueueHandle_t xQueue, void * const pvBuffer, TickType_t xTicksToWait );` · [queue.h, L713](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/queue.h#L713)
- `#define xQueueOverwrite( xQueue, pvItemToQueue )` · [queue.h, L545](https://github.com/espressif/esp-idf/blob/v6.1.1/components/freertos/FreeRTOS-Kernel/include/freertos/queue.h#L545)
