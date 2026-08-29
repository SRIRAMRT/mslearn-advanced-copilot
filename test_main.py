from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]


def test_cities_for_spain():
    response = client.get("/countries/Spain")
    assert response.status_code == 200
    cities = response.json()
    assert isinstance(cities, list)
    assert cities


""" 
def test_countries_reload_from_json_file(monkeypatch, tmp_path):
    weather_file = tmp_path / "weather.json"
    weather_file.write_text(
        '{"Canada": {"Toronto": {"January": {"high": 30, "low": 20}}}}'
    )

    monkeypatch.setattr("main.historical_data", str(weather_file))

    response = client.get("/countries")
    assert response.status_code == 200
    assert response.json() == ["Canada"]

 """