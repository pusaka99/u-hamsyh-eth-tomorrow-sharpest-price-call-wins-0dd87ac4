# ETH Tomorrow: Sharpest Price Call Wins

A deterministic program (`main.py`, Python 3.13, stdlib only) that writes one
short ETH price call to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).
No network, no randomness, no clock: the same bytes on every run.

## The call

> ETH falls to $1,380 on Dec 10: the Dec 9 19:00 UTC FOMC 25bp hike to
> 4.00-4.25% hits risk assets and the bounce off the $1,281 low fades.
> Wrong if ETH closes above $1,464.

171 UTF-8 characters, inside the gate of 1-240.

## Research (live, 9 Dec 2026 ~07:15 WIB, CoinGecko)

- ETH $1,429.90, -1.01% in 24h; 24h range $1,407.66-$1,463.90;
  7-day low $1,280.62 / high $1,682.08.
- FOMC meeting 8-9 Dec 2026, decision Wed 9 Dec 19:00 UTC (14:00 ET);
  market prices a 95% chance of a 25bp hike to 4.00-4.25% (current
  3.75-4.00%). A hike is risk-off for crypto. US CPI for November lands
  Thu 10 Dec morning.

## Why this call

- Direction down: the hike lands after the close of the research day, so
  the risk-off move plays out into tomorrow, 10 Dec.
- Target $1,380: below the 24h low ($1,407.66) but far above the 6 Dec
  flush low ($1,280.62) — the bounce off that low fades, without retesting
  the flush.
- Invalidation $1,464: exactly one price, just above the 24h high
  ($1,463.90), consistent with the down direction — a close above it
  proves the call wrong.
- One catalyst, one direction, one exact invalidation level, in two
  sentences.

## Gate

`entry.txt` is UTF-8 text of 171 characters (1-240 required). Verified
byte-identical across two runs (sha256 in `02-bukti-build.md`).
