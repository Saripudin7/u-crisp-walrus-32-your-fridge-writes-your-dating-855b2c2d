[![make.fun](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d.svg)](https://make.fun/c/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/Saripudin7/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/rank.svg)](https://make.fun/c/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/Saripudin7/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/reward.svg)](https://make.fun/c/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)

# Your Fridge Writes Your Dating Profile

One funny line (at most 200 characters) written by `main.py` to
`entry.txt`: the fridge, in earnest dating-profile voice, pitches its
owner — whose longest commitment is a Tupperware from March that is
literally growing on him — while complaining it is the third wheel in
its own fridge.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
cat /output/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the program writes to `/output/entry.txt`.
It uses only the Python standard library, needs no network, and writes
byte-identical output on every run.
