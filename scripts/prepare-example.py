"""Create a fresh project without modifying the master template or an existing project."""
import argparse
from pathlib import Path
import shutil

root = Path(__file__).resolve().parents[1]
examples = root / "examples/volume-1"
parser = argparse.ArgumentParser()
parser.add_argument("example", choices=sorted(p.stem for p in examples.glob("*.cpp")))
parser.add_argument("destination", type=Path)
args = parser.parse_args()
target = args.destination.resolve()
if target.exists():
    parser.error("Choose a new project directory; destination already exists.")
target.mkdir(parents=True)
(target / "src").mkdir()
(target / "include").mkdir()
shutil.copy2(root / "templates/platformio/platformio.ini", target / "platformio.ini")
shutil.copy2(examples / (args.example + ".cpp"), target / "src/main.cpp")
shutil.copy2(examples / "lab_config.h", target / "include/lab_config.h")
print(target)
