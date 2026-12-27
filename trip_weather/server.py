"""FastAPI application serving the Trip Weather API and PWA frontend."""

from fastapi import FastAPI, HTTPException, Query
from fastapi.staticfiles import StaticFiles
from trip_weather.analysis import summarize_trip_weather
from trip_weather.api import fetch_bing_daily_photo, fetch_historical_daily, search_cities

app = FastAPI(title="Historical Trip Weather Planner")


@app.get("/api/cities")
def api_search_cities(q: str = Query(..., min_length=2), lang: str = "en"):
    """Return matching cities localized to English or Chinese."""
    return {"results": search_cities(q, lang=lang)}


@app.get("/api/trip-weather")
def api_trip_weather(
    lat: float,
    lon: float,
    start_month: int = Query(..., ge=1, le=12),
    start_day: int = Query(..., ge=1, le=31),
    end_month: int = Query(..., ge=1, le=12),
    end_day: int = Query(..., ge=1, le=31),
    lang: str = "en",
):
    """Return 10-year historical weather summary for a destination and date window."""
    try:
        daily = fetch_historical_daily(lat, lon)
        return summarize_trip_weather(daily, (start_month, start_day), (end_month, end_day), lang=lang)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/daily-photo")
def api_daily_photo(lang: str = "en"):
    """Return the Bing daily background photo URL."""
    market = "zh-CN" if lang == "zh" else "en-US"
    try:
        return fetch_bing_daily_photo(market=market)
    except Exception:
        return {"url": "", "copyright": ""}


app.mount("/", StaticFiles(directory="static", html=True), name="static")