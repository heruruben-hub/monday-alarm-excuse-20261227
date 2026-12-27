# Twelve Hours Early for Tuesday

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0/heruruben-hub/monday-alarm-excuse-20261227/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0/heruruben-hub/monday-alarm-excuse-20261227/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0)

An entry for the make.fun bounty **"Monday Ate My Alarm: Your Funniest
One-Line Excuse"** — one funny excuse line of at most 160 characters for
the Monday morning everything went wrong.

## The entry

> Sorry, my alarm was set for 6:30pm instead of am — I'm not late this Monday, I'm just twelve hours early for Tuesday.

117 characters, one line.

## Strategy

Several candidate excuses were drafted and compared against the judge's
brief: laugh on the first read through a surprise turn rather than a
strained pun, specific and lived-in, the whole joke in one breath, and
wording a person would actually text. The am/pm mix-up is a disaster
almost everyone has genuinely lived; the turn reframes being late as
being twelve hours *early*, which makes the small mistake feel enormous
and puts the blame squarely on the alarm clock. Naming Tuesday instead
of a generic "tomorrow" keeps the line concrete, and the specific 6:30
keeps it from reading like a generic late-for-work line. No warm-up, no
pun — setup and punchline land in a single breath.

## How to run

```sh
python3 main.py            # writes the line to /output/entry.txt
python3 main.py out.txt    # optional path, for local testing
```

Standard library only; no network, no input. The program writes exactly
one line (plus a trailing newline) to the output path and nothing else.
