import json
from math import isfinite
from pathlib import Path

import requests
from flask import Flask, redirect, render_template, request

URL = "https://open.er-api.com/v6/latest/USD"
OFFLINE_FILE = Path(__file__).parent / "exchange_rates.json"


class ExchangeRates:
    def __init__(self):
        self.rates = {}
        self.updated = ""
        self.source = ""
        self.refresh()

    def refresh(self):
        try:
            response = requests.get(URL, timeout=10)
            response.raise_for_status()
            data = response.json()
            self.source = "live"
        except requests.RequestException:
            data = json.loads(OFFLINE_FILE.read_text())
            self.source = "offline"

        self.rates = data["rates"]
        self.updated = data["time_last_update_utc"]

    def convert(self, amount: float, code: str) -> float:
        return amount * self.rates[code]


app = Flask(__name__)
exchange = ExchangeRates()


@app.get("/")
def home():
    return render_template("index.html", exchange=exchange)


@app.post("/convert")
def convert():
    code = request.form["code"]

    try:
        amount = float(request.form["amount"])
        if not isfinite(amount):
            raise ValueError
    except ValueError:
        return render_template("index.html", exchange=exchange, code=code, error="Enter a number")

    converted = exchange.convert(amount, code)
    result = f"{amount:,.2f} USD = {converted:,.2f} {code}"
    return render_template("index.html", exchange=exchange, code=code, amount=amount, result=result)


@app.post("/refresh")
def refresh():
    exchange.refresh()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
