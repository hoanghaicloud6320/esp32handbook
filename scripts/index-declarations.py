"""Build a navigation index of actual declarations from the tagged source cache."""
from pathlib import Path
import json
import re

root = Path(__file__).resolve().parents[1]
evidence = json.loads((root / "references/source-evidence.json").read_text(encoding="utf-8"))
by_path = {r["source"]: r for r in evidence}
groups = {
"02": {"Esp.h":"getChipModel getChipCores getCpuFreqMHz getFlashChipSize getFreePsram getHeapSize getMaxAllocHeap"},
"05": {"esp32-hal.h":"delay millis"},
"06": {"esp32-hal-gpio.h":"pinMode digitalRead digitalWrite"},
"07": {"esp32-hal-adc.h":"analogRead analogReadMilliVolts analogReadResolution analogSetPinAttenuation", "esp32-hal-ledc.h":"ledcAttach ledcWrite ledcDetach", "esp32-hal-dac.h":"dacWrite dacDisable"},
"08": {"esp32-hal.h":"micros millis delay delayMicroseconds","esp32-hal-timer.h":"timerBegin timerAttachInterrupt timerAlarm timerEnd"},
"09": {"esp32-hal-gpio.h":"attachInterruptArg detachInterrupt","task.h":"ulTaskNotifyTake vTaskNotifyGiveFromISR"},
"10": {"HardwareSerial.h":"begin end available read write setRxBufferSize readBytes"},
"11": {"Wire.h":"begin beginTransmission write endTransmission requestFrom setTimeOut end"},
"12": {"SPI.h":"begin beginTransaction transfer endTransaction end"},
"13": {"USB.h":"begin","USBHost.h":"begin task","USBHostSerial.h":"begin","USBCDC.h":"begin","USBMSC.h":"begin onRead onWrite"},
"14": {"esp32-hal-rmt.h":"rmtInit rmtWrite rmtRead rmtTransmitCompleted rmtDeinit","pulse_cnt.h":"pcnt_new_unit pcnt_new_channel pcnt_channel_set_edge_action pcnt_unit_start pcnt_unit_get_count","mcpwm_cmpr.h":"mcpwm_comparator_set_compare_value"},
"15": {"ESP_I2S.h":"setPins begin readBytes write end","esp_twai.h":"twai_node_enable twai_node_transmit","esp_twai_onchip.h":"twai_new_node_onchip","esp32-hal-touch.h":"touchRead"},
"16": {"task.h":"xTaskCreate vTaskDelay xTaskDelayUntil vTaskDelete","idf_additions.h":"xTaskCreatePinnedToCore"},
"17": {"semphr.h":"xSemaphoreCreateMutex xSemaphoreTake xSemaphoreGive vSemaphoreDelete"},
"18": {"queue.h":"xQueueCreate xQueueSend xQueueReceive xQueueOverwrite","event_groups.h":"xEventGroupWaitBits","stream_buffer.h":"xStreamBufferSend xStreamBufferReceive"},
"19": {"esp_heap_caps.h":"heap_caps_malloc heap_caps_free heap_caps_get_largest_free_block","task.h":"uxTaskGetStackHighWaterMark"},
"20": {"WiFiSTA.h":"begin status disconnect reconnect setAutoReconnect","WiFiAP.h":"softAP softAPdisconnect softAPIP","NetworkEvents.h":"onEvent"},
"21": {"BLE.h":"begin createServer getAdvertising","BLEServer.h":"createService start startAdvertising","BLEService.h":"createCharacteristic","BLEAdvertising.h":"addServiceUUID start","BluetoothSerial.h":"begin"},
"22": {"sockets.h":"lwip_socket lwip_bind lwip_listen lwip_accept lwip_connect lwip_send lwip_recv lwip_sendto lwip_recvfrom lwip_getsockopt lwip_setsockopt lwip_shutdown lwip_close","netdb.h":"lwip_getaddrinfo lwip_freeaddrinfo"},
"23": {"sockets.h":"lwip_fcntl lwip_select lwip_poll"},
"25": {"Preferences.h":"begin putUInt getUInt end","LittleFS.h":"begin end","SD.h":"begin","SD_MMC.h":"begin","FS.h":"open close"},
"26": {"esp_sleep.h":"esp_sleep_enable_timer_wakeup esp_light_sleep_start esp_deep_sleep_start esp_sleep_get_wakeup_cause"},
"27": {"esp_task_wdt.h":"esp_task_wdt_add esp_task_wdt_reset esp_task_wdt_status","esp_timer.h":"esp_timer_get_time"},
"28": {"queue.h":"xQueuePeek xQueueOverwrite"},
}

def lookup(header):
    return next(r for k,r in by_path.items() if k.endswith("/"+header))

def declarations(r, symbol):
    raw = (root / r["cache"]).read_text(encoding="utf-8")
    # Keep physical line numbers while removing comments and example blocks in comments.
    clean = re.sub(r"/\*.*?\*/", lambda m: "\n"*m.group().count("\n"), raw, flags=re.S)
    lines = re.sub(r"//[^\n]*", "", clean).splitlines()
    hits = []
    for i,line in enumerate(lines):
        s = line.strip()
        macro = re.match(r"#\s*define\s+"+symbol+r"\s*\(", s)
        if macro:
            hits.append((i+1, re.sub(r"\).*", ")", s, count=1)))
            continue
        m = re.search(r"\b"+symbol+r"\s*\(", s)
        if not m or not re.match(r"^(?:virtual |static |inline |const |unsigned |bool\b|void\b|int\b|size_t\b|ssize_t\b|long\b|u?int\d+_t\b|\w+(?:_t|Class|Handle|Type_t|Status|Server|Service|Characteristic|Advertising|Address|File)\b|File\b|IPAddress\b|BTStatus\b|BLE\w+\b|__attribute__|char\b)", s): continue
        value = " ".join(t.strip() for t in lines[i:i+12])
        pos = min((p for p in (value.find(";"),value.find("{")) if p>=0), default=-1)
        if pos < 0: continue
        sig = " ".join(value[:pos].split()).removesuffix(" PRIVILEGED_FUNCTION")
        if ")" in sig: hits.append((i+1, sig+";"))
    return list(dict.fromkeys(hits))

out = ["# Khai báo trong baseline", "", "Tra theo chương. Mỗi liên kết đi tới dòng khai báo của tag/commit đã kiểm tra ngày 2026-12-09. Macro hiển thị phần tham số; overload và feature guard xem tại header. Với sockets, tên nội bộ lwip_* giúp tìm implementation; các ví dụ dùng tên BSD qua VFS. Hợp đồng hoạt động, lỗi, đơn vị và thứ tự khởi tạo được giải thích trong chương tương ứng.", ""]
missing = []
for ch,headers in groups.items():
    out.extend([f'<a id="ch{ch}"></a>', f'## [Chương {ch}](../../docs/volume-1/chapters/{ch}.md)', ""])
    for header, symbols in headers.items():
        r = lookup(header)
        url = r["url"].replace("https://raw.githubusercontent.com/","https://github.com/")
        parts = url.split("/")
        parts.insert(5,"blob")
        link = "/".join(parts)
        for sym in symbols.split():
            hits = declarations(r,sym)
            if not hits: missing.append((ch,header,sym))
            for line, signature in hits:
                out.append(f'- `{signature}` · [{header}, L{line}]({link}#L{line})')
    out.append("")
path = root / "references/api/declarations.md"
path.parent.mkdir(exist_ok=True)
path.write_text("\n".join(out).rstrip()+"\n", encoding="utf-8")
print("Unmatched:", missing)
