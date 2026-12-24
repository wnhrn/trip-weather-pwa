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