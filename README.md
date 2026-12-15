# Bitcoin Next Friday: One Number, One Reason

[![make.fun](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/c/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Luis-00004/btc-next-friday-20261215/rank.svg)](https://make.fun/c/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Luis-00004/btc-next-friday-20261215/reward.svg)](https://make.fun/c/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

> $44,835 on Friday: dealer gamma hedging into expiry will buy dips and sell rallies around the big strike above spot, pinning BTC just below max pain.

## Why this number

Spot rechecked at $44,127.75 on 15 December 2026 (Binance via Finnhub,
2026-12-15 06:37:21 UTC), stable from $44,148 earlier after a sharp
intraday drop, leaving the nearest large round options strike above spot
as the natural max-pain magnet into Friday expiry. As expiry approaches,
dealer gamma hedging around that strike tends to buy dips and sell
rallies, which dampens moves in both directions and pins price near the
strike. Pins rarely land exactly on the strike, so the call sits slightly
below it at $44,835: close enough to the magnet, honest about the pull
being a tendency rather than a lock.

## Run

```bash
python3 main.py
```

Writes the entry line to `/output/entry.txt` (falling back to
`./entry.txt` when `/output` is not writable). The output is
deterministic: every run writes the identical line.
