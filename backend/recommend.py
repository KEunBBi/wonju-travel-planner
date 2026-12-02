"""원주 여행플래너 추천 모듈 (담당: 고은비)

백엔드는 이 파일을 그대로 import 해서 쓴다. 수정이 필요하면 고은비에게 먼저 공유.

    from recommend import load_regions, load_places, search_places
    regions = load_regions("data/regions.csv")
    places = load_places("data/places.csv")
    search_places(places, regions, region="ganhyeon", category="food", sort="recommend", limit=20)

추천 점수 = 0.6 * 거리점수 + 0.4 * 평점점수
  거리점수 = max(0, 1 - d / 10)        d: 권역 중심~장소 Haversine 거리(km), 10km 밖은 0
  평점점수 = clip((rating - 3) / 2, 0, 1)  3.0점 이하 0, 5.0점 1
"""
import csv
import math

W_DIST = 0.6
W_RATING = 0.4
MAX_KM = 10.0

CATEGORIES = {
    "nature": "자연·경관",
    "culture": "문화·역사",
    "food": "맛집",
    "activity": "체험·액티비티",
    "cafe": "카페·디저트",
    "photo": "사진 명소",
}
SORTS = ("recommend", "distance", "popular")


def load_regions(path):
    with open(path, encoding="utf-8") as f:
        return {
            r["code"]: {
                "code": r["code"],
                "name": r["name"],
                "centerLat": float(r["center_lat"]),
                "centerLng": float(r["center_lng"]),
            }
            for r in csv.DictReader(f)
        }


def load_places(path):
    with open(path, encoding="utf-8") as f:
        return [
            {
                "id": int(r["id"]),
                "name": r["name"],
                "lat": float(r["lat"]),
                "lng": float(r["lng"]),
                "region": r["region"],
                "category": r["category"],
                "rating": float(r["rating"]),
                "ratingCount": int(r["rating_count"]),
                "stayMinutes": int(r["stay_minutes"]),
                "address": r["address"],
                "sourceUrl": r["source_url"],
                "imageUrl": r["image_url"],
            }
            for r in csv.DictReader(f)
        ]


def haversine_km(lat1, lng1, lat2, lng2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lng2 - lng1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def recommend_score(distance_km, rating):
    dist_score = max(0.0, 1 - distance_km / MAX_KM)
    rating_score = min(1.0, max(0.0, (rating - 3) / 2))
    return W_DIST * dist_score + W_RATING * rating_score


def search_places(places, regions, region, category=None, sort="recommend", limit=20):
    """API 응답 그대로의 리스트를 돌려준다. 조건에 맞는 장소가 없으면 [].

    region: 거리 기준점(권역 중심). 결과를 그 권역 장소로만 제한하지는 않는다.
    category: None 이면 전체.
    """
    if region not in regions:
        raise ValueError(f"unknown region: {region}")
    if category is not None and category not in CATEGORIES:
        raise ValueError(f"unknown category: {category}")
    if sort not in SORTS:
        raise ValueError(f"unknown sort: {sort}")

    c = regions[region]
    rows = []
    for p in places:
        if category and p["category"] != category:
            continue
        d = haversine_km(c["centerLat"], c["centerLng"], p["lat"], p["lng"])
        rows.append((p, d, recommend_score(d, p["rating"])))

    if sort == "recommend":
        rows.sort(key=lambda t: (-t[2], t[1]))
    elif sort == "distance":
        rows.sort(key=lambda t: t[1])
    else:
        rows.sort(key=lambda t: (-t[0]["ratingCount"], -t[0]["rating"]))

    return [{**p, "distanceKm": round(d, 1)} for p, d, _ in rows[:limit]]
