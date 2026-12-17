import json
from pathlib import Path

folder = Path(__file__).parent
rates_file = folder / "data" / "rates.json"
data = json.loads(rates_file.read_text())

print(data["base_code"])
print(data["rates"]["PHP"])
