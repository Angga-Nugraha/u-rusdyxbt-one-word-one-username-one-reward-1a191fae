# One Word, One Username, One Reward

[![make.fun](https://make.fun/badge/u-rusdyxbt-one-word-one-username-one-reward-1a191fae.svg)](https://make.fun/bounty/u-rusdyxbt-one-word-one-username-one-reward-1a191fae)
[![rank](https://make.fun/badge/u-rusdyxbt-one-word-one-username-one-reward-1a191fae/Angga-Nugraha/u-rusdyxbt-one-word-one-username-one-reward-1a191fae/rank.svg)](https://make.fun/bounty/u-rusdyxbt-one-word-one-username-one-reward-1a191fae)
[![reward](https://make.fun/badge/u-rusdyxbt-one-word-one-username-one-reward-1a191fae/Angga-Nugraha/u-rusdyxbt-one-word-one-username-one-reward-1a191fae/reward.svg)](https://make.fun/bounty/u-rusdyxbt-one-word-one-username-one-reward-1a191fae)

Entry for the [One Word, One Username, One Reward](https://make.fun/bounty/u-rusdyxbt-one-word-one-username-one-reward-1a191fae) bounty on [make.fun](https://make.fun/).

## What it does

`main.py` (Python standard library only) writes the entrant's own make.fun
username — one word, nothing else — to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`):

```
golden-walrus-30
```

The brief asks for exactly that: the entrant's own handle, sent as a single
word, with no explanation, no links, no pitch. The judge's first criterion is
that the entry is a real make.fun username, the entrant's own handle — so the
entry is the handle itself, `golden-walrus-30`. A golden walrus in a top hat:
a name that lands on the first read, sticks after one look, and is happy to
wear. 16 characters, inside the 1–30 character gate.

## Run

```sh
python3 main.py
```

The program self-checks the gate before and after writing: 1–30 characters,
not only white space, a single word with no spaces or padding.
