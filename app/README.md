# app/ : Flask 웹 앱

게시판 화면과 JSON API를 담당합니다. **과제 5. 구현할 웹 기능**에 해당합니다.

| 경로 | 내용 |
| --- | --- |
| `__init__.py` | 앱 팩토리 `create_app()` |
| `routes/pages.py` | HTML 화면: 홈 피드 `/`, 게시글 상세 `/posts/<id>`, 글쓰기 `/posts/new` |
| `routes/api.py` | `/api/...` JSON API (과제 필수 API 6개) |
| `templates/` | Jinja 템플릿. `base.html`에 공통 레이아웃과 면책 문구 |
| `static/` | CSS, JS (챗봇 팝업) |
| `dummy_data.py` | 아직 더미인 키워드 이슈, 관심 코인, 마켓 시세와 화면용 헬퍼(날짜 묶기, 인기순, 스파크라인) |

게시글·댓글·반응은 `db/`(SQLite)에 저장됩니다.

규칙: 라우트는 얇게 유지합니다. DB 접근은 `db/`, AI 로직은 `rag/`, `mcp_server/`, `agent/`에서 가져다 씁니다.
