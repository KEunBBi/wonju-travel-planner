# API 명세 (확정본 — 바꾸려면 팀 단톡에 먼저 공유)

- 서버: FastAPI, 포트 8000
- 모든 응답은 JSON, 필드명은 camelCase
- 배포 시 백엔드가 프론트 빌드 결과(`frontend/dist`)도 같이 서빙한다 → 프론트는 항상 **상대경로 `/api/...`** 로 호출 (CORS 문제 없음)
- 예시 응답 전체는 `mock/` 폴더 참고 (실제 추천 알고리즘으로 생성한 값)

## GET /api/regions
권역 목록. 응답 예: `mock/regions.json`
```json
[{ "code": "ganhyeon", "name": "간현·서원주권", "centerLat": 37.376266, "centerLng": 127.830874 }]
```

## GET /api/categories
카테고리 목록. 응답 예: `mock/categories.json`
```json
[{ "code": "nature", "name": "자연·경관" }]
```

## GET /api/places
| 파라미터 | 필수 | 값 | 기본값 |
|---|---|---|---|
| region | O | `ganhyeon` `innovation` `sillim` `downtown` `chiaksan` | – |
| category | X | `nature` `culture` `food` `activity` `cafe` `photo` (없으면 전체) | 전체 |
| sort | X | `recommend`(추천순) `distance`(거리순) `popular`(인기순=리뷰 수) | `recommend` |
| limit | X | 1~50 | 20 |

- `region` 은 **거리 기준점(권역 중심)** 이다. 다른 권역 장소도 거리순으로 함께 나온다.
- 결과 없음 → `200` + `[]`
- 잘못된 region/category/sort 값 → `400` + `{"detail": "unknown region: seoul"}`
- region 누락, limit 범위 밖 → `422` (FastAPI 기본 검증 에러)
- `category=` (빈 문자열) 은 생략과 같음 = 전체

응답 예 (`mock/places.json` = `/api/places?region=ganhyeon`):
```json
[{
  "id": 32, "name": "소금산 울렁다리",
  "lat": 37.36124, "lng": 127.82845,
  "region": "ganhyeon", "category": "photo",
  "rating": 4.7, "ratingCount": 86, "stayMinutes": 60,
  "address": "강원특별자치도 원주시 지정면 소금산길 14",
  "sourceUrl": "https://...",   // 공식 홈페이지/출처 링크
  "imageUrl": "",               // 비어 있으면 프론트에서 카테고리 기본 이미지 표시
  "distanceKm": 1.7             // 소수점 1자리
}]
```

## 추천 점수 (화면에는 숫자 노출 안 함)
`0.6 × max(0, 1 − 거리km/10) + 0.4 × clip((평점 − 3)/2, 0, 1)` — 구현: `backend/recommend.py`
