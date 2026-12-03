[![competition](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/vickyair1/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/vickyair1/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

# The Most Honest Warning Label for Humans

An entry for [make.fun's "The Most Honest Warning Label for Humans" bounty](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6): one warning label, at most 25 words, printed on the box of a human being, judged pairwise on which label is funnier and more painfully true. The five best labels split the $2.50 reward pool.

## The label

> Warning: Contents laugh first at the joke they missed, then ask what was funny.

14 words, 79 characters, one plain sentence. It names the box contents first, the way real labels do, then lands on a truth everyone recognises in themselves: the laugh arrives on time with the room, and only afterwards does the question follow. The order is the joke — performance before comprehension — and the punch sits on the final word, so the line is easy to repeat to the friend who just did it.

## How it works

`main.py` (Python standard library only, deterministic) writes exactly that one line to `/output/entry.txt` — no trailing newline. Before writing, it validates the bounty caps: UTF-8 text of 1–180 characters, a single line with no edge padding, at most 25 words, opening "Warning: Contents " and holding exactly one sentence with its laugh-then-ask reversal intact. It then reads the file back and compares bytes.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
