# collector/ : 뉴스 수집

코인 뉴스 RSS를 받아 게시글로 저장하고, 새 글을 Chroma에 색인하는 배치 작업입니다.
과제 매핑: **6. 게시판 데이터** (게시글을 계속 채우는 공급원, 게시글 30개 이상).

```text
RSS 3개 (sources.py)
  → 받기·파싱 (fetch_news.py: requests + feedparser)
  → 다듬기 (normalize.py: URL 정규화, HTML 제거, 300자 발췌, KST 변환, 태그)
  → 코인 찾기 (rag/aliases.py find_coins 재사용)
  → 저장 (store.py: source_url 기준 중복 제거)
  → 증분 색인 (rag/index.py run_index: 해시가 같은 chunk는 임베딩 API를 다시 부르지 않음)
```

| 파일 | 내용 |
| --- | --- |
| `sources.py` | 수집할 RSS 목록 (CoinDesk, Decrypt, CryptoSlate). 바꾸려면 여기만 고침 |
| `normalize.py` | 네트워크·DB 없는 순수 함수 (테스트하기 쉬움) |
| `fetch_news.py` | 피드 다운로드와 파싱 → `NewsItem` 목록. 실패는 `FeedError` |
| `store.py` | `NewsItem` → `posts` 테이블. 이미 있는 URL은 건너뜀 |
| `run.py` | 한 번 실행 (`run_once`). 나중에 30분 스케줄러가 이 함수를 부름 |

## 실행

```powershell
docker compose exec web python -m collector.run             # 수집 + 색인
docker compose exec web python -m collector.run --no-index  # 수집만
docker compose exec web python -m collector.run --fake      # 색인을 가짜 임베딩으로 (키 불필요)
```

결과는 화면과 `logs/collector.log`에 남습니다.

## 지키는 것

- **본문 전문은 저장하지 않습니다.** RSS `<description>`을 300자 안에서 자른 발췌, 제목, 원문 링크만 씁니다. 일부 피드가 주는 `content:encoded`(전문)는 일부러 읽지 않습니다.
- 약관에서 자동 수집·AI 활용을 명시적으로 금지한 매체(예: Cointelegraph)는 넣지 않습니다.
- 피드 하나가 실패해도 나머지는 계속 수집합니다. 색인이 실패해도 저장한 글은 남고, 다음 실행 때 해시 비교로 따라잡습니다.
- 아직 번역·요약·호재/악재 분류를 하지 않습니다. 그래서 글은 영어 원문이고 감성은 `neutral`입니다 (다음 단계).
