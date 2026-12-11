# app/ : Flask 웹 앱

게시판 화면과 JSON API를 담당합니다. **과제 5. 구현할 웹 기능**에 해당합니다.

| 경로 | 내용 |
| --- | --- |
| `__init__.py` | 앱 팩토리 `create_app()` |
| `routes/pages.py` | HTML 화면: 홈 피드 `/`, 게시글 상세 `/posts/<id>` (작성 화면은 Day 1) |
| `routes/api.py` | `/api/...` JSON API (과제 필수 API 6개) |
| `templates/` | Jinja 템플릿. `base.html`에 공통 레이아웃과 면책 문구 |
| `static/` | CSS, JS (챗봇 팝업) |
| `dummy_data.py` | 스캐폴딩용 더미 게시글, 키워드, 마켓 시세와 화면용 헬퍼(날짜 묶기, 인기순, 스파크라인) |
| `store.py` | 임시 인메모리 저장소. 댓글과 호재/악재 반응을 메모리에 저장 (재시작하면 초기화). Day 1에 `db/`로 교체 |

규칙: 라우트는 얇게 유지합니다. DB 접근은 `db/`, AI 로직은 `rag/`, `mcp_server/`, `agent/`에서 가져다 씁니다.
