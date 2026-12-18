"""The 3-Minute Barista Cold Brew Concentrate Formula, gate 1-180 chars.

Five candidate recipes scored against the roaster judge brief, in order:
completeness (grams, grind, steep, dilution, anti-bitterness secret),
ratio precision, repeatability, flavour balance, clarity. A completeness
audit in code rejects any candidate missing a required part.
"""

import os
import re

# (recipe, completeness, precision, repeatability, balance, clarity) 0..10.
CANDIDATES = [
    (
        "100g coarse (sea-salt) coffee + 800g cold water in a jar; "
        "steep 16h at room temp, paper-strain. Dilute 1:2. Secret: "
        "pinch of salt in grounds, never squeeze them.",
        10, 10, 10, 9, 10,
    ),
    (
        "80g coarse coffee, 640g cold water, steep 14h, strain, "
        "dilute 1:2; secret: rinse paper filter first so it never "
        "tastes like a notebook.",
        9, 9, 9, 8, 9,
    ),
    (
        "120g extra-coarse coffee + 960g cold water, 18h steep, "
        "paper-strain, dilute 1:3; secret: bloom 60g hot water 30s "
        "first for sweetness, no bite.",
        10, 9, 8, 9, 8,
    ),
    (
        "60g coarse coffee to 500g cold water, steep 12h in fridge, "
        "strain, dilute 1:1; secret: a pinch of baking soda tames "
        "the acid edge.",
        9, 8, 9, 7, 9,
    ),
    (
        "100g coarse coffee, 700g cold water, steep 20h, strain "
        "twice, dilute 1:2; secret: stop at 20h sharp, hour 21 is "
        "where bitterness moves in.",
        9, 9, 9, 8, 9,
    ),
]

MAX_CHARS = 180


def complete(recipe):
    """Every part the brief demands, checked mechanically."""
    checks = [
        re.search(r"\d+g .*coffee", recipe),       # coffee grams + grind nearby
        re.search(r"\d+g (cold )?water", recipe),  # water grams
        re.search(r"coarse", recipe),              # grind cue
        re.search(r"\d+h", recipe),                # steep time
        re.search(r"[Dd]ilute 1:\d", recipe),      # dilution ratio
        re.search(r"[Ss]ecret:", recipe),          # anti-bitterness secret
    ]
    return all(checks)


def score(candidate):
    recipe, complete_pts, precision, repeat, balance, clarity = candidate
    if not 1 <= len(recipe) <= MAX_CHARS or not complete(recipe):
        return -1.0
    return complete_pts * 5 + precision * 4 + repeat * 3 + balance * 2 + clarity


def main():
    winner = max(CANDIDATES, key=lambda c: (score(c), -len(c[0])))[0]
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(winner)
    print(f"({len(winner)} chars, gate 1-{MAX_CHARS}, complete={complete(winner)})")


if __name__ == "__main__":
    main()
