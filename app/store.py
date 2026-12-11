"""임시 인메모리 저장소.

Day 1에 db/(SQLite)로 바꾸기 전까지 댓글과 반응을 메모리에 저장합니다.
서버를 재시작하면 더미 데이터 상태로 돌아갑니다.
"""
import copy
from datetime import datetime, timedelta, timezone

from app.dummy_data import DUMMY_POSTS

REACTION_TYPES = ("bullish", "bearish")
MAX_AUTHOR_LEN = 30
MAX_COMMENT_LEN = 1000

KST = timezone(timedelta(hours=9))  # 더미 데이터 시각은 한국 시간 기준

_posts = copy.deepcopy(DUMMY_POSTS)


class ValidationError(ValueError):
    """입력값이 잘못됐을 때. API는 400으로 응답합니다."""


def reset():
    """테스트용: 더미 데이터 상태로 되돌립니다."""
    global _posts
    _posts = copy.deepcopy(DUMMY_POSTS)


def list_posts():
    return _posts


def get_post(post_id):
    return next((p for p in _posts if p["id"] == post_id), None)


def add_comment(post, author, body):
    author = (author or "").strip()
    body = (body or "").strip()
    if not author:
        raise ValidationError("작성자를 입력하세요.")
    if not body:
        raise ValidationError("댓글 내용을 입력하세요.")
    if len(author) > MAX_AUTHOR_LEN:
        raise ValidationError(f"작성자는 {MAX_AUTHOR_LEN}자 이하로 입력하세요.")
    if len(body) > MAX_COMMENT_LEN:
        raise ValidationError(f"댓글은 {MAX_COMMENT_LEN}자 이하로 입력하세요.")
    comment = {
        "author": author,
        "body": body,
        "created_at": datetime.now(KST).replace(tzinfo=None).isoformat(timespec="seconds"),
    }
    post["comments"].append(comment)
    return comment


def add_reaction(post, reaction_type):
    if reaction_type not in REACTION_TYPES:
        raise ValidationError("반응은 bullish 또는 bearish만 가능합니다.")
    post["reactions"][reaction_type] += 1
    return post["reactions"]
