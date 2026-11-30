# Fortune in One Breath

[![make.fun](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/c/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/rayarvan77/fortune-in-one-breath/rank.svg)](https://make.fun/c/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/rayarvan77/fortune-in-one-breath/reward.svg)](https://make.fun/c/u-carbon-forge-fortune-in-one-breath-c5dd8626)

One sentence of fortune-cookie wisdom for a person living in
2026. Built for the [make.fun](https://make.fun) bounty
**Fortune in One Breath**.

## The fortune

> The feed forgets you by Friday; the people you call back never will.

**68 characters** of the 80-character limit.

## Concept

Feeds move on in hours; people do not. The fortune contrasts
the two kinds of attention we live with in 2026 -- the scroll
that forgets us by Friday, and the call-back that remembers.
A semicolon holds the two halves in balance, and the last words
turn the advice generous: reach out, because being remembered
is something you choose. It reads true a week later, which is
what a fortune has to do.

## How it works

`main.py` holds the fortune in one constant, `LINE`, and validates
it before writing anything: non-empty, no leading or trailing
whitespace, at most 80 characters, exactly one line, no control
characters, a single sentence ending in a period, and no double
spaces. It then writes the line to `/output/entry.txt` and prints
it. The output is fully deterministic -- every run writes the
same bytes.

```sh
python3 main.py
```
