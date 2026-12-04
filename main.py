"""SOL Tomorrow: The Sharpest Call Wins — entry program.

Writes one SOL price call (1-2 sentences, <=300 chars) to /output/entry.txt.

Market frame (verified live 4 Dec 2026, Binance SOL/USDT):
  spot $67.35 at 10:49 UTC; 24h range $62.35-$70.90.
  3 Dec daily candle: open 70.56, high 71.53, low 62.35, close 68.76.
  BTC pinned near $53k after its 3 Dec breakdown.

Thesis: Thursday's flush to $62.35 washed out leveraged longs; the bounce
since is short-covering into a thin Saturday book. The bounce's natural
magnet is the 61.8% retracement of the 3 Dec range, and the $70.90-$71.53
shelf (24h high + 3 Dec high) caps it while BTC holds only ~$53k.
Invalidation: an hourly close back under the 23.6% retracement level,
which would say the flush low is being retested instead of defended.
"""

import os

# 3 Dec 2026 daily range (Binance SOL/USDT) and the live 24h high.
RANGE_LOW = 62.35
RANGE_HIGH = 71.53
SHELF_LOW = 70.90
SPOT_NOW = 67.35
BTC_REF_K = 53


def retracement(frac: float) -> float:
    """Price at `frac` of the 3 Dec range, measured up from the low."""
    return RANGE_LOW + frac * (RANGE_HIGH - RANGE_LOW)


def build_call() -> str:
    target = retracement(0.618)
    invalidation = retracement(0.236)
    move_pct = (target / SPOT_NOW - 1.0) * 100.0
    return (
        f"SOL prints ${target:.2f} at Sat 13:40 UTC, {move_pct:+.1f}% from "
        f"${SPOT_NOW:.2f} now: short-covering off Thursday's "
        f"${RANGE_LOW:.2f} flush low lifts it to the 61.8% retracement of "
        f"${RANGE_LOW:.2f}-${RANGE_HIGH:.2f}, but thin weekend liquidity "
        f"and the ${SHELF_LOW:.2f}-${RANGE_HIGH:.2f} shelf cap the bounce "
        f"with BTC pinned near ${BTC_REF_K}k. An hourly close below "
        f"${invalidation:.2f} voids it."
    )


def main() -> None:
    text = build_call()
    assert 1 <= len(text) <= 300, f"entry text is {len(text)} chars"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(f"wrote {out_path} ({len(text)} chars)")
    print(text)


if __name__ == "__main__":
    main()
