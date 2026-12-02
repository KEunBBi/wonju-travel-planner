# 프론트엔드 (Vite + React)

```bash
cp .env.example .env     # VITE_KAKAO_KEY 채우기
npm install
npm run dev              # http://localhost:5173 (/api 는 localhost:8000 백엔드로 프록시)
npm run build            # dist/ 생성 → 백엔드가 / 에서 서빙
```
백엔드 없이 화면만 볼 때: `.env` 에 `VITE_USE_MOCK=true` (public/mock 사용, 간현권 기준 데이터)

| 파일 | 내용 |
|---|---|
| `src/App.jsx` | 화면 전체, 상태(권역·카테고리·정렬·선택) |
| `src/PlaceCard.jsx` | 장소 카드 |
| `src/MapView.jsx` | 카카오맵, 권역 중심·장소 마커 |
| `src/api.js` | 서버 호출 (여기만 API를 안다) |
| `src/kakao.js` | 카카오맵 SDK 로더 |
| `src/constants.js` | 카테고리 아이콘·색, 정렬 종류 |
| `src/styles.css` | 스타일 (768px 미만 모바일 레이아웃) |
