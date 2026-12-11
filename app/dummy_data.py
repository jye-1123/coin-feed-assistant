"""홈 화면 예시용 더미 게시글.

실제 데이터는 collector/가 수집해 db/에 저장합니다 (Day 1~2).
필드는 과제의 게시글 구조(id, title, body, author, tags, comments, created_at)에
코인 피드용 필드(summary, sentiment, source, source_url, original_lang)를 더한 형태입니다.
"""

DUMMY_POSTS = [
    {
        "id": 1,
        "title": "비트코인 현물 ETF, 5일 연속 순유입",
        "summary": "미국 비트코인 현물 ETF에 5거래일 연속 자금이 들어왔다. 기관 수요가 이어진다는 해석이 나온다.",
        "body": "(더미) 원문 기사를 한국어로 번역·요약한 본문이 들어갈 자리입니다.",
        "author": "collector",
        "tags": ["BTC", "ETF"],
        "sentiment": "bullish",
        "source": "Example News",
        "source_url": "https://example.com/news/1",
        "original_lang": "en",
        "comments": [
            {"author": "student02", "body": "유입 규모가 지난주보다 줄어든 건 확인해봐야 할 듯.", "created_at": "2026-12-11T10:05:00"}
        ],
        "created_at": "2026-12-11T09:30:00",
    },
    {
        "id": 2,
        "title": "이더리움 네트워크 수수료 급등, 디파이 거래 증가 영향",
        "summary": "디파이 거래량이 늘며 이더리움 가스비가 한 달 만에 최고 수준으로 올랐다.",
        "body": "(더미) 원문 기사를 한국어로 번역·요약한 본문이 들어갈 자리입니다.",
        "author": "collector",
        "tags": ["ETH", "DeFi"],
        "sentiment": "neutral",
        "source": "Example News",
        "source_url": "https://example.com/news/2",
        "original_lang": "en",
        "comments": [],
        "created_at": "2026-12-11T09:00:00",
    },
    {
        "id": 3,
        "title": "대형 거래소 해킹 의혹, 일부 출금 일시 중단",
        "summary": "한 해외 거래소가 이상 출금을 감지해 일부 코인 출금을 멈췄다. 피해 규모는 조사 중이다.",
        "body": "(더미) 원문 기사를 한국어로 번역·요약한 본문이 들어갈 자리입니다.",
        "author": "collector",
        "tags": ["거래소", "보안"],
        "sentiment": "bearish",
        "source": "Example News",
        "source_url": "https://example.com/news/3",
        "original_lang": "en",
        "comments": [
            {"author": "student05", "body": "공지 원문도 같이 보면 좋겠네요.", "created_at": "2026-12-11T08:50:00"},
            {"author": "student01", "body": "출금 재개 일정 나오면 알려주세요.", "created_at": "2026-12-11T08:55:00"},
        ],
        "created_at": "2026-12-11T08:30:00",
    },
    {
        "id": 4,
        "title": "솔라나 기반 밈코인 거래량 하루 새 두 배",
        "summary": "솔라나 탈중앙 거래소의 밈코인 거래량이 하루 만에 두 배로 늘었다.",
        "body": "(더미) 원문 기사를 한국어로 번역·요약한 본문이 들어갈 자리입니다.",
        "author": "collector",
        "tags": ["SOL", "밈코인"],
        "sentiment": "bullish",
        "source": "Example News",
        "source_url": "https://example.com/news/4",
        "original_lang": "en",
        "comments": [],
        "created_at": "2026-12-11T08:00:00",
    },
    {
        "id": 5,
        "title": "美 연준 위원 \"금리 인하 서두를 필요 없다\"",
        "summary": "연준 위원이 추가 인하에 신중한 입장을 밝혀 위험자산 투자 심리가 다소 위축됐다.",
        "body": "(더미) 원문 기사를 한국어로 번역·요약한 본문이 들어갈 자리입니다.",
        "author": "collector",
        "tags": ["매크로", "금리"],
        "sentiment": "bearish",
        "source": "Example News",
        "source_url": "https://example.com/news/5",
        "original_lang": "en",
        "comments": [],
        "created_at": "2026-12-11T07:30:00",
    },
    {
        "id": 6,
        "title": "BTC 단기 반등 시나리오 정리 (사용자 분석글)",
        "summary": "지지선과 거래량 기준으로 단기 반등 가능성을 정리한 사용자 작성 글.",
        "body": "(더미) 사용자가 직접 쓴 분석글 본문입니다. 'AI로 점검' 시나리오의 예시가 됩니다.",
        "author": "student03",
        "tags": ["BTC", "분석"],
        "sentiment": "bullish",
        "source": None,
        "source_url": None,
        "original_lang": "ko",
        "comments": [],
        "created_at": "2026-12-11T07:00:00",
    },
]

SENTIMENT_LABELS = {"bullish": "호재", "bearish": "악재", "neutral": "중립"}


def sentiment_summary(posts):
    """호재/악재/중립 개수와 비율. 실제로는 MCP tool get_sentiment_stats가 계산합니다."""
    counts = {key: 0 for key in SENTIMENT_LABELS}
    for post in posts:
        counts[post["sentiment"]] += 1
    total = sum(counts.values()) or 1
    return {
        "counts": counts,
        "ratio": {key: round(value * 100 / total) for key, value in counts.items()},
        "total": sum(counts.values()),
    }
