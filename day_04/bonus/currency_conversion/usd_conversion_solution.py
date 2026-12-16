import json
from pathlib import Path

import requests

URL = "https://open.er-api.com/v6/latest/USD"
OFFLINE_FILE = Path(__file__).parent / "exchange_rates.json"

try:
    response = requests.get(URL, timeout=10)
    response.raise_for_status()
    rates = response.json()["rates"]
except requests.RequestException:
    rates = json.loads(OFFLINE_FILE.read_text())["rates"]

amount = float(input("Amount in USD: "))
code = input("Currency code: ").strip().upper()

if code in rates:
    print(f"{amount:,.2f} USD = {amount * rates[code]:,.2f} {code}")
else:
    print("Unknown currency:", code)
