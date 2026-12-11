"""JSON API 라우트.

과제 필수 API 중 아직 구현되지 않은 것은 501을 돌려줍니다.
- GET  /api/posts               게시글 목록 (지금은 더미 데이터)
- GET  /api/posts/<id>          게시글 상세 (지금은 더미 데이터)
- POST /api/posts               Day 1
- POST /api/posts/<id>/comments Day 1
- POST /api/rag/ask             Day 3
- POST /api/agent/run           Day 5
"""
from flask import Blueprint, jsonify

from app.dummy_data import DUMMY_POSTS

bp = Blueprint("api", __name__)


def _not_implemented(day: str):
    return jsonify({"error": "not_implemented", "planned": day}), 501


@bp.get("/posts")
def list_posts():
    return jsonify(DUMMY_POSTS)


@bp.get("/posts/<int:post_id>")
def get_post(post_id: int):
    post = next((p for p in DUMMY_POSTS if p["id"] == post_id), None)
    if post is None:
        return jsonify({"error": "not_found"}), 404
    return jsonify(post)


@bp.post("/posts")
def create_post():
    return _not_implemented("Day 1")


@bp.post("/posts/<int:post_id>/comments")
def create_comment(post_id: int):
    return _not_implemented("Day 1")


@bp.post("/rag/ask")
def rag_ask():
    return _not_implemented("Day 3")


@bp.post("/agent/run")
def agent_run():
    return _not_implemented("Day 5")
