# rag/ : 검색 증강 생성

게시글을 검색해서 LLM 답변의 근거로 씁니다. **과제 7. RAG 구현**에 해당합니다. (아직 구현 전)

```text
게시글(제목, 본문, 태그, 댓글) → 문서 변환 → chunk 분할 → embedding → Chroma 저장
질문 → embedding → top-k 검색 → context 구성 → LLM → 출처(게시글 ID, 제목) 포함 답변
```

예정 파일: `documents.py` (게시글 → 문서), `chunking.py`, `index.py` (embedding + Chroma), `ask.py` (검색 + 답변)

규칙
- 임베딩 모델은 한 번 정하면 바꾸지 않습니다. 바꾸면 전체 재색인이 필요합니다.
- 유사도가 기준보다 낮으면 "근거가 부족하다"고 답합니다.
- 정확한 숫자(시세, 개수)는 RAG가 아니라 `mcp_server/`의 tool로 답합니다.
