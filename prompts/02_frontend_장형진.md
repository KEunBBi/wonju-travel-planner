# [장형진] 지도 연결 · 장소 사진 · 화면 다듬기 — 프론트 코드는 완성되어 있음

프론트(`frontend/`)는 이미 동작해. 권역/카테고리/정렬 선택, 카드 목록, 모바일 화면까지 확인했어.
**아직 안 된 건 지도(카카오 키 필요)와 장소 사진**이야. 이 두 개가 장형진 담당.

## 1. 카카오맵 키 (제일 먼저, 10분)
1. https://developers.kakao.com → 로그인 → 내 애플리케이션 → 애플리케이션 추가
2. 앱 키 > **JavaScript 키** 복사
3. 플랫폼 > Web > 사이트 도메인에 `http://localhost:8000`, `http://localhost:5173` 등록 (배포 주소는 금선제가 알려주면 추가)
4. 제품 설정 > 카카오맵 > 사용 설정 **ON**
5. `frontend/.env.example` 을 `frontend/.env` 로 복사하고 `VITE_KAKAO_KEY=` 뒤에 키 붙여넣기
6. 키를 금선제에게도 전달 (서버 빌드할 때 필요)

## 2. 로컬 실행
터미널 두 개:
```bash
# 1) 백엔드
cd backend && python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt && uvicorn main:app --reload --port 8000
```
```bash
# 2) 프론트 (Node 20 이상)
cd frontend && npm install && npm run dev
```
→ http://localhost:5173 열기. 지도에 이모지 마커가 뜨고, 마커 ↔ 카드 클릭이 서로 강조되면 성공.

## 3. 장소 사진 36장
- 지금 카드는 사진 대신 카테고리 이모지가 나옴
- `data/places.csv` 의 `id` 별로 사진을 구해서 `frontend/public/images/{id}.jpg` 로 저장 (가로 400px 정도, 원주시 관광포털·공식 홈페이지 사진 우선)
- `data/places.csv` 의 `image_url` 칸에 `/images/{id}.jpg` 입력 (엑셀로 열면 한글 깨질 수 있으니 VS Code 나 구글 시트에서 편집 후 CSV UTF-8 로 저장)
- 사진 출처는 `docs/image_sources.md` 에 `id, 장소명, 출처 URL` 로 기록 (발표 때 필요)
- 백엔드 재시작하면 카드에 사진이 뜸

## 4. 화면 다듬기 (시간 남으면) — LLM에게 아래처럼 요청
첨부: `frontend/src/App.jsx`, `PlaceCard.jsx`, `MapView.jsx`, `styles.css`, 현재 화면 캡처

> 원주 여행플래너 React 프론트야. 첨부한 코드에서 [바꾸고 싶은 점]을 고쳐줘.
> 규칙: `src/api.js` 와 API 명세는 바꾸지 말 것, 새 라이브러리 추가하지 말 것, 수정한 파일은 전체 코드로 줘.

## 5. 끝나면
- `feat/frontend` 브랜치에 커밋 → `main` 으로 PR (`.env` 는 올라가지 않게 — `.gitignore` 에 있음)
- 화면 캡처 3장 (PC 전체, 카테고리 선택+카드 선택 상태, 모바일) → 고은비에게 전달
