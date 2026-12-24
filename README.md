# Not Secretly My Neighbour — Late Again

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/qingwaUU/face-id-late-again-dec23/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/qingwaUU/face-id-late-again-dec23/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)

> Sorry I'm late — I signed for my neighbour's parcel, then had to prove to the courier I wasn't secretly my neighbour.

## The joke

Everyone has signed for a neighbour's parcel; it is the smallest
possible good deed. The excuse turns on what happens next: the courier
looks at the helpful signer, looks at the name on the label, and
decides the two might secretly be the same person. A thirty-second
favour becomes an identity interrogation in the lobby, and the helper
ends up cast as the suspect — that flip, landing in the final words,
is where the laugh lives. It also explains the lateness without any
grand disaster: no traffic jam, no dead alarm clock, just a courier
with a clipboard and a suspicion.

## How to run

```bash
python3 main.py            # writes the line to /output/entry.txt
python3 main.py out.txt    # or to a path of your choice
```

Pure Python standard library; no dependencies. The entry is asserted
to be at most 160 characters and a single line at import time, so the
script fails loudly rather than submitting something over the limit.
