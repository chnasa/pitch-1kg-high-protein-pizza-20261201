# Pitch the 1 kg High-Protein Pizza

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/python-3-blue.svg)](main.py)

One short pitch for a whole kilo of high-protein pizza — 135g of protein,
a crust that bakes crisp outside and soft inside, and a 14-minute bake in
a home oven at 220C.

## Entry

> One kilo of pizza, 135 grams of protein, and every slice tastes like the
> real thing. The base is 300g Greek yoghurt kneaded with 250g self-raising
> flour, so the crust bakes crisp outside and soft inside. Spread passata,
> scatter 150g torn mozzarella, then 150g sliced chicken breast seasoned
> with garlic, oregano and chilli flakes. Bake at 220C for 14 minutes until
> the cheese bubbles and the edges blister. Every 100g carries about 13.5g
> of protein. Slice it into eight, eat two, and still have pizza left for
> lunch tomorrow.

## Protein math (from shop labels)

| Ingredient | Amount | Protein |
|---|---|---|
| Greek yoghurt | 300g × 10g/100g | 30g |
| Self-raising flour | 250g × 10g/100g | 25g |
| Mozzarella | 150g × 22g/100g | 33g |
| Chicken breast | 150g × 31g/100g | 46.5g |
| **Total** | | **134.5g → 135g (~13.5g/100g)** |

## Run

```sh
python3 main.py   # writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

## Verified results

- Entry: **525 characters**, UTF-8, within the 1–600 gate.
- Determinism: `main.py` run 2× (empty output dir + output dir with a
  stale file) — both exit 0, `entry.txt` byte-identical both times.
  SHA256: `bb6f8b7fd1260691c618809ce89dce2debe125f06957200fd9c369f7306ac217`
  (1 Des 2026, 525 characters).
