"""Resolve print-only additions from explicitly declared canonical files."""
import configparser
import hashlib
import re
from pathlib import Path

from bs4 import BeautifulSoup
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name


def anchor(source):
    return "reader-" + re.sub(r"[^a-zA-Z0-9-]", "-", source)


def fragment(entry, root, markdown):
    path = root / entry["source"]
    source = path.read_text(encoding="utf-8-sig")
    kind = entry["kind"]
    if kind == "listing":
        lexer = get_lexer_by_name("ini" if path.suffix == ".ini" else "cpp",
                                  stripnl=False, ensurenl=False)
        markup = "<pre><code>" + highlight(source, lexer, HtmlFormatter(nowrap=True)) + "</code></pre>"
        doc = BeautifulSoup(markup, "html.parser")
        if doc.pre.get_text() != source:
            raise ValueError(f"Printed listing differs from {path}")
    else:
        source = re.sub(r'^<a id="ch\d+"></a>\s*$', "", source, flags=re.M)
        doc = BeautifulSoup(markdown.render(source), "html.parser")
        title = doc.find(["h1", "h2"])
        if not title:
            raise ValueError(f"Missing heading: {path}")
        title.decompose()
        for h in doc.select("h2,h3"):
            if kind == "declarations":
                chapter = re.fullmatch(r"Chương (\d+)", h.get_text())
                if not chapter:
                    raise ValueError(f"Unknown declaration group: {h}")
                h["id"] = anchor(entry["source"]) + "-ch" + chapter[1]
            h.name = "h3"
        if kind == "declarations":
            for listing in doc.select("ul"):
                listing.name = "div"
                listing["class"] = "declarations"
                for item in listing.select("li"):
                    item.name = "p"
        if kind == "lab-guide":
            # Replace the authoring-side project copier with the printed setup workflow.
            helper = doc.find("p", string=lambda s: s and "Từ gốc repo" in s)
            if helper is None:
                helper = next(p for p in doc.select("p") if "Từ gốc repo" in p.get_text())
            commands = helper.find_next_sibling("pre")
            if "prepare-example.py" not in commands.get_text():
                raise ValueError("Review updated example preparation instructions")
            commands.decompose()
            helper.clear()
            helper.append("Tạo project theo chương 00. Mỗi bài dùng một src/main.cpp và cấu hình chân khi được yêu cầu.")
        if kind == "source-guide":
            evidence = doc.select_one('a[href="source-evidence.json"]')
            if not evidence or "fetch-sources.py" not in evidence.parent.get_text():
                raise ValueError("Review source catalog provenance paragraph")
            evidence.parent.decompose()
        evidence = doc.select_one('a[href="references/source-evidence.json"]')
        if evidence:
            evidence.replace_with("Bằng chứng biên soạn gồm URL và SHA-256 của bản nguồn.")
    if kind == "listing" and path.suffix == ".cpp" and path.parent.name == "volume-1":
        instructions = doc.new_tag("p")
        link = doc.new_tag("a", href="README.md")
        link.string = "Đấu nối và kết quả mong đợi"
        instructions.append(link)
        if '"lab_config.h"' in source:
            instructions.append(" · ")
            header = doc.new_tag("a", href="lab_config.h")
            header.string = "Điền include/lab_config.h"
            instructions.append(header)
        doc.insert(0, instructions)
    title = doc.new_tag("h2", id=anchor(entry["source"]))
    title.string = entry["title"]
    doc.insert(0, title)
    return doc


def validate_inputs(entries, root):
    files = {e["source"] for group in entries.values() for e in group}
    listings = {e["source"] for group in entries.values() for e in group if e["kind"] == "listing"}
    if len(files) != sum(map(len, entries.values())):
        raise ValueError("Each reader dependency must be printed once")
    configs = [root / f for f in listings if f.endswith("platformio.ini")]
    if len(configs) != 1:
        raise ValueError("Expected one printed PlatformIO configuration")
    ini = configparser.ConfigParser(interpolation=None)
    ini.read(configs[0], encoding="utf-8")
    profiles = {Path(f).parent.name for f in files if f.startswith("board-profiles/")}
    environments = {s[4:] for s in ini if s.startswith("env:")}
    if not profiles or environments != profiles or ini["platformio"]["default_envs"] not in profiles:
        raise ValueError("Board profiles and printed PlatformIO environments differ")
    for env in environments:
        for key in ("platform", "framework", "platform_packages", "monitor_speed", "board_build.partitions"):
            if not ini["env"].get(key):
                raise ValueError(f"{env}: missing shared {key}")
        for key in ("board", "build_flags"):
            if not ini["env:"+env].get(key):
                raise ValueError(f"{env}: missing {key}")
    sdk_headers = set("""Arduino.h BLE.h cerrno cstddef cstdint cstring driver/pulse_cnt.h
        esp_arduino_version.h ESP_I2S.h esp_sleep.h esp_system.h esp32-hal-rmt.h fcntl.h
        freertos/FreeRTOS.h freertos/queue.h freertos/task.h lwip/netdb.h lwip/sockets.h
        Preferences.h soc/soc_caps.h SPI.h unistd.h USB.h USBCDC.h WiFi.h Wire.h""".split())
    printed_headers = {Path(f).name for f in listings if f.endswith(".h")}
    config_header = next(root / f for f in listings if Path(f).name == "lab_config.h")
    macros = set(re.findall(r"#define\s+(LAB_\w+)", config_header.read_text(encoding="utf8")))
    manual = next(root / e["source"] for group in entries.values() for e in group if e["kind"] == "lab-guide")
    procedures = manual.read_text(encoding="utf8")
    for f in listings:
        code = (root / f).read_text(encoding="utf8")
        if f.endswith(".cpp") and not all(re.search(r"\bvoid\s+" + fn + r"\s*\(", code) for fn in ("setup","loop")):
            raise ValueError(f"Incomplete Arduino entry point: {f}")
        if f.startswith("examples/") and f.endswith(".cpp"):
            if Path(f).stem not in procedures:
                raise ValueError(f"Missing printed lab procedure: {f}")
            missing = set(re.findall(r"\bLAB_\w+", code)) - macros
            if missing:
                raise ValueError(f"{f}: missing configuration macros {sorted(missing)}")
        for include in re.findall(r'^\s*#\s*include\s*[<"]([^>"]+)[>"]', code, re.M):
            if include not in sdk_headers and include not in printed_headers:
                raise ValueError(f"{f}: unresolved project or SDK header {include}")
    return {f: hashlib.sha256((root/f).read_bytes()).hexdigest() for f in sorted(files)}


def validate_print_scope(doc, repository):
    for a in doc.select("a[href]"):
        if a["href"].startswith(repository):
            raise ValueError(f"Reader still needs the handbook repository: {a}")
    text = doc.get_text(" ")
    blocked = re.search(r"prepare-example\.py|fetch-sources\.py|templates/platformio|VERSION_MANIFEST\.md|board-profiles/|(?:examples|docs)/volume-\d+/|references/api/|gốc repo", text, re.I)
    if blocked:
        raise ValueError(f"Unresolved reader instruction: {blocked.group()}")

