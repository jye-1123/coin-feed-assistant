# rag/ : 검색 증강 생성

게시글을 검색해서 LLM 답변의 근거로 씁니다. **과제 7. RAG 구현**에 해당합니다. LangChain 없이 직접 구현합니다. 단계별 설명은 [docs/rag/](../docs/rag/README.md).

```text
게시글(제목, 본문, 태그, 댓글) → 문서 변환 → chunk 분할 → embedding → Chroma 저장
질문 → embedding → top-k 검색 → context 구성 → LLM → 출처(게시글 ID, 제목) 포함 답변
```

| 파일 | 역할 | 상태 |
| --- | --- | --- |
| `aliases.py` | 코인 별칭 정규화 (ETH = 이더리움 = Ethereum) | 완료 |
| `documents.py` | 게시글 → Document(text + metadata) | 완료 |
| `chunking.py` | Document → chunk | 예정 |
| `embedding.py`, `index.py` | 임베딩 API + Chroma 저장 | 예정 |
| `ask.py` | 검색 + 인용 답변 | 예정 |

규칙
- 임베딩 모델은 한 번 정하면 바꾸지 않습니다. 바꾸면 전체 재색인이 필요합니다.
- 유사도가 기준보다 낮으면 "근거가 부족하다"고 답합니다.
- 정확한 숫자(시세, 개수)는 RAG가 아니라 `mcp_server/`의 tool로 답합니다.
