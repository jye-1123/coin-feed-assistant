# data/seed/ : 게시글 seed data

**과제 4. 최종 결과물**의 "게시글 seed data 30개 이상"에 해당합니다.

- `posts.json`: **더미 게시글 33개** (코인 뉴스 요약 26개 + 사용자 분석·질문글 7개). 실제 기사가 아니며, 출처 "Example News (더미)"와 `example.com` 링크도 예시입니다.
- 구성: 호재/악재/중립 골고루, 2026-12-05 ~ 12-11, 댓글 있는 글 포함 (댓글 요약, 운영자 보조 테스트용. 3번 글은 댓글 5개로 논쟁 흐름 예시).
- 앱이 시작될 때 DB가 비어 있으면 자동으로 들어갑니다 (`db/seed.py`).

필드 (`db/seed.py`가 읽음):

| 필드 | 설명 |
| --- | --- |
| title, summary, body, author, tags, coins, sentiment, created_at | 게시글 기본 정보 |
| reactions | `[호재 반응 수, 악재 반응 수]` |
| featured | "지금 꼭 봐야 할 소식"에 노출 |
| source, source_url, original_lang | 수집 글의 출처 (사용자 글은 없음) |
| comments | `[{author, body, created_at}]` |
