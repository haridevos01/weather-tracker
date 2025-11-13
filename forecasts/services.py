import requests
from datetime import date
from typing import Optional

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODE_MAP = {
    0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 48: "Depositing rime fog",
    51: "Light drizzle", 53: "Drizzle", 55: "Dense drizzle",
    56: "Light freezing drizzle", 57: "Freezing drizzle",
    61: "Slight rain", 63: "Rain", 65: "Heavy rain",
    66: "Light freezing rain", 67: "Freezing rain",
    71: "Slight snow fall", 73: "Snow fall", 75: "Heavy snow fall",
    77: "Snow grains",
    80: "Rain showers", 81: "Heavy rain showers", 82: "Violent rain showers",
    85: "Snow showers", 86: "Heavy snow showers",
    95: "Thunderstorm", 96: "Thunderstorm w/ slight hail", 99: "Thunderstorm w/ heavy hail",
}

def geocode_city(name: str) -> Optional[dict]:
    r = requests.get(GEOCODE_URL, params={"name": name, "count": 1})
    r.raise_for_status()
    data = r.json()
    if not data.get("results"):
        return None
    hit = data["results"][0]
    return {
        "name": hit.get("name"),
        "country": hit.get("country", ""),
        "latitude": hit["latitude"],
        "longitude": hit["longitude"],
    }

def fetch_daily_forecast(lat: float, lon: float, days: int = 7) -> dict:
    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": "weathercode,temperature_2m_max,temperature_2m_min",
        "timezone": "auto",
        "forecast_days": days,
    }
    r = requests.get(FORECAST_URL, params=params)
    r.raise_for_status()
    return r.json()

def describe(code: int) -> str:
    return WEATHER_CODE_MAP.get(code, f"Code {code}")
