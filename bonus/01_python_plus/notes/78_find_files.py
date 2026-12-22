from pathlib import Path

folder = Path(__file__).parent / "data"

for path in sorted(folder.glob("*.txt")):
    print(path.name, path.suffix, path.stem)
