#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December.

Writes one exact BTC close call plus one sentence of concrete reasoning
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Call (checked live, CoinGecko 2026-12-06T14:20Z: BTC $46,089,
24h +7.17%, 24h high $47,139 / low $42,069, vol $55.7B).
v1's $44,799 call is STALE: it was the 50% retracement of the
$48,563-$41,034 flush, and price has already blown through it and
reclaimed the $45,000 breakdown shelf. The ladder now stands at:
61.8% = $45,687 (reclaimed) -> 78.6% = $46,952 (next rung).
v2 calls the 78.6% rung, $46,952.
"""
import os
import sys

ENTRY = (
    "Bitcoin closes 7 December at $46,952. "
    "Short-covering plus dip bids grind the bounce to the 78.6% "
    "retracement of the $48,563-$41,034 flush after price reclaimed "
    "the 61.8% level at $45,687."
)


def main() -> int:
    # Gate self-check (RULES.txt): entry.txt must be UTF-8 text of
    # 1-240 characters, not only white space, holding exactly one exact
    # price plus one sentence of reasoning.
    assert 1 <= len(ENTRY) <= 240, "entry length %d outside 1-240" % len(ENTRY)
    assert ENTRY.strip(), "entry is blank"
    assert ENTRY.count("$") == 4, "expected exactly 4 dollar figures"
    # Two sentences: one ". " separator and a final period. (The
    # decimals in 78.6% and 61.8% also contain periods, so a raw
    # count of "." would be 4, not 2.)
    assert ENTRY.count(". ") == 1, "expected exactly one sentence break"
    assert ENTRY.endswith("."), "entry must end with a period"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry differs from ENTRY"
    return 0


if __name__ == "__main__":
    sys.exit(main())
