from pathlib import Path
from shutil import copy

folder = Path(__file__).parent / "data"
backup = folder / "backup"
backup.mkdir(exist_ok=True)

for path in sorted(folder.glob("*.txt")):
    copy(path, backup / path.name)
    print("Copied", path.name)
