# mcp_server/ : MCP tool

게시판 기능을 AI가 호출할 수 있는 tool로 노출합니다. **과제 8. MCP 구현**에 해당합니다. (아직 구현 전)

| Tool | 역할 |
| --- | --- |
| `search_posts` | 키워드, 태그(코인), 기간, 감성으로 검색 |
| `get_post` | ID로 본문과 댓글 조회 |
| `suggest_tags` | 제목·본문으로 태그 추천 |
| `detect_duplicate` | 새 글과 비슷한 기존 글 찾기 |
| `summarize_thread` | 글 + 댓글 요약 |
| `get_price` | 코인 현재가, 변동률 |
| `get_sentiment_stats` | 기간별 호재/악재/중립 비율 |

필수: 모든 tool에 **입력값 검증, 오류 응답, 호출 로그**. 실제 MCP 클라이언트 연결이 안 돼도 `tests/`나 로컬 스크립트로 요청/응답을 확인할 수 있어야 합니다.

예정 파일: `server.py` (MCP 서버 진입점), `tools/` (tool별 구현), `validation.py`, `logging.py`
