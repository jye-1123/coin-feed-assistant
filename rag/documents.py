"""Stage 1 of RAG: turn a board post into a "document".

A document is what we will later chunk, embed and search. It has two parts:

- text:     what the embedding model and the LLM read. Plain Korean with
            labeled lines, so meaning that lives in DB columns (coins, tags,
            source, date) is also visible to the embedding.
- metadata: what Chroma stores next to the vector, for FILTERING and CITING.
            Chroma only accepts scalar values (str / int / float / bool), so
            lists like coins are flattened (see _build_metadata).

Input is the dict from db.repository.post_to_dict(), not the ORM object, so
this module does not depend on a DB session and is trivial to test.

Example output text:

    제목: 이더리움 현물 ETF도 이틀 연속 유입
    코인: ETH(이더리움, Ethereum)
    태그: ETF, 기관
    출처: Example News (더미) | 작성일: 2026-12-11 13:10

    본문:
    미국 이더리움 현물 ETF에 이틀 연속 자금이 들어왔다. ...

    댓글 (사용자 의견, 사실 확인 안 됨):
    - student02: 유입 규모가 줄어든 건 확인해봐야 할 듯.
"""
import hashlib
import re
import unicodedata
from dataclasses import dataclass, field
from datetime import datetime

from rag.aliases import coin_label, normalize_coin

# Bump this when the text format below changes. It goes into metadata so the
# index can tell that old vectors were built from a different format.
DOC_FORMAT_VERSION = 1

# Zero-width and bidi control characters: invisible on screen, but they can
# hide text from a human reviewer (a known prompt-injection trick) and they
# split words so the same word embeds differently.
_INVISIBLE = re.compile("[​-‏‪-‮⁠-⁤﻿]")


@dataclass(frozen=True)
class Document:
    doc_id: str                # "post-12": stable id, same post -> same id
    post_id: int
    title: str
    text: str
    metadata: dict = field(default_factory=dict)
    content_hash: str = ""     # sha256 of text: detects changes and duplicates


def clean_text(value: str | None) -> str:
    """Normalize text before it goes into a document.

    - NFKC: full-width "ＥＴＨ" -> "ETH", so it matches aliases and embeds the
      same as the normal spelling.
    - Remove invisible characters and other control characters (keep newlines).
    - Collapse runs of spaces inside a line and drop empty lines.
    """
    if not value:
        return ""
    text = unicodedata.normalize("NFKC", value)
    text = _INVISIBLE.sub("", text)
    text = "".join(ch for ch in text if ch == "\n" or unicodedata.category(ch)[0] != "C")
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.split("\n")]
    return "\n".join(line for line in lines if line)


def _squash(text: str) -> str:
    """Comparison key: no whitespace or punctuation. Used to detect overlap."""
    return re.sub(r"[\W_]+", "", text).lower()


def _main_text(summary: str, body: str) -> str:
    """Pick summary/body without repeating the same sentences twice.

    In our data the collector writes body = summary + extra details, and user
    posts are stored with body == summary. Putting both in would make the
    same sentences appear twice in the document, which (a) wastes tokens and
    (b) creates duplicate chunks that crowd out other posts in top-k.
    """
    if not body:
        return summary
    if not summary or _squash(summary) in _squash(body):
        return body
    return f"요약: {summary}\n{body}"


def _normalize_coins(symbols: list[str]) -> list[str]:
    """["eth", "이더리움", "BTC", "ETH"] -> ["ETH", "BTC"] (deduped, order kept)."""
    result: list[str] = []
    for raw in symbols:
        symbol = normalize_coin(raw) or raw.strip().upper()
        if symbol and symbol not in result:
            result.append(symbol)
    return result


def _build_metadata(post: dict, coins: list[str], tags: list[str], created: datetime) -> dict:
    """Scalar-only metadata for Chroma.

    Lists become two things:
    - a comma string ("BTC,ETH") for display and citations
    - one boolean flag per coin (coin_BTC=True) so a filter can be an exact
      equality: where={"coin_ETH": True}. Substring search on "BTC,ETH" would be
      fragile ("ETH" is inside "ETHW").
    Dates become an int (created_ymd=20261211) so range filters ($gte/$lte) work;
    Chroma cannot compare date strings.
    """
    meta = {
        "post_id": int(post["id"]),
        "title": clean_text(post["title"]),
        "author": post.get("author") or "",
        "source": post.get("source") or "",
        "sentiment": post.get("sentiment") or "neutral",
        "created_at": created.isoformat(timespec="minutes"),   # KST naive
        "created_ymd": int(created.strftime("%Y%m%d")),
        "coins": ",".join(coins),
        "tags": ",".join(tags),
        "comment_count": len(post.get("comments") or []),
        "doc_format": DOC_FORMAT_VERSION,
    }
    for symbol in coins:
        meta[f"coin_{symbol}"] = True
    return meta


def post_to_document(post: dict, include_comments: bool = True) -> Document:
    """Convert one post (post_to_dict output) into a Document."""
    title = clean_text(post["title"])
    coins = _normalize_coins(post.get("coins") or [])
    tags = [t for t in (clean_text(t) for t in post.get("tags") or []) if t]
    created = datetime.fromisoformat(post["created_at"])
    main = _main_text(clean_text(post.get("summary")), clean_text(post.get("body")))

    header = [f"제목: {title}"]
    if coins:
        header.append("코인: " + ", ".join(coin_label(c) for c in coins))
    if tags:
        header.append("태그: " + ", ".join(tags))
    origin = post.get("source") or f"사용자 글 ({post.get('author') or '익명'})"
    header.append(f"출처: {clean_text(origin)} | 작성일: {created:%Y-%m-%d %H:%M}")

    parts = ["\n".join(header), "본문:\n" + main]

    comments = post.get("comments") or []
    if include_comments and comments:
        # Labeled as opinions: the LLM must not present a comment as a fact.
        lines = [f"- {clean_text(c['author'])}: {clean_text(c['body'])}" for c in comments if clean_text(c["body"])]
        if lines:
            parts.append("댓글 (사용자 의견, 사실 확인 안 됨):\n" + "\n".join(lines))

    text = "\n\n".join(parts)
    return Document(
        doc_id=f"post-{post['id']}",
        post_id=int(post["id"]),
        title=title,
        text=text,
        metadata=_build_metadata(post, coins, tags, created),
        content_hash=hashlib.sha256(text.encode("utf-8")).hexdigest(),
    )


def load_documents_from_db(include_comments: bool = True) -> list[Document]:
    """All posts in the DB -> Documents. Needs db.session.init_engine() first."""
    from db.repository import list_posts, post_to_dict  # lazy: keep module DB-free

    return [post_to_document(post_to_dict(p), include_comments) for p in list_posts()]
