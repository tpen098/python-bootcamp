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


def find_city(name: str) -> dict:
    response = requests.get(GEOCODE_URL, params={"name": name, "count": 1}, timeout=10)
    response.raise_for_status()
    results = response.json().get("results")

    if not results:
        raise CityNotFoundError(f"No city called {name}")

    return results[0]


def current_weather(latitude: float, longitude: float) -> dict:
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
    }
    response = requests.get(FORECAST_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()["current"]


def describe(code: int) -> str:
    return WEATHER_CODES.get(code, "Unknown weather")


app = Flask(__name__)
recent = []


@app.get("/")
def home():
    return render_template("index.html", recent=recent)


@app.post("/weather")
def weather():
    name = request.form["city"].strip()

    if not name:
        return render_template("index.html", recent=recent, error="Type a city name")

    try:
        city = find_city(name)
        current = current_weather(city["latitude"], city["longitude"])
    except CityNotFoundError as error:
        return render_template("index.html", recent=recent, error=error)
    except requests.RequestException:
        return render_template("index.html", recent=recent, error="Couldn't reach the weather service")

    place = f"{city['name']}, {city.get('country', '')}".strip(", ")
    if place in recent:
        recent.remove(place)
    recent.insert(0, place)
    del recent[5:]

    report = {
        "place": place,
        "summary": describe(current["weather_code"]),
        "temperature": current["temperature_2m"],
        "humidity": current["relative_humidity_2m"],
        "wind": current["wind_speed_10m"],
    }
    return render_template("index.html", recent=recent, report=report)


if __name__ == "__main__":
    app.run(debug=True)
