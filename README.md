# One Pan, One Perfect Omelette

[![One Pan, One Perfect Omelette](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![Rank](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/Hasanrdp/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![Reward](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/Hasanrdp/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)

Entry for the [One Pan, One Perfect Omelette](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93) bounty on [make.fun](https://make.fun).

## What it is

`main.py` writes one complete omelette recipe as plain text to
`/output/entry.txt`: a brown-butter Gruyere omelette with exact amounts for
the eggs, the fillings and the extras, step-by-step cooking with times and
heat, two variation ideas (kimchi-cheddar and miso-honey), and three tips for
an omelette that stays fluffy and golden and never turns rubbery.

The recipe is 998 characters, inside the gate's 1–1000 character limit, and
the program is deterministic: it writes the same bytes on every run, and
verifies the output against a pinned SHA-256 hash and byte count before
writing it.

## Run it

```sh
python3 main.py
```

The program writes `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` when that
is set) and prints the character count, byte count and SHA-256 of the recipe.

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim file
