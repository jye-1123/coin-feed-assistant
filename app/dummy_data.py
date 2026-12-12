"""홈 화면용 더미 데이터(키워드, 관심 코인, 마켓 시세)와 화면 헬퍼.

게시글은 이제 DB(db/)에 있고, 시드는 data/seed/posts.json입니다.
마켓 시세는 수집 단계(Day 2 이후)에서 prices 테이블로 옮깁니다.
헬퍼 함수는 db.repository.post_to_dict()가 만든 dict를 받습니다.
"""
from collections import Counter
from datetime import datetime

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
        return p["reactions"]["bullish"] + p["reactions"]["bearish"] + p["comment_count"] * 10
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
