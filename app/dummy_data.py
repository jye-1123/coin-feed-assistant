"""홈 화면 예시용 더미 데이터.

실제 데이터는 collector/가 수집해 db/에 저장합니다 (Day 1~2).
게시글 필드는 과제의 게시글 구조(id, title, body, author, tags, comments, created_at)에
코인 피드용 필드를 더한 형태입니다.

- summary: LLM이 만든 한국어 요약 (피드에 2~3줄로 보임)
- sentiment: bullish(호재) / bearish(악재) / neutral(중립)
- coins: 관련 코인 심볼 (필터와 코인 칩에 사용)
- reactions: 사용자 반응 수 {"bullish": 호재 반응, "bearish": 악재 반응}
- is_ai_summary: 원문을 AI가 번역·요약했으면 True
- source, source_url, original_lang: 출처와 원문 링크
"""
from collections import Counter
from datetime import datetime

_BODY = "(더미) 원문 기사를 한국어로 번역·요약한 본문이 들어갈 자리입니다."


def _post(id, created_at, title, summary, coins, tags, sentiment, reactions, comments=(), *,
          author="collector", source="Example News", original_lang="en", must_see=False):
    return {
        "id": id,
        "title": title,
        "summary": summary,
        "body": _BODY if author == "collector" else summary,
        "author": author,
        "tags": tags,
        "coins": coins,
        "sentiment": sentiment,
        "reactions": {"bullish": reactions[0], "bearish": reactions[1]},
        "is_ai_summary": author == "collector",
        "must_see": must_see,
        "source": source if author == "collector" else None,
        "source_url": f"https://example.com/news/{id}" if author == "collector" else None,
        "original_lang": original_lang,
        "comments": [
            {"author": a, "body": b, "created_at": t} for a, b, t in comments
        ],
        "created_at": created_at,
    }


DUMMY_POSTS = [
    _post(1, "2026-12-11T14:30:00",
          "비트코인 현물 ETF, 5거래일 연속 순유입",
          "미국 비트코인 현물 ETF에 5거래일 연속 자금이 들어왔다. 누적 순유입은 약 9억 달러다. "
          "시장에서는 가격 조정 구간에서도 기관 수요가 이어지고 있다는 해석이 나온다. "
          "다만 유입 규모는 지난주보다 줄어 추세 전환으로 보기엔 이르다는 의견도 있다.",
          ["BTC"], ["ETF", "기관"], "bullish", (264, 31),
          [("student02", "유입 규모가 지난주보다 줄어든 건 확인해봐야 할 듯.", "2026-12-11T14:40:00")],
          must_see=True),
    _post(2, "2026-12-11T14:22:00",
          "이더리움 현물 ETF도 이틀 연속 유입",
          "이더리움 현물 ETF에 이틀 연속 순유입이 기록됐다. 규모는 크지 않지만 지난주 유출 흐름이 멈췄다는 점에서 의미가 있다는 평가다.",
          ["ETH"], ["ETF"], "bullish", (120, 18), must_see=True),
    _post(3, "2026-12-11T13:05:00",
          "대형 거래소 해킹 의혹, 일부 코인 출금 일시 중단",
          "한 해외 거래소가 이상 출금을 감지해 일부 코인 출금을 멈췄다. 거래소는 고객 자산이 안전하다고 밝혔지만 피해 규모는 조사 중이다. "
          "출금 재개 시점은 아직 공지되지 않았다.",
          ["BTC", "ETH", "XRP"], ["거래소", "보안"], "bearish", (12, 340),
          [("student05", "공지 원문도 같이 보면 좋겠네요.", "2026-12-11T13:20:00"),
           ("student01", "출금 재개 일정 나오면 알려주세요.", "2026-12-11T13:25:00"),
           ("student07", "이런 뉴스 나올 때마다 콜드월렛 생각나네요.", "2026-12-11T13:40:00")],
          must_see=True),
    _post(4, "2026-12-11T11:48:00",
          "솔라나 기반 밈코인 거래량, 하루 새 두 배",
          "솔라나 탈중앙 거래소의 밈코인 거래량이 하루 만에 두 배로 늘었다. 네트워크 수수료도 함께 올랐다.",
          ["SOL"], ["밈코인", "DEX"], "bullish", (88, 40)),
    _post(5, "2026-12-11T10:15:00",
          "美 연준 위원 \"금리 인하 서두를 필요 없다\"",
          "연준 위원이 추가 금리 인하에 신중한 입장을 밝혔다. 발언 직후 위험자산 투자 심리가 다소 위축됐고 비트코인은 1% 가량 밀렸다.",
          ["BTC"], ["매크로", "금리"], "bearish", (20, 156)),
    _post(6, "2026-12-11T09:30:00",
          "이더리움 네트워크 수수료 한 달 만에 최고",
          "디파이 거래가 늘며 이더리움 가스비가 한 달 만에 최고 수준으로 올랐다. 레이어2로 옮기는 거래도 함께 늘었다.",
          ["ETH"], ["DeFi", "수수료"], "neutral", (35, 29)),
    _post(7, "2026-12-11T08:10:00",
          "BTC 단기 반등 시나리오 정리",
          "지지선과 거래량 기준으로 단기 반등 가능성을 정리했습니다. 1억 4천만 원 선을 지키면 반등, 이탈하면 추가 조정으로 봅니다.",
          ["BTC"], ["분석"], "bullish", (45, 22),
          [("student04", "거래량 기준은 어떤 지표 보셨나요?", "2026-12-11T08:30:00")],
          author="student03", original_lang="ko"),
    _post(8, "2026-12-10T22:40:00",
          "리플, 국제 송금 파트너사 추가 발표",
          "리플이 아시아 지역 송금 파트너사를 추가했다고 밝혔다. 발표 직후 XRP 거래량이 늘었다.",
          ["XRP"], ["제휴"], "bullish", (130, 25)),
    _post(9, "2026-12-10T19:05:00",
          "美 11월 소비자물가 예상치 부합",
          "미국 11월 소비자물가지수가 시장 예상치와 같게 나왔다. 코인 시장은 큰 변동 없이 보합세를 보였다.",
          ["BTC", "ETH"], ["매크로", "CPI"], "neutral", (40, 38)),
    _post(10, "2026-12-10T16:20:00",
          "대형 고래 지갑, 비트코인 1만 개 거래소로 이체",
          "온체인 데이터에 따르면 한 대형 지갑이 비트코인 1만 개를 거래소로 옮겼다. 매도 물량이 될 수 있다는 우려가 나온다.",
          ["BTC"], ["온체인", "고래"], "bearish", (15, 210)),
]

# 키워드로 보는 이슈 (롤링 바)
DUMMY_KEYWORDS = [
    {"keyword": "ETF 자금 유입", "headline": "비트코인·이더리움 현물 ETF 동반 순유입", "post_id": 1},
    {"keyword": "거래소 보안", "headline": "해외 거래소 해킹 의혹, 일부 출금 중단", "post_id": 3},
    {"keyword": "금리", "headline": "연준 위원 \"인하 서두를 필요 없다\"", "post_id": 5},
]

# 관심 코인 (로그인 기능이 없으므로 고정 더미)
DUMMY_WATCHLIST = ["BTC", "ETH"]

# 마켓: 원화 시세와 최근 24개 시점 가격 (차트용)
DUMMY_MARKET = [
    {"symbol": "BTC", "name": "비트코인", "price": 142_350_000, "change_pct": 1.8,
     "series": [139.2, 139.8, 139.5, 140.1, 140.6, 140.2, 139.9, 140.8, 141.3, 141.0, 141.6, 141.2,
                140.9, 141.5, 142.0, 141.8, 142.4, 142.1, 141.7, 142.2, 142.6, 142.3, 142.1, 142.35]},
    {"symbol": "ETH", "name": "이더리움", "price": 5_120_000, "change_pct": 0.6,
     "series": [5.08, 5.07, 5.09, 5.10, 5.06, 5.05, 5.08, 5.11, 5.12, 5.10, 5.09, 5.11,
                5.13, 5.12, 5.10, 5.11, 5.13, 5.14, 5.12, 5.11, 5.12, 5.13, 5.12, 5.12]},
    {"symbol": "XRP", "name": "리플", "price": 3_215, "change_pct": 3.4,
     "series": [3.10, 3.11, 3.09, 3.12, 3.13, 3.12, 3.14, 3.15, 3.14, 3.16, 3.17, 3.16,
                3.18, 3.19, 3.18, 3.20, 3.19, 3.21, 3.22, 3.20, 3.21, 3.22, 3.21, 3.215]},
    {"symbol": "SOL", "name": "솔라나", "price": 298_400, "change_pct": -2.1,
     "series": [305, 304, 306, 303, 302, 303, 301, 300, 302, 301, 299, 300,
                298, 299, 297, 298, 299, 297, 296, 298, 297, 299, 298, 298.4]},
    {"symbol": "DOGE", "name": "도지코인", "price": 512, "change_pct": -0.8,
     "series": [516, 517, 515, 516, 514, 515, 516, 514, 513, 514, 515, 513,
                512, 513, 514, 512, 511, 512, 513, 511, 512, 513, 512, 512]},
]

SENTIMENT_LABELS = {"bullish": "호재", "bearish": "악재", "neutral": "중립"}
_WEEKDAYS = "월화수목금토일"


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


def group_by_date(posts, today="2026-12-11"):
    """최신순 게시글을 날짜별로 묶습니다. [(라벨, [게시글...]), ...]"""
    groups = {}
    for post in sorted(posts, key=lambda p: p["created_at"], reverse=True):
        day = post["created_at"][:10]
        groups.setdefault(day, []).append(post)
    result = []
    for day, items in groups.items():
        d = datetime.fromisoformat(day)
        label = f"{d.year}년 {d.month}월 {d.day}일 {_WEEKDAYS[d.weekday()]}요일"
        if day == today:
            label = "오늘, " + label
        result.append((label, items))
    return result


def popular_posts(posts, limit=4):
    """반응(호재+악재)과 댓글 수가 많은 순."""
    def score(p):
        return p["reactions"]["bullish"] + p["reactions"]["bearish"] + len(p["comments"]) * 10
    return sorted(posts, key=score, reverse=True)[:limit]


def mentioned_coins(posts):
    """게시글에 많이 언급된 코인 순서."""
    return [coin for coin, _ in Counter(c for p in posts for c in p["coins"]).most_common()]


def sparkline_points(series, width=100, height=32, pad=2):
    """가격 시리즈를 SVG polyline points 문자열로 바꿉니다 (차트 라이브러리 없이)."""
    low, high = min(series), max(series)
    span = (high - low) or 1
    step = (width - pad * 2) / (len(series) - 1)
    return " ".join(
        f"{pad + i * step:.1f},{pad + (high - v) / span * (height - pad * 2):.1f}"
        for i, v in enumerate(series)
    )
