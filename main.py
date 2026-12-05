#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December.

Writes one exact BTC close call plus one sentence of concrete reasoning
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Call (checked live, CoinGecko 2026-12-05T21:51:56Z): BTC $43,717,
24h -9.04%, 24h high $48,563 / low $41,034 after a flush to ~$41k.
The 50% retracement of that flush is $44,799 (41,034 + 0.5 x 7,529).
"""
import os
import sys

ENTRY = (
    "Bitcoin closes 7 December at $44,799. "
    "The bounce stalls at the 50% retracement of the $48,563-$41,034 flush "
    "as dip-buyers sell the first lower high below the $45,000 breakdown shelf."
)


def main() -> int:
    # Gate self-check (RULES.txt): entry.txt must be UTF-8 text of
    # 1-240 characters, not only white space, holding exactly one exact
    # price plus one sentence of reasoning.
    assert 1 <= len(ENTRY) <= 240, "entry length %d outside 1-240" % len(ENTRY)
    assert ENTRY.strip(), "entry is blank"
    assert ENTRY.count("$") == 4, "expected exactly 4 dollar figures"
    assert ENTRY.count(".") == 2, "expected exactly two sentences"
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
