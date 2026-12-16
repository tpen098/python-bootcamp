import json
from pathlib import Path

import requests

URL = "https://open.er-api.com/v6/latest/USD"
OFFLINE_FILE = Path(__file__).parent / "data" / "exchange_rates.json"

try:
    response = requests.get(URL, timeout=10)
    response.raise_for_status()
    data = response.json()
except requests.RequestException as error:
    print("Offline, using saved rates:", type(error).__name__)
    data = json.loads(OFFLINE_FILE.read_text())

print("1 USD =", data["rates"]["PHP"], "PHP")
