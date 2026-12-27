"""Historical weather filtering, statistics, and packing recommendations."""

from collections import Counter
from datetime import date
from trip_weather.i18n import describe_weather_code


def is_in_trip_window(day_str: str, start_mmdd: tuple[int, int], end_mmdd: tuple[int, int]) -> bool:
    """Check whether an ISO date string falls inside a (month, day) window.

    Handles windows that wrap across New Year's Eve (e.g. Dec 28 to Jan 3).
    """
    d = date.fromisoformat(day_str)
    mmdd = (d.month, d.day)
    if start_mmdd <= end_mmdd:
        return start_mmdd <= mmdd <= end_mmdd
    return mmdd >= start_mmdd or mmdd <= end_mmdd


def summarize_trip_weather(
    daily_data: dict,
    start_mmdd: tuple[int, int],
    end_mmdd: tuple[int, int],
    lang: str = "en",
) -> dict:
    """Aggregate historical temperatures, rain chance, and typical weather."""
    highs, lows, precip, codes = [], [], [], []

    for i, day_str in enumerate(daily_data.get("time", [])):
        if not is_in_trip_window(day_str, start_mmdd, end_mmdd):
            continue
        t_max = daily_data["temperature_2m_max"][i]
        t_min = daily_data["temperature_2m_min"][i]
        rain = daily_data["precipitation_sum"][i]
        code = daily_data["weather_code"][i]

        if t_max is not None:
            highs.append(t_max)
        if t_min is not None:
            lows.append(t_min)
        if rain is not None:
            precip.append(rain)
        if code is not None:
            codes.append(code)

    if not highs or not lows:
        raise ValueError("No historical weather data found for the selected dates.")

    avg_high = round(sum(highs) / len(highs), 1)
    avg_low = round(sum(lows) / len(lows), 1)
    rainy_days = sum(1 for r in precip if r >= 1.0)
    rain_chance = round((rainy_days / len(precip)) * 100) if precip else 0
    common_code = Counter(codes).most_common(1)[0][0] if codes else 0

    return {
        "days_analyzed": len(highs),
        "avg_high_c": avg_high,
        "avg_low_c": avg_low,
        "record_high_c": round(max(highs), 1),
        "record_low_c": round(min(lows), 1),
        "rain_chance_pct": rain_chance,
        "typical_weather": describe_weather_code(common_code, lang),
    }