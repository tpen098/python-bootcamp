import requests
from flask import Flask, render_template, request

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Fog",
    51: "Light drizzle",
    53: "Drizzle",
    55: "Heavy drizzle",
    61: "Light rain",
    63: "Rain",
    65: "Heavy rain",
    80: "Rain showers",
    81: "Rain showers",
    82: "Heavy rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with hail",
    99: "Thunderstorm with hail",
}


class CityNotFoundError(Exception):
    pass


def find_city(name):
    """TODO: Return the first result from GEOCODE_URL for name

    Send params={"name": name, "count": 1} and timeout=10
    The JSON has a "results" list; raise CityNotFoundError(f"No city called {name}") when it is missing or empty
    Each result has "name", "country", "latitude", and "longitude"
    """


def current_weather(latitude, longitude):
    """TODO: Return the "current" dict from FORECAST_URL

    Send latitude, longitude, and current="temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code"
    """


def describe(code):
    """TODO: Return the WEATHER_CODES text for code, or "Unknown weather" """


app = Flask(__name__)
# TODO: Make an empty list called recent for the places searched lately


@app.get("/")
def home():
    # TODO: Show index.html with recent
    pass


@app.post("/weather")
def weather():
    # TODO: Read the city from the form; show error="Type a city name" when it is blank
    # TODO: Find the city and its current weather
    # TODO: Show the CityNotFoundError message, or "Couldn't reach the weather service" for requests.RequestException
    # TODO: Put "Manila, Philippines" first in recent, without repeats, keeping only 5
    # TODO: Pass report with place, summary, temperature, humidity, and wind to the template
    pass


if __name__ == "__main__":
    app.run(debug=True)

# Challenge: Add a 3-day forecast with the "daily" parameter of FORECAST_URL
