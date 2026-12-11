"""JSON API 라우트.

- GET  /api/posts                    게시글 목록 (더미 데이터)
- GET  /api/posts/<id>               게시글 상세 (더미 데이터)
- POST /api/posts                    Day 1
- POST /api/posts/<id>/comments      댓글 작성 (임시: 메모리 저장)
- POST /api/posts/<id>/reactions     호재/악재 반응 (임시: 메모리 저장)
- POST /api/rag/ask                  Day 3
- POST /api/agent/run                Day 5
"""
from flask import Blueprint, jsonify, request

from app import store

bp = Blueprint("api", __name__)


def _not_implemented(day: str):
    return jsonify({"error": "not_implemented", "planned": day}), 501


def _post_or_404(post_id):
    post = store.get_post(post_id)
    if post is None:
        return None, (jsonify({"error": "not_found"}), 404)
    return post, None


@bp.get("/posts")
def list_posts():
    return jsonify(store.list_posts())


@bp.get("/posts/<int:post_id>")
def get_post(post_id: int):
    post, err = _post_or_404(post_id)
    return err or jsonify(post)


@bp.post("/posts")
def create_post():
    return _not_implemented("Day 1")


@bp.post("/posts/<int:post_id>/comments")
def create_comment(post_id: int):
    post, err = _post_or_404(post_id)
    if err:
        return err
    data = request.get_json(silent=True) or {}
    try:
        comment = store.add_comment(post, data.get("author"), data.get("body"))
    except store.ValidationError as e:
        return jsonify({"error": "invalid_input", "message": str(e)}), 400
    return jsonify(comment), 201


@bp.post("/posts/<int:post_id>/reactions")
def create_reaction(post_id: int):
    post, err = _post_or_404(post_id)
    if err:
        return err
    data = request.get_json(silent=True) or {}
    try:
        reactions = store.add_reaction(post, data.get("type"))
    except store.ValidationError as e:
        return jsonify({"error": "invalid_input", "message": str(e)}), 400
    return jsonify(reactions)


@bp.post("/rag/ask")
def rag_ask():
    return _not_implemented("Day 3")


@bp.post("/agent/run")
def agent_run():
    return _not_implemented("Day 5")
