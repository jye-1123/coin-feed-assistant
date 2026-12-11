"""HTML 화면 라우트."""
from flask import Blueprint, abort, render_template, request

from app import store
from app.dummy_data import (
    DUMMY_KEYWORDS,
    DUMMY_MARKET,
    DUMMY_WATCHLIST,
    group_by_date,
    mentioned_coins,
    popular_posts,
    sentiment_summary,
    sparkline_points,
)

bp = Blueprint("pages", __name__)


@bp.app_template_filter("sparkline")
def sparkline_filter(series, width=100, height=32):
    return sparkline_points(series, width, height)


@bp.app_template_filter("hhmm")
def hhmm_filter(iso):
    return iso[11:16]


@bp.app_template_filter("krw")
def krw_filter(value):
    return f"{value:,.0f}"


@bp.get("/")
def index():
    posts = store.list_posts()
    return render_template(
        "index.html",
        groups=group_by_date(posts),
        must_see=[p for p in posts if p["must_see"]][:3],
        popular=popular_posts(posts),
        keywords=DUMMY_KEYWORDS,
        coins=mentioned_coins(posts),
        watchlist=DUMMY_WATCHLIST,
        market=DUMMY_MARKET,
        sentiment=sentiment_summary(posts),
    )


@bp.get("/posts/<int:post_id>")
def post_detail(post_id: int):
    post = store.get_post(post_id)
    if post is None:
        abort(404)
    sort = request.args.get("sort", "latest")
    comments = sorted(post["comments"], key=lambda c: c["created_at"], reverse=(sort != "oldest"))
    return render_template("post_detail.html", post=post, comments=comments, sort=sort)
