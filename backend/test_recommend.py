import os

import pytest

from recommend import haversine_km, load_places, load_regions, recommend_score, search_places

DATA = os.path.join(os.path.dirname(__file__), "..", "data")
REGIONS = load_regions(os.path.join(DATA, "regions.csv"))
PLACES = load_places(os.path.join(DATA, "places.csv"))


def test_data_loaded():
    assert len(PLACES) == 36
    assert set(REGIONS) == {"ganhyeon", "innovation", "sillim", "downtown", "chiaksan"}


def test_haversine():
    # 위도 0.01도 ≈ 1.11km
    assert haversine_km(37.0, 128.0, 37.01, 128.0) == pytest.approx(1.11, abs=0.01)


def test_score_prefers_closer_and_higher_rating():
    assert recommend_score(1, 4.5) > recommend_score(5, 4.5)
    assert recommend_score(3, 4.7) > recommend_score(3, 4.0)
    assert recommend_score(20, 3.0) == 0


def test_category_filter():
    res = search_places(PLACES, REGIONS, "ganhyeon", category="food")
    assert len(res) == 6
    assert all(p["category"] == "food" for p in res)


def test_sorts():
    by_dist = search_places(PLACES, REGIONS, "downtown", sort="distance")
    assert [p["distanceKm"] for p in by_dist] == sorted(p["distanceKm"] for p in by_dist)
    popular = search_places(PLACES, REGIONS, "downtown", sort="popular")
    assert popular[0]["name"] == "소금산 출렁다리"


def test_limit_and_shape():
    res = search_places(PLACES, REGIONS, "sillim", limit=5)
    assert len(res) == 5
    assert set(res[0]) == {
        "id", "name", "lat", "lng", "region", "category", "rating", "ratingCount",
        "stayMinutes", "address", "sourceUrl", "imageUrl", "distanceKm",
    }


def test_invalid_params():
    with pytest.raises(ValueError):
        search_places(PLACES, REGIONS, "seoul")
    with pytest.raises(ValueError):
        search_places(PLACES, REGIONS, "sillim", category="hotel")
