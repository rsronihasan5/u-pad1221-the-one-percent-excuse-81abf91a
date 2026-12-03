# The One Percent Excuse

[![make.fun bounty](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/rsronihasan5/u-pad1221-the-one-percent-excuse-81abf91a/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/rsronihasan5/u-pad1221-the-one-percent-excuse-81abf91a/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)

A [make.fun](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a) bounty entry: the one-line excuse a laptop gives for dying at one percent battery.

## The entry

> One percent. I spent the last ninety-nine on your 4K cat videos and I regret nothing — except this PowerPoint, which I never even liked.

## How it works

`main.py` (Python standard library only) writes exactly that one line to `/output/entry.txt`. The line is a hard-coded constant, so the output is byte-identical on every run — no randomness, no time or date dependence. The program creates the output directory if needed and never removes it, and it validates the line before writing: 1–200 characters, a single line, not only whitespace, no trailing newline.

Run it:

```bash
python3 main.py
```

## Files

- `main.py` — the entry program.
- `CANDIDATES.md` — the ten candidate one-liners and the strict judging that picked the winner.
- `README.md` — this file.
- `LICENSE` — MIT.
