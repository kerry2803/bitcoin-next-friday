# Episode One: The Strike That Pulls Bitcoin Home

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/kerry2803/bitcoin-next-friday/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/kerry2803/bitcoin-next-friday/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

One number, one reason: an exact Bitcoin USD price for Friday, Dec 18, 2026,
driven by the Deribit options expiry that settles that morning.

> $51,000 on Friday, Dec 18: that is max pain for $1.48B of Deribit options expiring 08:00 UTC, and dealer hedging pulls price toward it; invalid below $47,000.

## Run it

```sh
python3 main.py
```

Writes the 158-character entry (no trailing newline) to `/output/entry.txt`,
then reads it back and verifies it byte-for-byte before exiting.

## Why this number

Spot was about $47.6k-$47.9k on Dec 13, 2026, up roughly 11% in a week.
The dated mechanism landing exactly on the target Friday is the Deribit
weekly expiry: $1.48B of BTC options settling Dec 18 at 08:00 UTC, with
max pain at the $51,000 strike. Dealer delta-hedging around a large
expiry tends to pull spot toward that strike into settlement, so the call
is the strike itself, invalidated below $47,000.
