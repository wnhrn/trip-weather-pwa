import pytest
from trip_weather.analysis import is_in_trip_window, summarize_trip_weather
from trip_weather.i18n import describe_weather_code


def test_year_wrap_window():
    assert is_in_trip_window("2024-12-30", (12, 28), (1, 3)) is True
    assert is_in_trip_window("2025-01-02", (12, 28), (1, 3)) is True
    assert is_in_trip_window("2024-06-15", (12, 28), (1, 3)) is False


def test_empty_data_raises_value_error():
    empty = {
        "time": [],
        "temperature_2m_max": [],
        "temperature_2m_min": [],
        "precipitation_sum": [],
        "weather_code": [],
    }
    with pytest.raises(ValueError):
        summarize_trip_weather(empty, (7, 10), (7, 17))


def test_unknown_weather_code_fallback():
    assert describe_weather_code(999, "en") == "Mixed conditions"
    assert describe_weather_code(999, "zh") == "未知天气"