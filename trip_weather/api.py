"""Open-Meteo API client for geocoding and historical weather data."""

import httpx

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"


def search_cities(query: str, lang: str = "en", count: int = 5) -> list[dict]:
    """Search cities by name and return localized location metadata."""
    cleaned = query.strip()
    if len(cleaned) < 2:
        return []

    params = {"name": cleaned, "count": count, "language": lang, "format": "json"}
    response = httpx.get(GEOCODING_URL, params=params, timeout=10.0)
    response.raise_for_status()
    return response.json().get("results", [])

from datetime import date
# ...keep GEOCODING_URL and search_cities() above...

ARCHIVE_URL = "https://archive-api.open-meteo.com/v1/archive"


def fetch_historical_daily(
    latitude: float,
    longitude: float,
    years: int = 10,
    end_year: int | None = None,
) -> dict:
    """Fetch multi-year daily weather data in a single Open-Meteo request."""
    last_year = end_year or (date.today().year - 1)
    start_year = last_year - years + 1

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": f"{start_year}-01-01",
        "end_date": f"{last_year}-12-31",
        "timezone": "auto",
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,weather_code",
    }
    response = httpx.get(ARCHIVE_URL, params=params, timeout=15.0)
    response.raise_for_status()
    return response.json()["daily"]