from unittest.mock import Mock, patch

import pytest
import requests

import weather_gui
from weather_gui import WeatherError, fetch_weather


@patch("weather_gui.requests.get")
def test_fetch_weather_uses_selected_units(mock_get: Mock) -> None:
    response = Mock()
    response.json.return_value = {"name": "Istanbul", "sys": {"country": "TR"}, "weather": [{"description": "clear sky"}], "main": {"temp": 20.0, "feels_like": 19.0, "humidity": 50}, "wind": {"speed": 3.5}, "dt": 1700000000}
    mock_get.return_value = response
    assert fetch_weather("Istanbul", "key", "metric")["name"] == "Istanbul"
    assert mock_get.call_args.kwargs["params"]["units"] == "metric"


def test_modern_palettes_have_complete_semantic_roles() -> None:
    required = {"background", "surface", "surface_alt", "border", "text", "muted", "accent"}
    assert {"graphite", "midnight", "light"} <= weather_gui.THEMES.keys()
    for palette in weather_gui.THEMES.values():
        assert required <= palette.keys()
        assert all(len(palette[key]) == 7 for key in required)


def test_accent_button_text_uses_readable_contrast() -> None:
    assert weather_gui._accent_foreground("#326fd1") == "#ffffff"
    assert weather_gui._accent_foreground("#68a9ff") == "#10151d"
    assert weather_gui._accent_foreground("#b59cff") == "#10151d"


def test_invalid_accent_uses_safe_foreground_fallback() -> None:
    assert weather_gui._accent_foreground("not-a-colour") == "#ffffff"


@patch("weather_gui.requests.get")
def test_invalid_json_response_has_clear_error(mock_get: Mock) -> None:
    response = Mock()
    response.json.side_effect = requests.exceptions.JSONDecodeError(
        "invalid JSON", "{not-json", 0
    )
    mock_get.return_value = response
    with pytest.raises(WeatherError, match="invalid weather response"):
        fetch_weather("Istanbul", "key", "metric")


@pytest.mark.parametrize(
    "data",
    [
        None,
        [],
        {"name": "Istanbul"},
        {**{"name": "Istanbul", "sys": {"country": "TR"}, "weather": [{"description": "clear"}], "main": {"temp": 20, "feels_like": 19, "humidity": 50}, "wind": {"speed": 3}, "dt": 1700000000}, "weather": []},
        {"name": "Istanbul", "sys": {"country": "TR"}, "weather": [{"description": "clear"}], "main": {"temp": "20", "feels_like": 19, "humidity": 50}, "wind": {"speed": 3}, "dt": 1700000000},
        {"name": "Istanbul", "sys": {"country": "TR"}, "weather": [{"description": "clear"}], "main": {"temp": 20, "feels_like": 19, "humidity": True}, "wind": {"speed": 3}, "dt": 1700000000},
        {"name": "Istanbul", "sys": {"country": "TR"}, "weather": [{"description": "clear"}], "main": {"temp": 20, "feels_like": 19, "humidity": 50}, "wind": {"speed": float("nan")}, "dt": 1700000000},
        {"name": "Istanbul", "sys": {"country": "TR"}, "weather": [{"description": "clear"}], "main": {"temp": 20, "feels_like": 19, "humidity": 50}, "wind": {"speed": 3}, "dt": 10**1000},
    ],
)
@patch("weather_gui.requests.get")
def test_fetch_weather_rejects_malformed_success_response(mock_get: Mock, data: object) -> None:
    response = Mock()
    response.json.return_value = data
    mock_get.return_value = response
    with pytest.raises(WeatherError, match="invalid weather response"):
        fetch_weather("Istanbul", "key", "metric")


@patch("weather_gui.requests.get")
def test_fetch_weather_rejects_invalid_json(mock_get: Mock) -> None:
    response = Mock()
    response.json.side_effect = ValueError("invalid JSON")
    mock_get.return_value = response
    with pytest.raises(WeatherError, match="invalid weather response"):
        fetch_weather("Istanbul", "key", "metric")


@pytest.mark.parametrize(
    ("saved", "expected_theme", "expected_accent"),
    [
        ('{"theme": ["graphite"], "accent": "#ffffff"}', "graphite", "#ffffff"),
        ('{"theme": "unknown", "accent": {"bad": true}}', "graphite", "#68a9ff"),
        ('{"theme": "midnight", "accent": 42}', "midnight", "#b59cff"),
        ('{"theme": "light", "accent": "#abcdef"}', "light", "#abcdef"),
        ("[]", "graphite", "#68a9ff"),
        ("not-json", "graphite", "#68a9ff"),
    ],
)
def test_load_preferences_recovers_from_invalid_config(
    tmp_path, monkeypatch, saved, expected_theme, expected_accent
) -> None:
    config_path = tmp_path / "weather.json"
    config_path.write_text(saved, encoding="utf-8")
    monkeypatch.setattr(weather_gui, "CONFIG_PATH", config_path)

    preferences = weather_gui.WeatherApp._load_preferences()

    assert preferences == {"theme": expected_theme, "accent": expected_accent}
