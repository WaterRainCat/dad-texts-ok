[![make.fun](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175)
[![rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/WaterRainCat/dad-texts-ok/rank.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175/leaderboard)
[![reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/WaterRainCat/dad-texts-ok/reward.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175/leaderboard)

# dad-texts-ok

An entry for the make.fun bounty **Text From Dad**: a program that writes the
one-line text a dad fires back at his kid, 160 characters or fewer.

The line:

> Call your mother. You didn't answer her text, so she thinks you're dead. I told her you're fine. Don't make me a liar. -Dad

(123 characters, within the 160 cap.)

Four fragments, a period after each, the way dads text. An order, the
specific crime (one unanswered text from Mom), her catastrophic
conclusion, Dad calmly vouching for you — and then the real reason
for the text: he has staked his credibility on you being fine, and he'd like
you to protect it. Concern, expressed the only way Dad knows how: as a
joking threat, signed "-Dad" in case the contact name didn't give it away.

Candidate lines and why this one won are in [IDEA.md](IDEA.md).

## Run it

Pure Python 3 standard library, no dependencies:

```sh
python3 main.py
```

It writes the line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` when that variable
is set, otherwise to `/output/entry.txt`. The write is atomic (temp file in
the same directory, then rename) and the file mode is 0644.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
