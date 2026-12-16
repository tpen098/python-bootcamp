import json
from pathlib import Path

import requests

URL = "https://open.er-api.com/v6/latest/USD"
OFFLINE_FILE = Path(__file__).parent / "exchange_rates.json"

# TODO: Get the latest rates with requests.get(URL, timeout=10). Use OFFLINE_FILE if the request fails
# TODO: Ask for an amount in USD and a currency code such as PHP or JPY
# TODO: Print "100.00 USD = 5,840.00 PHP", or "Unknown currency: XYZ" for a code not in the rates
