# collector/ : 뉴스·시세 수집

30분마다 뉴스와 시세를 모아 게시글로 만드는 배치 작업입니다. (아직 구현 전)

```text
RSS / 무료 뉴스 API → URL 기준 중복 제거 → LLM 번역·요약 → 호재/악재/중립 분류 → db/ 저장 → rag/ 색인
시세 API → prices 테이블
```

과제 매핑: **6. 게시판 데이터** (게시글을 계속 채우는 공급원). 과제 필수 범위는 아니어서 seed data로 먼저 시작하고, Day 2 이후 RSS 하나부터 붙입니다.

예정 파일: `sources.py` (수집 대상), `fetch_news.py`, `fetch_prices.py`, `process.py` (번역·요약·분류), `scheduler.py`
