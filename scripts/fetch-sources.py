"""Cache small, tagged primary sources for offline review; no toolchain install."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib
import subprocess
import json

root = Path(__file__).resolve().parents[1]
bases = {
    "arduino": "https://raw.githubusercontent.com/espressif/arduino-esp32/4.0.0/",
    "idf": "https://raw.githubusercontent.com/espressif/esp-idf/v6.1.1/",
    "pio": "https://raw.githubusercontent.com/platformio/platform-espressif32/v9.0.0/",
    "live": "",
}
def fetch(row):
    group, path = row.split(" ", 1)
    url = bases[group] + path
    dst = root / ".audit" / group / (path if group != "live" else hashlib.sha256(url.encode()).hexdigest()[:16])
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists():
        result = subprocess.run(["curl.exe", "-fsSL", "--retry", "2", "--max-time", "35", url], capture_output=True)
        if result.returncode:
            return {"source": row, "error": result.returncode}
        dst.write_bytes(result.stdout)
    return {"source": row, "url": url, "cache": dst.relative_to(root).as_posix(), "sha256": hashlib.sha256(dst.read_bytes()).hexdigest()}

rows = (root / "references/sources.txt").read_text(encoding="utf-8").splitlines()
with ThreadPoolExecutor(max_workers=9) as pool:
    result = list(pool.map(fetch, [x for x in rows if x.strip()]))
(root / "references/source-evidence.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print("Cached", sum("sha256" in x for x in result), "of", len(result))
for x in result:
    if "error" in x:
        print(x)
