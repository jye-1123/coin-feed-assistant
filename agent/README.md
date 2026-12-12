# agent/ : 요청 판단과 도구 선택

사용자 요청을 분류하고, RAG와 MCP tool 중 무엇을 쓸지 정해 여러 단계로 답을 만듭니다. **과제 9. Agent 구현**과 **10. 통합 시나리오**에 해당합니다. (아직 구현 전)

```text
요청 이해 → 유형 분류 → tool 선택 → 실행 → 결과 확인 → (필요하면 반복) → 최종 답변
```

필수 안전장치
- 최대 반복 횟수
- 같은 tool을 같은 입력으로 반복 호출 금지
- tool 실패 시 실패 이유를 답변에 반영
- 최종 답변에 사용한 tool 목록 표시
- 실행 과정 로그 저장 (`logs/`)

요청 유형과 예시는 [docs/architecture.md](../docs/architecture.md#agent-요청-유형)를 보세요.

예정 파일: `classifier.py`, `runner.py` (루프와 안전장치), `prompts.py`, `check_draft.py` ("AI로 점검")
