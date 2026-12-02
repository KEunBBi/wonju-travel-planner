"""원주 여행플래너 API 서버. 명세: docs/api.md

로컬 실행:  uvicorn main:app --reload --port 8000   (backend/ 폴더에서)
"""
import os

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from recommend import CATEGORIES, load_places, load_regions, search_places

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGIONS = load_regions(os.path.join(ROOT, "data", "regions.csv"))
PLACES = load_places(os.path.join(ROOT, "data", "places.csv"))
FRONTEND_DIST = os.path.join(ROOT, "frontend", "dist")

app = FastAPI(title="원주 여행플래너 API")

# 개발 중 Vite dev server(5173)에서 직접 호출할 때용. 배포 시엔 같은 서버라 필요 없음
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/api/regions")
def get_regions():
    return list(REGIONS.values())


@app.get("/api/categories")
def get_categories():
    return [{"code": k, "name": v} for k, v in CATEGORIES.items()]


@app.get("/api/places")
def get_places(
    region: str,
    category: str | None = None,
    sort: str = "recommend",
    limit: int = Query(20, ge=1, le=50),
):
    try:
        return search_places(PLACES, REGIONS, region, category or None, sort, limit)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# 프론트 빌드 결과가 있으면 같은 서버에서 서빙 (API 라우트보다 뒤에 등록해야 함)
if os.path.isdir(FRONTEND_DIST):
    app.mount("/", StaticFiles(directory=FRONTEND_DIST, html=True), name="frontend")
