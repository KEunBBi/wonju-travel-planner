# [금선제] 배포 — 백엔드 코드는 완성되어 있음

백엔드(`backend/`)와 프론트(`frontend/`)는 이미 완성되어 있어 (백엔드 테스트 14개 통과). 할 일은 **EC2에 올려서 주소를 팀에 공유하는 것**이야. 프론트 빌드에 필요한 카카오 JavaScript 키는 장형진에게 받기.

1. 로컬에서 먼저 확인: `backend/README.md` 대로 실행 → http://localhost:8000/api/places?region=ganhyeon
2. `backend/DEPLOY.md` 순서대로 EC2 배포
3. `http://<IP>` 를 장형진·고은비에게 공유 (장형진이 카카오 콘솔에 등록해야 지도가 뜸)
4. 장형진의 사진·화면 수정이 `main` 에 머지되면: 서버에서 `git pull` → 프론트 빌드 → `restart` (DEPLOY.md "업데이트할 때")

막히면 아래를 LLM에 붙여넣고 에러 메시지를 같이 보여줘. 첨부: `backend/DEPLOY.md`, `backend/main.py`

---

나는 AWS EC2(Ubuntu 24.04)에 FastAPI 서버를 배포하고 있어. 첨부한 DEPLOY.md 순서대로 하는 중인데 아래 단계에서 막혔어. 원인과 고치는 명령어를 순서대로 알려줘. 코드(`main.py`, API 명세)는 바꾸지 말고 서버 설정만으로 해결해줘.

- 막힌 단계:
- 실행한 명령어:
- 에러 메시지:
