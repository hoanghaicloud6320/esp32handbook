"""Render connector maps from the three manufacturer's header tables."""
from pathlib import Path
from html import unescape, escape
import json
import re

root = Path(__file__).resolve().parents[1]
book = root / "docs/volume-1"
assets = book / "assets"
assets.mkdir(exist_ok=True)
evidence = json.loads((root / "references/source-evidence.json").read_text())
pages = [r for r in evidence if "docs.espressif.com/projects/esp-dev-kits" in r["source"]]
titles = ["ESP32-DevKitC V4", "ESP32-S3-DevKitC-1 v1.1", "ESP32-C3-DevKitM-1"]
intro = """# B · Chân vật lý và giới hạn sử dụng

**PROVISIONAL cho A–D.** Ba sơ đồ đánh số theo connector của kit Espressif cụ thể. Đối chiếu bản vẽ mặt trước của hãng trước khi xác định chiều. Hai board S3 dùng chung bảng chức năng SoC; kích thước, số chân, nhãn, vị trí LED và dây USB của SuperMini vẫn UNVERIFIED. Không dùng header kit lớn để xác định chân theo vị trí trên board nhỏ.

| Board đích | Bằng chứng vật lý hiện có | Bảng tham chiếu |
|---|---|---|
| A · D0WD-V3 | Chưa có module/revision thực | DevKitC V4 với WROOM-32E |
| B · S3 N16R8 | Cấu hình bộ nhớ có điều kiện theo mã module | DevKitC-1 v1.1, loại trừ chân bộ nhớ Octal |
| C · S3 N4R2 SuperMini | Chưa có thứ tự hai hàng chân | Chỉ tra GPIO của S3 theo số; không dùng vị trí J1/J3 |
| D · C3 SuperMini | Chưa có revision hoặc đường USB xác nhận | Chỉ tra GPIO của C3 theo số; không dùng vị trí J1/J3 |

## Hướng, pull, PWM, ngắt và wake

GPIO input có thể làm nguồn ngắt; pad output hợp lệ có thể nối LEDC qua matrix nếu channel còn trống. Trên Classic, GPIO34–39 chỉ vào và không có pull nội. GPIO đã có mạch kéo ngoài hoặc tải onboard cần đánh giá ngay cả khi phần mềm chưa cấu hình. Chân nguồn, EN/RST và GND không có khả năng GPIO. EN tích cực cao; kéo thấp reset chip. Các tín hiệu I2C/SPI/UART mặc định được liệt kê trong từng [profile](../../../reports/compatibility-matrix.md); USB D+/D− của PHY tích hợp là cố định.

| Họ | Thường có thể chọn sau khi xác nhận net | Cần thận trọng | Dành cho bộ nhớ / không đưa ra |
|---|---|---|---|
| A | GPIO18,19,21–23,25–27,32,33 khi bus/analog tương ứng chưa dùng | Strap 0,2,5,12,15; UART0 1/3; JTAG 12–15; GPIO34–39 chỉ vào | 6–11 flash; 16/17 tùy module PSRAM; chỉ dùng chân thực xuất hiện trên PCB |
| B/C | 4–7,15–18 nếu net trống | Strap 0,3,45,46; USB D−19/D+20; JTAG 39–42; UART0 43/44; GPIO38 hoặc 48 có thể nối RGB | Giữ 26–32 cho bộ nhớ; tránh thêm 33–37 với Octal; không suy chân header từ tên S3 |
| D | 0,1,3,10 sau khi so PCB | Strap 2,8,9; USB D−18/D+19; JTAG 4–7; UART0 20/21; 11 có vai trò VDD_SPI tùy cấu hình | 12–17 dùng bus flash theo thiết kế; xem module trước khi định dùng |

RTC GPIO trong bảng chỉ ra miền low-power. Wake còn phụ thuộc nguồn wake, mode ngủ và mức kích. Classic dùng tập RTC IO cho EXT0/EXT1; S3 có RTC IO 0–21; C3 dùng GPIO deep-sleep wake được hỗ trợ trên GPIO0–5. Chân đã bị board kéo mức vẫn có thể đánh thức tức thì. Xem [chương 26](../chapters/26.md). Các cột ADC/DAC/touch rỗng (—) nghĩa là không có ánh xạ trong bảng connector đang trích; tra datasheet nếu cần chức năng khác.

"""
def clean(s):
    return " ".join(unescape(re.sub("<[^>]+>", "", s)).split())

out = [intro]
for page, title in zip(pages, titles, strict=True):
    html = (root / page["cache"]).read_text(encoding="utf-8")
    groups = []
    for header, body in re.findall(r'<section id="(j\d+)">(.*?)</section>', html, re.S):
        records = []
        for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", body, re.S):
            cols = [clean(s) for s in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
            if len(cols) == 4:
                pos, label, typ, func = cols
                signals = re.findall(r'(?<![A-Z_])(?:GPIO\d+|RTC_GPIO\d+|ADC[12]_CH\d+|DAC_?\d+|TOUCH\d+|U\d+(?:TXD|RXD)|MT(?:CK|DO|DI|MS)|USB_D[+-]|USB_[A-Z_]+)(?![A-Z0-9])',func)
                records.append((pos, label, typ, ", ".join(dict.fromkeys(signals)) or "—"))
        if records:
            groups.append((header.upper(),records))
    assert len(groups) == 2 and all(len(r)>10 for _,r in groups), title
    slug = page["url"].split("/")[7]
    filename = slug + ".svg"
    h = 95 + max(len(rows) for _,rows in groups)*21
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="{h}" viewBox="0 0 640 {h}" role="img"><title>{title} — thứ tự connector tham chiếu</title><rect width="100%" height="100%" fill="#f3f7f6"/><g font-family="monospace" fill="#183d38"><text x="20" y="27" font-size="18">{title}</text>']
    out.append(f'## {title}\n\n![Thứ tự chân theo số connector](../assets/{filename})\n\n| Vị trí | Nhãn trên kit | Loại theo hãng | GPIO / chức năng cố định hoặc mặc định |\n|---|---|---|---|')
    for j,(header,rows) in enumerate(groups):
        x = 30 + j*310
        svg.append(f'<text x="{x}" y="56" font-size="16">{header}</text>')
        for i,(pos,label,typ,signals) in enumerate(rows):
            y = 80+i*21
            svg.append(f'<circle cx="{x+5}" cy="{y-4}" r="4" fill="#317568"/><text x="{x+19}" y="{y}" font-size="14">{escape(pos)} · {escape(label)}</text>')
            out.append(f'| {header}.{pos} | {label} | {typ} | {signals} |')
    (assets / filename).write_text("".join(svg)+"</g></svg>\n",encoding="utf-8")
    out.append(f'\nNguồn phần cứng theo đúng kit và revision, bảng Header Block. [Hướng dẫn của Espressif]({page["url"]})\n')
path = book / "appendices/B.md"
path.parent.mkdir(exist_ok=True)
path.write_text("\n".join(out).rstrip()+"\n", encoding="utf-8")
# SoC rows supplement reference headers, including pads absent from the kits.
for mcu in ("esp32", "esp32s3", "esp32c3"):
    target = f"docs/en/api-reference/peripherals/gpio/{mcu}.inc"
    source = (root / ".audit/idf" / target).read_text(encoding="utf-8")
    variant = (root / f".audit/arduino/variants/{mcu}/pins_arduino.h").read_text(encoding="utf-8")
    aliases = {}
    for name, pin in re.findall(r"static const uint8_t (T\d+|DAC\d+|TX|RX|SDA|SCL|SS|SCK|MISO|MOSI) = (\d+);", variant):
        aliases.setdefault(pin, []).append(name)
    out.extend([f"## {mcu.upper()} · Các GPIO trên chip", "", "Các chân số có input/interrupt; GPIO có output có thể dùng PWM nếu còn tài nguyên. Cột pull nói về phần cứng pad; khả năng sử dụng thực tế còn phụ thuộc strap và linh kiện trên PCB. RTC/wake cần kiểm tra mode ở chương 26. Dấu — biểu thị không có mục tương ứng trong nguồn.", "", "| GPIO | Hướng | Pull nội | ADC / DAC | RTC | Alias variant (T = touch) | Ghi chú chip |", "|---|---|---|---|---|---|---|"])
    count = 0
    for match in re.finditer(r"^    \* - GPIO(\d+)\s*\n((?:      -[^\n]*(?:\n|$))+)", source, re.M):
        pin, cells = match.groups()
        cells = [v[7:].strip() for v in cells.splitlines()]
        analog = cells[0] or "—"
        rtc = cells[1] if len(cells)>2 else ("LP/RTC" if "RTC" in cells[-1] else "")
        notes = cells[-1].replace("|","/") or "—"
        names = aliases.get(pin, [])
        if mcu=="esp32" and pin in ("25","26"):
            analog = analog.replace("DAC0", "DAC index 0").replace("DAC1", "DAC index 1")
        inp = mcu=="esp32" and int(pin)>=34
        out.append(f'| {pin} | {"I" if inp else "I/O"} | {"—" if inp else "PU/PD"} | {analog} | {rtc or "—"} | {", ".join(names) or "—"} | {notes} |')
        count += 1
    assert count == {"esp32":34,"esp32s3":45,"esp32c3":22}[mcu], (mcu,count)
    out.append(f"\n[Bảng GPIO trong IDF v6.1.1](https://github.com/espressif/esp-idf/blob/v6.1.1/{target}) · [Alias của variant](https://github.com/espressif/arduino-esp32/blob/4.0.0/variants/{mcu}/pins_arduino.h)\n")
path.write_text("\n".join(out).rstrip()+"\n", encoding="utf-8")
