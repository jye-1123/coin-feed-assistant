"""JSON API 라우트 (과제 5. 필수 API).

- GET  /api/posts                    게시글 목록 (?tag=, ?coin=, ?limit=)
- GET  /api/posts/<id>               게시글 상세 + 댓글
- POST /api/posts                    게시글 작성
- POST /api/posts/<id>/comments      댓글 작성
- POST /api/posts/<id>/reactions     호재/악재 반응 (과제 외 추가)
- POST /api/rag/ask                  Day 3
- POST /api/agent/run                Day 5

오류 응답 형식: {"error": "<code>", "message": "<한국어 설명>"}
"""
from flask import Blueprint, jsonify, request

from db import repository as repo

bp = Blueprint("api", __name__)


def error(code: str, message: str, status: int):
    return jsonify({"error": code, "message": message}), status


def not_found():
    return error("not_found", "게시글을 찾을 수 없습니다.", 404)


def _json_body():
    data = request.get_json(silent=True)
    if data is None:
        raise repo.ValidationError("요청 본문은 JSON이어야 합니다 (Content-Type: application/json).")
    return data


@bp.errorhandler(repo.ValidationError)
def handle_validation_error(e):
    return error("invalid_input", str(e), 400)


@bp.get("/posts")
def list_posts():
    limit = request.args.get("limit", type=int)
    if limit is not None and not 1 <= limit <= 100:
        raise repo.ValidationError("limit은 1에서 100 사이여야 합니다.")
    posts = repo.list_posts(tag=request.args.get("tag"), coin=request.args.get("coin"), limit=limit)
    return jsonify([repo.post_to_dict(p, with_comments=False) for p in posts])


@bp.get("/posts/<int:post_id>")
def get_post(post_id: int):
    post = repo.get_post(post_id)
    return jsonify(repo.post_to_dict(post)) if post else not_found()


@bp.post("/posts")
def create_post():
    post = repo.create_post(_json_body())
    return jsonify(repo.post_to_dict(post)), 201


@bp.post("/posts/<int:post_id>/comments")
def create_comment(post_id: int):
    comment = repo.add_comment(post_id, _json_body())
    return (jsonify(repo.comment_to_dict(comment)), 201) if comment else not_found()


@bp.post("/posts/<int:post_id>/reactions")
def create_reaction(post_id: int):
    reactions = repo.add_reaction(post_id, _json_body().get("type"))
    return jsonify(reactions) if reactions else not_found()


@bp.post("/rag/ask")
def rag_ask():
    return error("not_implemented", "Day 3에 구현 예정입니다.", 501)


@bp.post("/agent/run")
def agent_run():
    return error("not_implemented", "Day 5에 구현 예정입니다.", 501)
