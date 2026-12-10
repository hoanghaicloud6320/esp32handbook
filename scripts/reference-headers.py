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

Chọn hình theo mẫu PCB. Với hai SuperMini, đặt mặt có vỏ kim loại của USB-C hướng về phía bạn và miệng cổng hướng lên. Ba chân nguồn ở góc trên bên phải là mốc nhận dạng thứ hai. Hình mặt hàn S3 có hướng nhìn riêng. Bốn profile vẫn ở mức PROVISIONAL đối với board thực tế của người đọc.

| Board đích | Bằng chứng vật lý hiện có | Bảng tham chiếu |
|---|---|---|
| A · D0WD-V3 | Chưa có module/revision thực | DevKitC V4 với WROOM-32E |
| B · S3 N16R8 | Cấu hình bộ nhớ có điều kiện theo mã module | DevKitC-1 v1.1, loại trừ chân bộ nhớ Octal |
| C · S3 N4R2 SuperMini | Mẫu Nologo ESP32-S3FH4R2, mỗi cạnh 9 chân | [Mặt USB-C](../assets/s3-supermini.svg) · [20 pad GPIO mặt hàn](../assets/s3-supermini-back.svg) |
| D · C3 SuperMini | Mẫu Nologo ESP32-C3FN4, mỗi cạnh 8 chân | [Mặt USB-C](../assets/c3-supermini.svg) |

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
mini_boards = [
    ("s3-supermini", "ESP32-S3 SuperMini", "ESP32-S3FH4R2",
     ["TX", "RX", "1", "2", "3", "4", "5", "6", "7"],
     ["5V", "GND", "3V3", "13", "12", "11", "10", "9", "8"],
     {"TX":"GPIO43 · UART0 TX", "RX":"GPIO44 · UART0 RX", "3":"GPIO3 · strap",
      "8":"GPIO8 · SDA", "9":"GPIO9 · SCL", "10":"GPIO10 · SS", "11":"GPIO11 · MOSI",
      "12":"GPIO12 · SCK", "13":"GPIO13 · MISO"},
     "https://www.nologo.tech/en/product/esp32/esp32s3supermini/esp32S3SuperMini.html",
     "https://projedefteri.com/en/blog/esp32-s3-supermini-pinout-guide/"),
    ("c3-supermini", "ESP32-C3 SuperMini", "ESP32-C3FN4",
     ["5", "6", "7", "8", "9", "10", "20", "21"],
     ["5V", "G", "3.3", "4", "3", "2", "1", "0"],
     {"2":"GPIO2 · strap", "4":"GPIO4 · SCK", "5":"GPIO5 · MISO", "6":"GPIO6 · MOSI",
      "7":"GPIO7 · SS", "8":"GPIO8 · SDA / LED / strap", "9":"GPIO9 · SCL / BOOT",
      "20":"GPIO20 · UART0 RX", "21":"GPIO21 · UART0 TX"},
     "https://www.nologo.tech/en/product/esp32/esp32c3SuperMini/esp32C3SuperMini.html",
     "https://github.com/sigmdel/supermini_esp32c3_sketches/blob/213f383cbd7939d213e90e85b6332e887be8afba/images/pinout_top_big.png"),
]

def caption(x, y, value, size=16, anchor="middle", color="#173d38", weight=400):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(value)}</text>'

rails = {"5V":"5 V", "G":"GND", "GND":"GND", "3.3":"3,3 V", "3V3":"3,3 V"}
for slug, name, chip, left, right, roles, guide, layout in mini_boards:
    h = 227 + 34 * len(left)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 830 {h}" width="830" height="{h}" role="img"><title>{name} — mặt USB-C</title><rect width="100%" height="100%" fill="#f6faf8"/><g font-family="Segoe UI, Arial, sans-serif">',
           caption(415, 39, name, 28, weight=650), caption(415, 67, "Mặt có cổng USB-C · miệng cổng hướng lên"),
           f'<rect x="293" y="113" width="244" height="{h-175}" rx="14" fill="#163d39"/>',
           '<rect x="372" y="91" width="86" height="46" rx="9" fill="#d2dce0" stroke="#4d6568"/>',
           caption(415,120,"USB-C",15),caption(415,255,chip,12,color="#cfe1dd")]
    out.append(f'## {name} · Nologo\n\n![Mặt USB-C và hai hàng chân của {name}](../assets/{slug}.svg)\n\n| Hàng tính từ USB-C | Nhãn bên trái | Tín hiệu | Nhãn bên phải | Tín hiệu |\n|---|---|---|---|---|')
    for i,(a,b) in enumerate(zip(left,right,strict=True)):
        details = []
        for side,label in enumerate((a,b)):
            role = rails.get(label) or roles.get(label, "GPIO"+label)
            details.append(role)
            y = 166 + 34*i
            x, edge, align, tx = (304,277,"end",266) if side==0 else (526,553,"start",564)
            color = "#f3b781" if label in rails else "#acdcd1"
            svg.extend([f'<path d="M{x} {y} H{edge}" stroke="#66847e" stroke-width="2"/>',
                        f'<circle cx="{x}" cy="{y}" r="6" fill="{color}"/>',
                        caption(326 if side==0 else 504,y+5,label,15,"start" if side==0 else "end","#fff",600),
                        caption(tx,y+5,role,16,align)])
        out.append(f'| {i+1} | {a} | {details[0]} | {b} | {details[1]} |')
    svg += [caption(415,h-24,"SDA/SCL, SPI và UART theo variant Arduino của profile.",14),'</g></svg>']
    (assets/f"{slug}.svg").write_text("".join(svg)+"\n",encoding="utf-8")
    if slug=="s3-supermini":
        out.append('\nGPIO48 nối LED theo Nologo. Hình kế tiếp dành cho các pad hàn trực tiếp trên PCB S3FH4R2. Lật board quanh trục dọc, giữ mép USB-C phía trên. GPIO33–37 có ràng buộc bộ nhớ khác trên bản Octal như N16R8.\n\n![Các pad hàn mặt sau S3FH4R2](../assets/s3-supermini-back.svg)')
    else:
        out.append('\nLED xanh nối GPIO8 và nút BOOT dùng GPIO9 trên mẫu này. Nếu thấy cụm 5V/GND/3V3 ở bên trái khi mép USB ở trên, hãy kiểm tra xem bạn có đang nhìn mặt hàn hay không.')
    out.append(f'\nĐối chiếu ngày 2026-12-10. [Trang sản phẩm Nologo]({guide}) · [Hình đối chiếu vị trí chân]({layout}).\n')

back = ['<svg xmlns="http://www.w3.org/2000/svg" width="600" height="448" viewBox="0 0 600 448" role="img"><title>ESP32-S3 SuperMini — mặt hàn</title><rect width="600" height="448" fill="#f6faf8"/><g font-family="Segoe UI, Arial, sans-serif">',
        caption(300,39,"ESP32-S3 SuperMini · mặt hàn",26,weight=650),
        caption(300,67,"Mép USB-C ở trên · số ghi trên pad là GPIO"),
        '<rect x="138" y="101" width="324" height="320" rx="14" fill="#163d39"/>',
        caption(300,128,"↑ USB-C",16,color="#fff")]
for x,label in ((260,"B+"),(340,"B−")):
    back.append(caption(x,155,label,14,color="#efc89e"))
for x,pins in [(193,[34,33,21,18,17,16,15,14]),(281,[38,37,36,35]),(407,[48,47,46,45,42,41,40,39])]:
    for i,pin in enumerate(pins):
        y=185+30*i
        back.append(f'<rect x="{x-17}" y="{y-13}" width="34" height="22" rx="4" fill="#edcd83"/>')
        back.append(caption(x,y+3,str(pin),14,weight=600))
(assets/"s3-supermini-back.svg").write_text("".join(back)+"</g></svg>\n",encoding="utf-8")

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
    photo = re.search(r'<img[^>]*src="(\.\./_images/[^"]+(?:annotated-photo|functional-overview)\.png)"', html)
    if photo:
        from urllib.parse import urljoin
        out.append(f'\n[Ảnh mặt linh kiện có chú thích của Espressif]({urljoin(page["url"], photo[1])})')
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
