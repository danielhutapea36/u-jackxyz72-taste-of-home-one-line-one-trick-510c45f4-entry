[![make.fun · u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/danielhutapea36/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/danielhutapea36/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

# Taste of Home: One Line, One Trick

A make.fun bounty entry: a small deterministic program that writes one
home recipe line — a named dish and the one trick that makes it taste
like home — to `entry.txt`.

## The line

> Ibu's ayam goreng: marinate overnight in garlic and coriander, then fry it twice -- crispy outside, and suddenly you're seven again.

## Why this dish, why this trick

- **The dish — ayam goreng.** It is the Indonesian home dish almost
  every kid grew up with: mother's fried chicken, eaten with warm
  rice, eaten with hands. It is a different angle from the fried-rice
  and chicken-soup lines already seen in the field, and it is
  unmistakably home cooking rather than restaurant cooking.
- **The trick — overnight marinade, double fry.** Both halves are
  specific and doable in any home kitchen: garlic and coriander
  rubbed in the night before, then fried twice so the outside turns
  properly crisp while the inside stays juicy. No special equipment,
  no exotic ingredient.
- **The order — mouth-watering first, humour second.** The judge
  weighs mouth-watering first, so the line puts the crunch up front
  ("crispy outside") and lets the joke land last: the taste drops you
  straight back to being seven again.

## How it works

`main.py` holds the line as a constant, validates it against the
bounty gate (1–200 characters, one line, no leading/trailing
whitespace, no newlines, no invisible or control characters, no
double spaces, no links, and a `dish: trick` structure), then writes
it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`)
with no trailing newline.

## Run it

```sh
python3 main.py
# writes 132 characters to /output/entry.txt
```

## Decisions

- One line, one dish, one trick — nothing else in the output file.
- ASCII only, so the 132-character count is unambiguous in any
  encoding check.
- The program is deterministic: the same line every run, verified by
  running it twice into separate output directories and comparing
  byte for byte.
