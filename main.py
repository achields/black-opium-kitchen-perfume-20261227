#!/usr/bin/env python3
"""Emit the inspired-by Black Opium kitchen perfume recipe.

The blend is built so bitter coffee leads vanilla: a deep gourmand,
never a milky cafe drink. Output goes to entry.txt in the directory
named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
import sys

RECIPE = """Inspired-by Black Opium. Small batch: 30.00 g at 14% aroma. Use dark bitter black coffee CO2, not sweet coffee flavor oil, and vanilla absolute, not vanilla extract. Coffee leads vanilla so this is a deep gourmand, not a cafe.

Weigh on a 0.01 g scale:
black coffee CO2 extract 1.20 g
vanilla absolute 1.00 g
jasmine absolute 0.18 g
orange blossom absolute 0.22 g
pear accord 0.26 g
pink pepper EO 0.16 g
patchouli EO 0.64 g
cedarwood EO 0.54 g
perfumer's alcohol 25.80 g

Warm vanilla in a closed vial until pourable. In a 30 ml glass bottle weigh patchouli, cedar, vanilla, coffee, then jasmine, orange blossom, pear, pink pepper. Add alcohol, cap, invert 20 times.

Macerate 28 days cool and dark; invert every 3 days. Filter, cure 7 days. The dry-down should read roasted and bitter under vanilla, never milky or sugary.

Patch test: inner wrist, 24 h. Wear only if clear; stop if redness or itch. External use only. Keep away from eyes, flame, and children."""

NOTES = [
    "black coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedar",
]

GRAMS = [1.20, 1.00, 0.18, 0.22, 0.26, 0.16, 0.64, 0.54, 25.80]


def check_recipe(text):
    """Refuse to ship a recipe that breaks the brief's gates."""
    problems = []
    if not 1 <= len(text) <= 1000:
        problems.append("length %d outside 1..1000" % len(text))
    lowered = text.lower()
    for note in NOTES:
        if note not in lowered:
            problems.append("missing note: " + note)
    for marker in ("macerat", "cure", "patch test", "weigh"):
        if marker not in lowered:
            problems.append("missing step marker: " + marker)
    if abs(sum(GRAMS) - 30.00) > 0.001:
        problems.append("gram amounts do not total 30.00 g")
    if GRAMS[0] <= GRAMS[1]:
        problems.append("coffee must lead vanilla")
    return problems


def main():
    text = RECIPE.strip()
    problems = check_recipe(text)
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(target, encoding="utf-8") as handle:
        if handle.read() != text:
            print("written recipe differs from checked recipe", file=sys.stderr)
            return 1
    aroma = sum(GRAMS[:-1])
    print(
        "OK entry.txt %d chars, %.2f g aroma in %.2f g batch (%.0f%%)"
        % (len(text), aroma, sum(GRAMS), 100.0 * aroma / sum(GRAMS))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
