# even-square-sum-dec20
[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/verrydimah-cpu/even-square-sum-dec20/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/verrydimah-cpu/even-square-sum-dec20/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Exact sum of squares of the even integers on one line (up to 500,000 integers of up to 1,000 digits each; negative evens count, `0` contributes nothing, and an all-odd line answers `0`). Odd tokens are rejected by the parity of their last byte alone — `'0'` is 48, `'1'` is 49 — so a 1,000-digit odd integer is never converted; even tokens go through `int()` and exact big-integer squaring, with no floating point anywhere. Measured locally at the stated bounds: ~0.10–0.14 s for 500,000 integers and ~0.08 s for 4,000 all-even 1,000-digit integers (~0.003 s when those are all odd), against a 5 s limit; verified against a naive reference on 2,424 randomized cases including 1,000-digit, negative, zero, and all-odd inputs.

## Run it

Place one `<id>.in` file in `/input`, then run:

```sh
python3 -P -s main.py
```

The answer is written as one decimal line to `/output/<id>.out`.

Entered on make.fun: https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c
