"""Write one short inspired-by Madam Moiselle perfume recipe.

The commercial formula is proprietary; this original recreation follows
only the public scent notes. Three candidate balances were considered:
a citrus-heavy one, a rose-heavy one, and the balanced version below,
which keeps the bright citrus opening, the rose-jasmine heart, and the
patchouli-musk base in the proportions the profile is known for, at a
followable roughly ten-percent strength in a 30 ml bottle.
"""

import os

ENTRY = (
    "30ml inspired-by: drops in 27ml alcohol: top orange7 mandarin6 "
    "bergamot5 orange-blossom4; heart Turkish rose7 jasmine5 ylang3 "
    "mimosa3; base patchouli6 white-musk5 vanilla3 vetiver2 tonka2 "
    "opoponax2. "
    "Seal dark/cool 14d, shake daily, filter. "
    "Patch-test; no flame/eyes/broken skin."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
