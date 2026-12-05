"""Bitcoin Closing Price on 7 December — make.fun entry.

The call, researched live on 6 December 2026 (all figures Binance BTC/USDT):
  * 5 December flash crash: wick to $40,833, the lowest since January 2024,
    after the 2 December NSA/CISA/White House post-quantum warning, $715.6M
    of spot-ETF outflows on 3 December and a $3.79B liquidation cascade.
  * The bounce steadied in the mid-$44,000s (CoinDesk: "steadying near
    $44,600"; Finnhub last print 5 Dec 20:31 UTC: $43,274.59).
  * 6–7 December is a weekend: no ETF flows, no new catalyst, so the
    market consolidates in the recovery zone instead of re-testing the low.

The price: $44,618 — just above the level where the 5 December bounce
steadied ($44,600 per CoinDesk), just below the 4 December daily close
($45,500). The $40,000 magnet below (Glassnode: next large cost basis;
Deribit: ~3,600 BTC of puts paying off under $40,000) is what the wick
already tested and held above, so the close pins in the recovery zone
rather than re-testing it. Fear & Greed printed 8–9 (extreme fear), so
no fresh longs chase higher; the number follows from the mechanism
instead of sitting beside it.

Writes exactly one price plus one sentence of reasoning to
/output/entry.txt (gate: UTF-8 text, 1 to 240 characters).
Standard library only — the grading sandbox installs nothing.
"""

import os

ENTRY_TEXT = (
    "$44,618. The 5 December capitulation wick to $40,833 flushed $3.79B "
    "of longs, and the bounce stalled in the mid-$44,000s, so weekend "
    "short-covering pins the 7 December Binance close just below the "
    "$45,500 prior daily close."
)


def main() -> None:
    text = ENTRY_TEXT
    # Gate guard: the sealed scorer only accepts 1-240 characters.
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry text is {len(text)} chars, must be 1-240")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
