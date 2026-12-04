
import pytest
import sqlite3

from api import fetch_weather
from database import init_db, save_weather, get_weather


# Test 1: API data fetching
def test_fetch_weather(monkeypatch):

    class MockResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return {
                "current": {
                    "temperature_2m": 25.5,
                    "relative_humidity_2m": 60,
                    "wind_speed_10m": 12.3,
                    "time": "2026-12-04T19:00"
                }
            }

    def mock_get(*args, **kwargs):
        return MockResponse()

    monkeypatch.setattr("api.requests.get", mock_get)

    result = fetch_weather(30.9, 75.8)

    assert result["temperature"] == 25.5
    assert result["humidity"] == 60
    assert result["wind_speed"] == 12.3


# Test 2: Database insertion and retrieval
def test_save_weather(tmp_path):

    db_path = str(tmp_path / "test.db")

    init_db(db_path)

    weather = {
        "latitude": 30.9,
        "longitude": 75.8,
        "temperature": 25.5,
        "humidity": 60,
        "wind_speed": 12.3,
        "time": "2026-12-04T19:00"
    }

    record_id = save_weather(weather, db_path)

    records = get_weather(db_path)

    assert record_id == 1
    assert len(records) == 1
    assert records[0][3] == 25.5


# Test 3: API error handling
def test_api_error(monkeypatch):

    def mock_get(*args, **kwargs):
        raise requests.ConnectionError("Network error")

    import requests

    monkeypatch.setattr("api.requests.get", mock_get)

    with pytest.raises(requests.ConnectionError):
        fetch_weather(30.9, 75.8)
