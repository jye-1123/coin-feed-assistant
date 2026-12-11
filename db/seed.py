"""data/seed/posts.json을 DB에 넣습니다.

- 앱이 시작될 때 posts 테이블이 비어 있으면 자동으로 실행됩니다.
- 직접 실행: python -m db.seed          (비어 있을 때만 넣음)
            python -m db.seed --reset  (모든 테이블을 지우고 다시 넣음)
"""
import json
import sys
from datetime import datetime
from pathlib import Path

from db.models import Base, Comment, Post, PostCoin
from db.repository import _get_or_create_tags, count_posts, create_all
from db.session import SessionLocal, init_engine

SEED_FILE = Path(__file__).resolve().parent.parent / "data" / "seed" / "posts.json"


def load_seed_posts(path: Path = SEED_FILE) -> list[dict]:
    return json.loads(path.read_text(encoding="utf-8"))["posts"]


def seed(path: Path = SEED_FILE) -> int:
    """시드 게시글을 넣고 넣은 개수를 돌려줍니다."""
    items = load_seed_posts(path)
    with SessionLocal() as s:
        for item in items:
            is_collected = item["author"] == "collector"
            s.add(Post(
                title=item["title"],
                summary=item["summary"],
                body=item.get("body") or item["summary"],
                author=item["author"],
                sentiment=item["sentiment"],
                reaction_bullish=item["reactions"][0],
                reaction_bearish=item["reactions"][1],
                is_ai_summary=is_collected,
                is_featured=item.get("featured", False),
                source=item.get("source"),
                source_url=item.get("source_url"),
                original_lang=item.get("original_lang", "en" if is_collected else "ko"),
                created_at=datetime.fromisoformat(item["created_at"]),
                tags=_get_or_create_tags(s, item["tags"]),
                coins=[PostCoin(symbol=c) for c in item["coins"]],
                comments=[
                    Comment(author=c["author"], body=c["body"], created_at=datetime.fromisoformat(c["created_at"]))
                    for c in item.get("comments", [])
                ],
            ))
            s.flush()  # 새 태그를 다음 글에서 다시 찾을 수 있게 반영
        s.commit()
    return len(items)


def seed_if_empty() -> int:
    create_all()
    if count_posts() > 0:
        return 0
    return seed()


def main(argv):
    from dotenv import load_dotenv
    load_dotenv()
    engine = init_engine()
    if "--reset" in argv:
        Base.metadata.drop_all(engine)
    inserted = seed_if_empty()
    print(f"seeded {inserted} posts" if inserted else f"skipped: {count_posts()} posts already exist")


if __name__ == "__main__":
    main(sys.argv[1:])
