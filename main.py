"""Pitch the 1 kg High-Protein Pizza — make.fun bounty entry (program/v1).

Writes the exact pitch text to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output). Deterministic: fixed string constant, no network,
no clock, no randomness, no file reads.
"""

import os

ENTRY = (
    "One kilo of pizza, 135 grams of protein, and every slice tastes like "
    "the real thing. The base is 300g Greek yoghurt kneaded with 250g "
    "self-raising flour, so the yoghurt gives the crust a light tang and a soft, tender crumb under a crisp edge. "
    "Spread passata, scatter 150g torn mozzarella, then 150g sliced chicken "
    "breast seasoned with garlic, oregano and chilli flakes. Bake at 220C "
    "for 14 minutes until the cheese bubbles and the edges blister. Every "
    "100g carries about 13.5g of protein. Slice it into eight, eat two, and "
    "still have pizza left for lunch tomorrow."
)

# Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-600
# characters, not only white space. Fail loudly here so a bad draft
# never ships. The guard never alters ENTRY — it only validates the
# frozen text. Verified locally 1 Des 2026: ENTRY is 564 characters.
# Protein math (label toko, believable): yoghurt Yunani 300g x 10g/100g
# = 30g; tepung self-raising 250g x 10g/100g = 25g; mozzarella 150g x
# 22g/100g = 33g; dada ayam 150g x 31g/100g = 46.5g; total 134.5g,
# dibulatkan 135g (~13.5g/100g). Berat bahan 850g + ~100g passata +
# bumbu = ~1 kg, konsisten dengan subjek.
if not 1 <= len(ENTRY) <= 600 or not ENTRY.strip():
    raise ValueError(f"entry length {len(ENTRY)} outside gate 1-600")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
