"""SOL Tomorrow: The Sharpest Call Wins — entry program (R2).

Writes one SOL price call (1-2 sentences, <=300 chars) to /output/entry.txt.

Market frame (verified live 5 Dec 2026 ~06:30 WITA / 4 Dec 22:22 UTC,
Binance SOL/USDT via Finnhub, cross-checked on Darvas composite):
  spot $60.65 at 22:22:49 UTC 4 Dec; 4 Dec range $60.30-$69.92 (-14.0%).
  BTC $48,088 at the same timestamp (4 Dec low $47,500, -11.0%).

Why R1 is dead: the R1 call ($68.02, bounce off Thursday's $62.35 flush
low, BTC pinned near $53k) carried its own invalidation — an hourly
close below $64.52. Friday's capitulation closed through $64.52 and
under $62.35 to a fresh $60.30 low, and BTC broke $50k. Every premise
of R1 is gone; this R2 is rebuilt on the post-capitulation structure
with ~15h to the Sat 13:40 UTC judging moment instead of ~27h.

Thesis: a -14% flush into a thin Saturday book leaves shorts crowded
and late sellers exhausted at the fresh low; the relief's first magnet
is the 38.2% retracement of Friday's range. The broken $64.52 shelf
(Thursday's 23.6% level, now resistance), BTC still under $50k and
weekend-thin liquidity cap the relief below the 50% retracement.
Invalidation: an hourly close below the $60.30 flush low, which would
say capitulation is not done and the relief thesis is wrong.
"""

import os

# Friday 4 Dec 2026 capitulation range (Binance SOL/USDT).
RANGE_LOW = 60.30
RANGE_HIGH = 69.92
SPOT_NOW = 60.65
BROKEN_SHELF = 64.52
BTC_REF_K = 50


def retracement(frac: float) -> float:
    """Price at `frac` of Friday's range, measured up from the low."""
    return RANGE_LOW + frac * (RANGE_HIGH - RANGE_LOW)


def build_call() -> str:
    target = retracement(0.382)
    move_pct = (target / SPOT_NOW - 1.0) * 100.0
    return (
        f"SOL prints ${target:.2f} at Sat 13:40 UTC, {move_pct:+.1f}% from "
        f"${SPOT_NOW:.2f}: crowded shorts cover after Friday's -14% "
        f"capitulation to ${RANGE_LOW:.2f}, lifting SOL to the 38.2% "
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
