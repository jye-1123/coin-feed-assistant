# 개발 환경 설정 (Docker Desktop, Windows)

패키지는 로컬 PC에 설치하지 않고 **Docker 이미지 하나 안에서만** 관리합니다.
필요한 패키지 목록은 [requirements.txt](../requirements.txt)에 있고, 이미지를 빌드할 때 한 번에 설치됩니다.

## 준비

1. Docker Desktop을 설치하고 실행합니다. (WSL 2 백엔드 권장)
2. 레포를 받습니다.

```powershell
git clone https://github.com/jye-1123/coin-feed-assistant.git
cd coin-feed-assistant
```

3. 환경 변수 파일을 만들고 API 키를 채웁니다. `.env`는 커밋되지 않고, 이미지에도 들어가지 않습니다.

```powershell
Copy-Item .env.example .env
notepad .env
```

## 실행

```powershell
docker compose up --build      # 처음 한 번, 또는 requirements.txt를 바꿨을 때
docker compose up              # 그다음부터
docker compose up -d           # 백그라운드로 실행
```

브라우저에서 http://localhost:5000 을 엽니다. 종료는 `Ctrl+C` 또는 `docker compose down`.

## 자주 쓰는 명령

```powershell
docker compose exec web pytest                 # 테스트
docker compose exec web python                 # 컨테이너 안 파이썬 (LLM 호출 실험 등)
docker compose exec web bash                   # 컨테이너 셸
docker compose logs -f web                     # 로그 보기
docker compose build                           # 패키지 추가 후 이미지 다시 빌드
docker compose down -v                         # 컨테이너와 DB/Chroma 데이터 볼륨까지 삭제 (주의)
```

## 구조 설명

| 항목 | 내용 |
| --- | --- |
| `Dockerfile` | Python 3.12 이미지에 `requirements.txt`를 설치합니다. 코드보다 먼저 설치해서 코드만 바뀌면 빌드가 빠릅니다 |
| `docker-compose.yml` | 포트 5000, `.env` 주입, 소스 폴더 마운트, 데이터 볼륨 2개 |
| 소스 마운트 (`.:/app`) | PC에서 코드를 고치면 컨테이너에 바로 반영되고, Flask debug 모드가 자동 재시작합니다 |
| `db-data` 볼륨 | SQLite 파일 (`/data/db/coin_feed.db`) |
| `chroma-data` 볼륨 | Chroma 벡터 저장소 (`/data/chroma`) |
| `.dockerignore` | `.env`, `*.db`, `chroma/` 등을 이미지에서 뺍니다 |

## 패키지를 추가할 때

1. `requirements.txt`에 한 줄 추가 (어느 단계에서 쓰는지 주석으로 표시)
2. `docker compose build` 후 `docker compose up`

## 문제 해결

- **포트 5000이 이미 사용 중**: `docker-compose.yml`의 `"5000:5000"`을 `"5001:5000"`으로 바꾸고 http://localhost:5001 로 접속합니다.
- **코드를 고쳐도 반영이 안 됨**: Docker Desktop 설정에서 레포가 있는 드라이브의 파일 공유가 허용됐는지 확인합니다. 레포를 WSL 안(`\\wsl$\...`)에 두면 반영이 더 빠르고 안정적입니다.
- **회사/학교 네트워크에서 빌드 중 SSL 오류**: 프록시가 인증서를 바꾸는 환경입니다. 집 네트워크에서 빌드하거나, 해당 네트워크의 CA 인증서를 이미지에 추가해야 합니다.
