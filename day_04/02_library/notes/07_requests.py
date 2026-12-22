import requests

URL = "https://open.er-api.com/v6/latest/USD"
response = requests.get(URL, timeout=10)
response.raise_for_status()
data = response.json()

print("1 USD =", data["rates"]["PHP"], "PHP")
