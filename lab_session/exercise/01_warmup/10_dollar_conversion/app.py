import json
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
        # TODO: Get the latest rates with requests.get(URL, timeout=10)
        # TODO: Use OFFLINE_FILE instead if the request fails
        # TODO: Store the "rates" and "time_last_update_utc" values, and set source to "live" or "offline"
        pass

    def convert(self, amount: float, code: str) -> float:
        # TODO: Return amount in USD converted to code
        pass


app = Flask(__name__)
exchange = ExchangeRates()


@app.get("/")
def home():
    return render_template("index.html", exchange=exchange)


@app.post("/convert")
def convert():
    # TODO: Read amount and code from request.form
    # TODO: Pass result="100.00 USD = 5,840.00 PHP" to the template
    # TODO: Pass error="Enter a number" instead when amount is not a number
    pass


@app.post("/refresh")
def refresh():
    # TODO: Refresh the rates, then go back to "/"
    pass


if __name__ == "__main__":
    app.run(debug=True)
