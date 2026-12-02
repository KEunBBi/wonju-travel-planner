# 백엔드 (FastAPI)

명세는 `../docs/api.md`. 데이터는 `../data/*.csv` 를 시작 시 메모리에 올린다.

## 로컬 실행 (Python 3.10 이상)
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
- 확인: http://localhost:8000/api/places?region=ganhyeon
- 자동 문서: http://localhost:8000/docs

## 테스트
```bash
pytest -q      # 14개 통과해야 함
```

## 파일
| 파일 | 내용 |
|---|---|
| `main.py` | API 라우트 3개 + `frontend/dist` 있으면 `/` 에서 같이 서빙 |
| `recommend.py` | 추천·정렬 로직 (고은비) |
| `test_api.py`, `test_recommend.py` | 테스트 |
| `DEPLOY.md` | EC2 배포 절차 |
