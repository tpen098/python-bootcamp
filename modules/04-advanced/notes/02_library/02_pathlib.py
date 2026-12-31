from pathlib import Path

folder = Path(__file__).parent
names_file = folder / "data" / "names.txt"

print(names_file.name)
print(names_file.exists())

names = names_file.read_text().splitlines()
print(names)
