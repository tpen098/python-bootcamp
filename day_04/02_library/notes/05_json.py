import json
from pathlib import Path

rates_file = Path(__file__).parent / "data" / "exchange_rates.json"
data = json.loads(rates_file.read_text())

print(data["base_code"])
print(data["rates"]["PHP"])
