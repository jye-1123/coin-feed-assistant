"""Coin alias normalization: "ETH" / "이더리움" / "Ethereum" -> "ETH".

Why this exists
---------------
Users write the same coin many ways. Embeddings usually place "ETH" and
"이더리움" close together, but not reliably, and metadata filters
(coin_ETH == True) need an exact symbol. So we normalize in two places:

1. Document side (rag/documents.py): write the symbol AND its names into the
   document text, e.g. "코인: ETH(이더리움, Ethereum)", so either spelling in a
   question finds it by embedding.
2. Query side (rag/retrieve.py, later stage): find coin mentions in the
   question and turn them into an exact metadata filter.

Matching rules (each one fixes a real failure case, see tests):
- Longest alias first: "비트코인캐시" must become BCH, not BTC + leftover "캐시".
- Latin aliases need word boundaries: "SOL" must not match inside "SOLUTION".
- Korean aliases must not be glued to a Hangul syllable on the LEFT:
  "레이더" must not match "이더". Particles on the right ("이더리움이",
  "비트코인은") are normal Korean, so the right side is not checked.
- No very short, ambiguous aliases like "솔" (would match "솔직히").
  They are simply left out of the table.
"""
import re

# symbol -> aliases. The first alias is the Korean display name, the second the
# English name. Keep aliases at least 2 characters and unambiguous.
COIN_ALIASES: dict[str, list[str]] = {
    "BTC": ["비트코인", "Bitcoin", "XBT"],
    "ETH": ["이더리움", "Ethereum", "이더", "Ether"],
    "XRP": ["리플", "Ripple", "엑스알피"],
    "SOL": ["솔라나", "Solana"],
    "DOGE": ["도지코인", "Dogecoin", "도지"],
    "USDT": ["테더", "Tether"],
    "USDC": ["유에스디코인", "USD Coin"],
    # Not in the seed data, but listed so longest-match can tell them apart
    # from BTC / ETH ("비트코인캐시" is not "비트코인").
    "BCH": ["비트코인캐시", "Bitcoin Cash"],
    "ETC": ["이더리움클래식", "Ethereum Classic"],
}

_HANGUL = "가-힣"


def _build_patterns() -> list[tuple[re.Pattern, str]]:
    """Compile one regex per alias (and per symbol), longest alias first."""
    entries: list[tuple[str, str]] = []
    for symbol, aliases in COIN_ALIASES.items():
        entries.append((symbol, symbol))
        entries.extend((alias, symbol) for alias in aliases)
    entries.sort(key=lambda e: len(e[0]), reverse=True)

    patterns = []
    for alias, symbol in entries:
        escaped = re.escape(alias).replace(r"\ ", r"\s+")
        if re.search(f"[{_HANGUL}]", alias):
            # Korean: no Hangul right before it. Anything may follow (particles).
            regex = rf"(?<![{_HANGUL}]){escaped}"
        else:
            # Latin: real word boundaries on both sides, case-insensitive.
            regex = rf"(?<![A-Za-z0-9]){escaped}(?![A-Za-z0-9])"
        patterns.append((re.compile(regex, re.IGNORECASE), symbol))
    return patterns


_PATTERNS = _build_patterns()


def normalize_coin(term: str) -> str | None:
    """One word -> symbol. "eth", "이더리움", " Ethereum " -> "ETH". Unknown -> None."""
    key = term.strip().lower()
    if not key:
        return None
    for symbol, aliases in COIN_ALIASES.items():
        if key == symbol.lower() or key in (a.lower() for a in aliases):
            return symbol
    return None


def find_coins(text: str) -> list[str]:
    """Find every coin mentioned in free text, in order of first appearance.

    Longest-match: once a span is claimed by a longer alias, shorter aliases
    inside that span are ignored ("비트코인캐시" -> BCH only).
    """
    claimed: list[tuple[int, int]] = []
    hits: list[tuple[int, str]] = []
    for pattern, symbol in _PATTERNS:  # already longest first
        for m in pattern.finditer(text):
            start, end = m.span()
            if any(start < c_end and c_start < end for c_start, c_end in claimed):
                continue
            claimed.append((start, end))
            hits.append((start, symbol))
    ordered: list[str] = []
    for _, symbol in sorted(hits):
        if symbol not in ordered:
            ordered.append(symbol)
    return ordered


def coin_label(symbol: str) -> str:
    """Symbol -> text written into documents: "ETH(이더리움, Ethereum)".

    Unknown symbols are kept as they are, so a new coin never breaks indexing.
    """
    symbol = symbol.strip().upper()
    aliases = COIN_ALIASES.get(symbol)
    if not aliases:
        return symbol
    return f"{symbol}({aliases[0]}, {aliases[1]})"
