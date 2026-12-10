"""Static release checks only. No firmware compilation, simulation or device I/O."""
from configparser import ConfigParser
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree
from tempfile import TemporaryDirectory
import csv
import hashlib
import json
import re
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
book = root / "docs/volume-1"
source = root / ".audit"
errors = []
def verify(condition, message):
    if not condition:
        errors.append(message)

chapters = sorted((book / "chapters").glob("*.md"))
verify([p.stem for p in chapters] == [f"{i:02}" for i in range(29)], "chapter range")
verify(sorted(p.stem for p in (book / "appendices").glob("*.md")) == list("ABCDEFGH"), "appendices")
for p in chapters:
    s = p.read_text(encoding="utf-8")
    for anchor in ["## Khả năng", "## API tối thiểu", "## Thực hành", "## Luồng thực thi",
                   "## Under the hood — Có thể bạn muốn biết", "## Khi kết quả", "## Tra nhanh",
                   "STATICALLY REVIEWED", "https://"]:
        verify(anchor in s, f"{p.name}: {anchor}")

links = 0
for p in root.rglob("*.md"):
    rel = p.relative_to(root)
    if rel.parts[0].startswith(".") or rel.parts[0] in {"build", "dist"} or p.name == "PROJECT_SPEC.md":
        continue
    markdown = re.sub(r"```.*?```", "", p.read_text(encoding="utf-8"), flags=re.S)
    for url in re.findall(r"\[[^\]]*\]\(([^)]+)\)", markdown):
        if "://" in url or url.startswith("#"): continue
        path, _, fragment = url.partition("#")
        dest = (p.parent / unquote(path)).resolve()
        links += 1
        verify(dest.is_file(), f"broken link {rel}: {url}")
        if fragment.startswith("ch") and dest.is_file():
            verify(f'id="{fragment}"' in dest.read_text(encoding="utf-8"), f"missing anchor {url}")

evidence = json.loads((root / "references/source-evidence.json").read_text(encoding="utf-8"))
for row in evidence:
    fp = root / row.get("cache", ".missing-source")
    verify(fp.is_file() and hashlib.sha256(fp.read_bytes()).hexdigest() == row.get("sha256"), row["source"])
ini = ConfigParser(interpolation=None)
ini.read(root / "templates/platformio/platformio.ini", encoding="utf-8")
profiles = {"esp32_classic": 4, "esp32s3_n16r8": 16, "esp32s3_n4r2": 4, "esp32c3_supermini": 4}
verify(set(ini.sections()) == {"platformio","env",*("env:"+n for n in profiles)}, "profile set")
verify(ini["env"]["platform"]=="platformio/espressif32@9.0.0", "platform lock")
verify(ini["env"]["platform_packages"].strip()=="platformio/framework-arduinoespressif32@4.40000.0", "framework lock")
for name,mib in profiles.items():
    env = ini["env:"+name]
    board = json.loads((source / "pio/boards" / (env["board"]+".json")).read_text())
    verify(env.get("board_upload.flash_size",board["upload"]["flash_size"]) == f"{mib}MB", name+" flash")
    verify(f"HANDBOOK_FLASH_MIB={mib}" in env["build_flags"], name+" diagnostics")
    table = env.get("board_build.partitions",ini["env"]["board_build.partitions"])
    previous = 0x9000
    for row in csv.reader((source / "arduino/tools/partitions" / table).read_text().splitlines()):
        if not row or row[0].startswith("#"): continue
        begin, size = int(row[3],0), int(row[4],0)
        verify(begin>=previous and begin+size<=mib*1024**2, name+" partition "+row[0])
        previous = begin+size
    verify((root / f"board-profiles/{name}/README.md").is_file(), name+" profile")
svgs = list((book/"assets").glob("*.svg"))
verify({p.stem for p in svgs} == {"esp32","esp32s3","esp32c3","s3-supermini","s3-supermini-back","c3-supermini"}, "reference pin diagrams")
for svg in svgs:
    ElementTree.parse(svg)
examples = sorted((root/"examples/volume-1").glob("*.cpp"))
manual = (root/"examples/volume-1/README.md").read_text(encoding="utf-8")
with TemporaryDirectory() as work:
    for p in examples:
        verify(p.stem in manual,p.name+" missing procedure")
        dest = Path(work)/p.stem
        subprocess.run([sys.executable,str(root/"scripts/prepare-example.py"),p.stem,str(dest)],check=True,stdout=subprocess.DEVNULL)
        verify((dest/"src/main.cpp").read_bytes()==p.read_bytes(),p.name+" staging")
        verify((dest/"include/lab_config.h").is_file() and (dest/"platformio.ini").is_file(),p.name+" config")
        code = p.read_text(encoding="utf-8")
        verify("void setup()" in code and "void loop()" in code, p.name+" entry")
    retry = subprocess.run([sys.executable,str(root/"scripts/prepare-example.py"),p.stem,str(dest)],capture_output=True)
    verify(retry.returncode!=0, "pre-existing destination accepted")
print(f"{len(chapters)} chapters, 8 appendices, {links} local links, {len(evidence)} source hashes, {len(profiles)} environments, {len(svgs)} diagrams, {len(examples)} prepared projects")
for issue in errors: print("FAIL:",issue)
print("STATIC CHECK:", "FAIL" if errors else "PASS")
sys.exit(bool(errors))
