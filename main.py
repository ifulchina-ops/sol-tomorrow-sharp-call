"""SOL Tomorrow: The Sharpest Call Wins — entry program (R2).

Writes one SOL price call (1-2 sentences, <=300 chars) to /output/entry.txt.

Market frame (re-verified live 5 Dec 2026 13:11 WITA / 05:11 UTC,
Finnhub Binance SOL/USDT + CoinGecko cross-check):
  spot $57.50 at ~05:11 UTC 5 Dec; flush range $52.00-$69.90 (-25.6%
  high-to-low; 4 Dec UTC high $69.90, low $52.00; 5 Dec low also $52.00).
  BTC $44,928 at the same check (-12.8% 24h).

Why R1 is dead: the R1 call ($68.02, bounce off Thursday's $62.35 flush
low, BTC pinned near $53k) carried its own invalidation — an hourly
close below $64.52. The flush closed through $64.52 and $62.35 to a
$52.00 low, and BTC broke $50k to $44,928. Every premise of R1 is
gone; this R2 is rebuilt on the post-flush structure with ~8.5h to
the Sat 13:40 UTC judging moment.

Thesis: a -25.6% flush into a thin Saturday book leaves shorts crowded
and late sellers exhausted at the $52.00 low; with spot already
recovered to $57.50, the relief's first magnet is the 38.2%
retracement of the $52.00-$69.90 flush range ($58.84, +2.3%). The
broken $62.35 shelf (3 Dec low, now resistance), BTC under $45k and
weekend-thin liquidity cap the relief below the 50% retracement.
Invalidation: an hourly close below the $52.00 flush low, which would
say capitulation is not done and the relief thesis is wrong.
"""

import os

# 4-5 Dec 2026 capitulation flush range (Binance SOL/USDT via Finnhub).
RANGE_LOW = 52.00
RANGE_HIGH = 69.90
SPOT_NOW = 57.50
BROKEN_SHELF = 62.35
BTC_REF_K = 45


def retracement(frac: float) -> float:
    """Price at `frac` of Friday's range, measured up from the low."""
    return RANGE_LOW + frac * (RANGE_HIGH - RANGE_LOW)


def build_call() -> str:
    target = retracement(0.382)
    move_pct = (target / SPOT_NOW - 1.0) * 100.0
    return (
        f"SOL prints ${target:.2f} at Sat 13:40 UTC, {move_pct:+.1f}% from "
        f"${SPOT_NOW:.2f}: crowded shorts cover after the -25.6% "
        f"flush to ${RANGE_LOW:.2f}, lifting SOL to the 38.2% "
        f"retracement of ${RANGE_LOW:.2f}-${RANGE_HIGH:.2f}, but the "
        f"broken ${BROKEN_SHELF:.2f} shelf, BTC under ${BTC_REF_K}k and "
        f"thin weekend liquidity cap it. An hourly close below "
        f"${RANGE_LOW:.2f} voids it."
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
