"""Internationalization (English and Chinese) for Trip Weather Planner."""

WMO_CODES: dict[int, dict[str, str]] = {
    0: {"en": "Clear sky", "zh": "晴朗"},
    1: {"en": "Mainly clear", "zh": "大部晴朗"},
    2: {"en": "Partly cloudy", "zh": "多云"},
    3: {"en": "Overcast", "zh": "阴天"},
    45: {"en": "Fog", "zh": "雾"},
    51: {"en": "Light drizzle", "zh": "小毛毛雨"},
    61: {"en": "Slight rain", "zh": "小雨"},
    63: {"en": "Moderate rain", "zh": "中雨"},
    65: {"en": "Heavy rain", "zh": "大雨"},
    71: {"en": "Slight snow", "zh": "小雪"},
    73: {"en": "Moderate snow", "zh": "中雪"},
    75: {"en": "Heavy snow", "zh": "大雪"},
    80: {"en": "Rain showers", "zh": "阵雨"},
    95: {"en": "Thunderstorm", "zh": "雷暴"},
}


def describe_weather_code(code: int, lang: str = "en") -> str:
    """Return a localized description for a WMO weather code."""
    entry = WMO_CODES.get(code)
    if not entry:
        return "未知天气" if lang == "zh" else "Mixed conditions"
    return entry.get(lang, entry["en"])