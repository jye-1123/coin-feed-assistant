"""HTML 화면 라우트 (과제 5. 필수 화면)."""
from flask import Blueprint, abort, render_template, request

from app.dummy_data import (
    DUMMY_KEYWORDS,
    DUMMY_WATCHLIST,
    group_by_date,
    mentioned_coins,
    popular_posts,
    sentiment_summary,
)
from app.market import MARKET_COINS
from db import repository as repo

bp = Blueprint("pages", __name__)


@bp.app_template_filter("hhmm")
def hhmm_filter(iso):
    return iso[11:16]


@bp.app_template_filter("krw")
def krw_filter(value):
    return f"{value:,.0f}"


@bp.get("/")
def index():
    """게시글 목록 화면 (홈 피드)."""
    posts = [repo.post_to_dict(p, with_comments=False) for p in repo.list_posts()]
    today = repo.now_kst().date().isoformat()
    return render_template(
        "index.html",
        groups=group_by_date(posts, today=today),
        today=today,
        must_see=[p for p in posts if p["must_see"]][:3] or posts[:3],
        popular=popular_posts(posts),
        keywords=DUMMY_KEYWORDS,
        coins=mentioned_coins(posts),
        watchlist=DUMMY_WATCHLIST,
        sentiment=sentiment_summary(posts),
    )


@bp.get("/market")
def market():
    """마켓 탭: 위쪽 시세표(우리 API가 업비트에서 받아옴) + 아래쪽 TradingView 차트 위젯.

    시세 숫자는 static/js/market.js가 /api/market/tickers를 5초마다 불러 채웁니다.
    서버는 코인 목록만 넘겨서, 업비트가 느려도 화면 뼈대는 바로 뜨게 합니다.
    """
    return render_template("market.html", coins=MARKET_COINS)


@bp.get("/posts/new")
def post_new():
    """게시글 작성 화면."""
    return render_template("post_new.html")


@bp.get("/posts/<int:post_id>")
def post_detail(post_id: int):
    """게시글 상세 화면."""
    post = repo.get_post(post_id)
    if post is None:
        abort(404)
    post = repo.post_to_dict(post)
    sort = request.args.get("sort", "latest")
    comments = sorted(post["comments"], key=lambda c: c["created_at"], reverse=(sort != "oldest"))
    return render_template("post_detail.html", post=post, comments=comments, sort=sort)
