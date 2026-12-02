# 원주 여행플래너 (융합캡스톤디자인 9조)

권역과 카테고리를 고르면 권역 중심에서 가까운 원주 장소를 추천순·거리순·인기순으로 보여주는 웹서비스.

## 이미 끝난 것 (고은비)
| 파일 | 내용 |
|---|---|
| `data/places.csv` | 장소 36건 최종본 (리뷰 수, 체류시간 합침. `source_url` = 출처 링크, `image_url` = 비어 있음) |
| `data/regions.csv` | 권역 5개 + 중심 좌표 (권역 소속 장소 좌표의 평균) |
| `backend/` | **API 서버 완성** (FastAPI, 테스트 14개 통과). 실행: `backend/README.md`, 배포: `backend/DEPLOY.md` |
| `docs/api.md` | **API 명세 확정본** — 프론트·백엔드 모두 이것만 보고 개발 |
| `frontend/` | **화면 완성** (React, 카드·필터·정렬·모바일 확인). 지도는 카카오 키 넣으면 동작. 실행: `frontend/README.md` |
| `mock/*.json` | API 응답 예시 (실제 알고리즘으로 생성) |

## 역할 — 각자 `prompts/` 파일을 LLM에 붙여넣고 시작
| 담당 | 파일 | 작업 폴더 | 결과물 |
|---|---|---|---|
| 금선제 | `prompts/01_deploy_금선제.md` | 서버 | EC2 배포 + 주소 공유 |
| 장형진 | `prompts/02_frontend_장형진.md` | `frontend/`, `data/places.csv` 의 `image_url` | 카카오 키 연결, 장소 사진 36장, 화면 다듬기, 캡처 3장 |
| 고은비 | `prompts/03_presentation_고은비.md` | – | 통합 확인 + 최종 발표자료·대본 |

**자기 폴더 밖 파일은 수정 금지.** `docs/api.md`, `data/`, `recommend.py` 를 바꿔야 하면 단톡에 먼저 공유.

## 일정 (D-3)
| 날 | 금선제 | 장형진 | 고은비 |
|---|---|---|---|
| D-3 (오늘~내일 오전) | EC2 배포(프론트 포함), 주소 공유 | 카카오 키 발급·공유, 지도 확인 | 레포 생성·초대, 발표 구성안 |
| D-2 | 사진 머지되면 서버에서 `git pull`·재시작 | 사진 36장, `main` 에 PR | **통합 확인** (아래 체크리스트) |
| D-1 | 대기·버그 대응 | 버그 수정, 캡처 전달 | 발표자료·대본 완성, 리허설 |

## Git
- 레포: (고은비가 만들고 링크 공유) → 이 폴더 내용을 그대로 첫 커밋
- 브랜치: 장형진은 `feat/frontend` → 끝나면 `main` 으로 PR. 백엔드는 이미 `main` 에 있음

## 통합 체크리스트 (고은비, D-2)
```bash
cd backend && pip install -r requirements.txt && pytest && uvicorn main:app --port 8000
cd frontend && npm install && npm run dev      # .env: VITE_USE_MOCK=false
```
- [ ] 권역 5개 × 카테고리 7개(전체 포함) × 정렬 3개 눌러도 에러 없음
- [ ] 카드 ↔ 마커 클릭 연동
- [ ] 배포 주소에서 지도가 뜸 (안 뜨면 카카오 콘솔에 배포 주소 등록 확인)
- [ ] 모바일 폭에서 깨지지 않음
