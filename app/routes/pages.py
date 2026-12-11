"""HTML 화면 라우트 (목록/상세/작성 화면은 Day 1에 추가)."""
from flask import Blueprint, render_template

from app.dummy_data import DUMMY_POSTS, sentiment_summary

bp = Blueprint("pages", __name__)


@bp.get("/")
def index():
    posts = sorted(DUMMY_POSTS, key=lambda p: p["created_at"], reverse=True)
    return render_template("index.html", posts=posts, sentiment=sentiment_summary(DUMMY_POSTS))
