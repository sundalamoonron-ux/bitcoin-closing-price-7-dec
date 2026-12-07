#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December -- v3.

Writes one exact BTC close call plus one sentence of concrete reasoning
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Why v3 replaces v2: v2 called $46,952, the 78.6% retracement rung of
the $48,563-$41,034 flush, written 6 Dec 14:20 UTC when BTC was
$46,089. By 7 Dec ~12:30 WITA price is ~$47,100 -- already through
v2's target, so v2's "grind to the rung" mechanism is overtaken by
events. v3 is built on data that did not exist when v2 was written:
the Binance BTC/USDT daily candle for 7 Dec itself (CoinGlass daily
candle, updated 2026-12-07 11:48 WITA; Finnhub snapshot $47,284.58
at 04:28:46 UTC): open $46,428.5, high $47,509.5, low $45,867.6,
last $47,038.2. The high/low are the day's own printed extremes,
rounded to whole dollars in the entry.

The call: after a +7% bounce day stalls at the printed high, price
mean-reverts into the UTC close at the midpoint of today's own range:
($45,868 + $47,510) / 2 = $46,689. The number is derived exactly
from the levels the sentence names, and the sentence states what
would prove it wrong ($47,510 breaking before the close).
"""
import os
import sys

ENTRY = (
    "Bitcoin closes 7 December at $46,689. "
    "After the bounce stalls at today's $47,510 high, price "
    "mean-reverts to the midpoint of today's $45,868-$47,510 range; "
    "wrong if $47,510 breaks before the close."
)


def main() -> int:
    # Gate self-check (RULES.txt): entry.txt must be UTF-8 text of
    # 1-240 characters, not only white space, holding exactly one exact
    # price plus one sentence of reasoning.
    assert 1 <= len(ENTRY) <= 240, "entry length %d outside 1-240" % len(ENTRY)
    assert ENTRY.strip(), "entry is blank"
    assert ENTRY.count("$") == 5, "expected exactly 5 dollar figures"
    # One sentence break (". ") before the reasoning sentence; the
    # semicolon clause stays inside that same sentence.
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
