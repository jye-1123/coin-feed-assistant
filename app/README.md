# app/ : Flask 웹 앱

게시판 화면과 JSON API를 담당합니다. **과제 5. 구현할 웹 기능**에 해당합니다.

| 경로 | 내용 |
| --- | --- |
| `__init__.py` | 앱 팩토리 `create_app()` |
| `routes/pages.py` | HTML 화면 (홈 피드, 이후 상세/작성) |
| `routes/api.py` | `/api/...` JSON API (과제 필수 API 6개) |
| `templates/` | Jinja 템플릿. `base.html`에 공통 레이아웃과 면책 문구 |
| `static/` | CSS, JS (챗봇 팝업) |
| `dummy_data.py` | 스캐폴딩용 더미 게시글. Day 1에 DB로 바꾸면 삭제 |

규칙: 라우트는 얇게 유지합니다. DB 접근은 `db/`, AI 로직은 `rag/`, `mcp_server/`, `agent/`에서 가져다 씁니다.
