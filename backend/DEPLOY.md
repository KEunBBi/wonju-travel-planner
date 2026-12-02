# EC2 배포 (금선제)

서버 1대에서 백엔드가 API와 프론트 화면을 같이 서빙한다. 주소 하나로 끝.

## 1. EC2 만들기 (AWS 콘솔)
- AMI: **Ubuntu 24.04**, 인스턴스: t3.micro (또는 t2.micro)
- 키 페어 새로 만들고 `.pem` 다운로드
- 보안 그룹 인바운드: **SSH 22** (내 IP), **HTTP 80** (0.0.0.0/0)
- 생성 후 "퍼블릭 IPv4 주소" 확인 → 아래 `<IP>`

## 2. 접속
```bash
chmod 400 키파일.pem
ssh -i 키파일.pem ubuntu@<IP>
```

## 3. 설치 (서버에서, 처음 한 번)
```bash
sudo apt update && sudo apt install -y python3-venv git
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash - && sudo apt install -y nodejs

git clone <레포 주소> ~/app
cd ~/app/backend
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/pytest -q
```
프론트가 준비됐으면:
```bash
cd ~/app/frontend
echo "VITE_KAKAO_KEY=<장형진에게 받은 JavaScript 키>" > .env
echo "VITE_USE_MOCK=false" >> .env
npm ci && npm run build        # ~/app/frontend/dist 생성
```

## 4. 서비스 등록 (재부팅해도 자동 실행)
```bash
sudo tee /etc/systemd/system/wonju.service > /dev/null <<'EOF'
[Unit]
Description=Wonju Travel Planner
After=network.target

[Service]
User=root
WorkingDirectory=/home/ubuntu/app/backend
ExecStart=/home/ubuntu/app/backend/.venv/bin/uvicorn main:app --host 0.0.0.0 --port 80
Restart=always

[Install]
WantedBy=multi-user.target
EOF
sudo systemctl daemon-reload
sudo systemctl enable --now wonju
```

## 5. 확인 → 팀에 공유
- `http://<IP>/api/regions` → JSON 나오면 성공
- `http://<IP>/` → 프론트 화면 (dist 빌드했을 때만)
- **장형진에게 `http://<IP>` 전달** → 카카오 개발자 콘솔 > 플랫폼 > Web 사이트 도메인에 등록해야 지도가 뜸
- 로그: `sudo journalctl -u wonju -f`

## 업데이트할 때
```bash
cd ~/app && git pull
cd frontend && npm ci && npm run build      # 프론트 바뀌었을 때
sudo systemctl restart wonju
```
> 프론트 빌드 전에 서비스를 먼저 켰다면, 빌드 후 `restart` 해야 화면이 붙는다 (서버 시작 시 dist 존재 여부를 확인함).
