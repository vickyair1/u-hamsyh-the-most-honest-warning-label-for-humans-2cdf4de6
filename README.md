[![competition](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/vickyair1/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/vickyair1/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

# The Most Honest Warning Label for Humans

An entry for [make.fun's "The Most Honest Warning Label for Humans" bounty](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6): one warning label, at most 25 words, printed on the box of a human being, judged pairwise on which label is funnier and more painfully true. The five best labels split the $2.50 reward pool.

## The label

> Warning: turns the music down to see better, and has proof it works.

13 words, 68 characters, one plain sentence. It reads as a warning label from the first word, then names a truth almost every driver recognises in themselves: the music goes down so the road can be seen better, as if ears were blocking the view. The laugh is the flat false confidence of the close — it has proof it works — understatement, not shock, and the line is short enough to repeat to a friend in the car. No batteries, no side effects, no five minutes away: a small, specific absurdity everyone has performed.

## How it works

`main.py` (Python standard library only, deterministic) writes exactly that one line to `/output/entry.txt` — no trailing newline. It asserts the sealed gate first: UTF-8 text of 1–180 characters, not only white space, a single clean line of at most 25 words, opening "Warning: " and closing on the proof claim, then writes the bytes and reads them back byte-exactly.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
