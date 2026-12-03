"""places.csv 의 address 를 카카오 로컬 API 로 좌표 변환해서 lat/lng 를 갱신한다.

    KAKAO_REST_KEY=... python3 scripts/geocode_places.py          # 비교 결과만 출력
    KAKAO_REST_KEY=... python3 scripts/geocode_places.py --apply  # places.csv·regions.csv·mock JSON 갱신

주소 검색에 결과가 없으면 "원주 <장소명>" 키워드 검색으로 보완한다.
regions.csv 중심 좌표는 권역 소속 장소 좌표의 평균, mock/places.json 은 간현권 추천 결과.
"""
import csv
import json
import os
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "backend"))
from recommend import CATEGORIES, haversine_km, load_places, load_regions, search_places  # noqa: E402

PLACES = os.path.join(ROOT, "data", "places.csv")
REGIONS = os.path.join(ROOT, "data", "regions.csv")
MOCK_DIRS = [os.path.join(ROOT, "mock"), os.path.join(ROOT, "frontend", "public", "mock")]
API = "https://dapi.kakao.com/v2/local/search/{}.json?"


def kakao(kind, query, key):
    req = urllib.request.Request(
        API.format(kind) + urllib.parse.urlencode({"query": query}),
        headers={"Authorization": f"KakaoAK {key}"},
    )
    with urllib.request.urlopen(req, timeout=10) as res:
        return json.load(res)["documents"]


def geocode(row, key):
    docs = kakao("address", row["address"], key)
    if docs:
        return float(docs[0]["y"]), float(docs[0]["x"]), "address", docs[0]["address_name"]
    docs = kakao("keyword", f"원주 {row['name']}", key)
    if docs:
        d = docs[0]
        return float(d["y"]), float(d["x"]), "keyword", f"{d['place_name']} / {d['address_name']}"
    return None


def write_json(name, data):
    for d in MOCK_DIRS:
        with open(os.path.join(d, name), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)


def main():
    key = os.environ.get("KAKAO_REST_KEY")
    if not key:
        sys.exit("KAKAO_REST_KEY 환경변수가 없어요")
    apply = "--apply" in sys.argv

    with open(PLACES, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fields, rows = reader.fieldnames, list(reader)

    for r in rows:
        hit = geocode(r, key)
        if not hit:
            print(f"[실패] {r['id']:>2} {r['name']} — {r['address']}")
            continue
        lat, lng, how, matched = hit
        moved = haversine_km(float(r["lat"]), float(r["lng"]), lat, lng)
        print(f"{r['id']:>2} {r['name']:<16} {moved:5.2f}km 이동  [{how}] {matched}")
        r["lat"], r["lng"] = f"{lat:.6f}", f"{lng:.6f}"

    if not apply:
        print("\n--apply 를 붙이면 파일을 갱신합니다")
        return

    with open(PLACES, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    with open(REGIONS, encoding="utf-8") as f:
        regions = list(csv.DictReader(f))
    for g in regions:
        pts = [r for r in rows if r["region"] == g["code"]]
        g["center_lat"] = f"{sum(float(r['lat']) for r in pts) / len(pts):.6f}"
        g["center_lng"] = f"{sum(float(r['lng']) for r in pts) / len(pts):.6f}"
    with open(REGIONS, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["code", "name", "center_lat", "center_lng"], lineterminator="\n")
        w.writeheader()
        w.writerows(regions)

    regions = load_regions(REGIONS)
    places = load_places(PLACES)
    write_json("regions.json", list(regions.values()))
    write_json("categories.json", [{"code": k, "name": v} for k, v in CATEGORIES.items()])
    write_json("places.json", search_places(places, regions, region="ganhyeon"))
    print("\nplaces.csv, regions.csv, mock/*.json 갱신 완료")


if __name__ == "__main__":
    main()
