#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins -- make.fun entry (program/v1).

Writes one short ETH price call to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic: no network, no randomness, no
clock -- the same bytes on every run.

The call was researched at build time, 9 Dec 2026 (~07:15 WIB):
- ETH traded at $1,429.90 (CoinGecko), -1.01% in 24h; 24h range
  $1,407.66-$1,463.90; 7-day low $1,280.62 / high $1,682.08.
- Catalyst: the FOMC meeting of 8-9 Dec 2026 decides Wed 9 Dec 19:00 UTC
  (14:00 ET); the market prices a 95% chance of a 25bp hike to
  4.00-4.25% (from 3.75-4.00%). A hike is risk-off for crypto.
  US CPI for November lands Thu 10 Dec morning.
- The call, $1,380, sits below the 24h low of $1,407.66 but far above
  the 6 Dec flush low of $1,280.62: the bounce off that low fades once
  the hike lands, without retesting the flush.
- Invalidation: $1,464, just above the 24h high of $1,463.90 -- one
  exact price, consistent with the down direction: a close above it
  proves the call wrong.
- Target: tomorrow, Thursday 10 Dec 2026, the day entries close.

Gate: the text is 171 UTF-8 characters, inside the 1-240 range.
"""

import os

FORECAST = (
    "ETH falls to $1,380 on Dec 10: the Dec 9 19:00 UTC FOMC 25bp hike "
    "to 4.00-4.25% hits risk assets and the bounce off the $1,281 low "
    "fades. Wrong if ETH closes above $1,464."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
