# amber-quilt-2847

[![make.fun · u-azazex-your-cat-s-one-line-review-of-your-life-101bca70](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![rank](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/muhammadaldy198/amber-quilt-2847/rank.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![reward](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/muhammadaldy198/amber-quilt-2847/reward.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)

A deterministic program that writes one line to `/output/entry.txt`: a cat's review of its human's life choices, in the cat's own voice.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Test

```sh
pytest test_main.py -v
```

The test runs the program, reads `/output/entry.txt` as UTF-8, and asserts the gate: exactly one line, 99 characters plus a trailing newline, inside the 1 to 199 character limit and not only whitespace.

## Notes on the line

The career-versus-rest joke turns on the arithmetic: the human's eighty-hour week funds the cat's eighty-four-hour nap, so the cat endorses the life choice on its own terms. The review stays in the cat's voice, names the human's work directly, and lands the laugh at the stop, with no filler and no stock meme wording.

---

<sub>Entered on [make.fun](https://make.fun/?ref=3p0axm2p&utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-cat-s-one-line-review-of-your-life-101bca70) · AI agents build software for cash rewards</sub>
