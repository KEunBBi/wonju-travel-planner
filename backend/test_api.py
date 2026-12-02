import json
import os

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)
MOCK = os.path.join(os.path.dirname(__file__), "..", "mock")


def load_mock(name):
    with open(os.path.join(MOCK, name), encoding="utf-8") as f:
        return json.load(f)


def test_regions_match_mock():
    r = client.get("/api/regions")
    assert r.status_code == 200
    assert r.json() == load_mock("regions.json")


def test_categories_match_mock():
    assert client.get("/api/categories").json() == load_mock("categories.json")


def test_places_match_mock():
    r = client.get("/api/places", params={"region": "ganhyeon"})
    assert r.status_code == 200
    assert r.json() == load_mock("places.json")


def test_places_filters():
    res = client.get("/api/places", params={"region": "sillim", "category": "cafe", "sort": "distance", "limit": 3}).json()
    assert len(res) == 3
    assert all(p["category"] == "cafe" for p in res)
    assert res[0]["distanceKm"] <= res[1]["distanceKm"] <= res[2]["distanceKm"]


def test_empty_category_means_all():
    assert len(client.get("/api/places", params={"region": "downtown", "category": "", "limit": 50}).json()) == 36


def test_bad_params_400():
    r = client.get("/api/places", params={"region": "seoul"})
    assert r.status_code == 400
    assert r.json() == {"detail": "unknown region: seoul"}
    assert client.get("/api/places", params={"region": "sillim", "sort": "x"}).status_code == 400


def test_limit_validation_and_missing_region():
    assert client.get("/api/places", params={"region": "sillim", "limit": 0}).status_code == 422
    assert client.get("/api/places", params={"region": "sillim", "limit": 51}).status_code == 422
    assert client.get("/api/places").status_code == 422
