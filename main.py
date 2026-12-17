#!/usr/bin/env python3
"""Write a luxury vanilla-coffee room scent recipe to entry.txt.

Deterministic, standard library only, no network access.
"""

import os
import sys

RECIPE = """Velvet Vanilla-Coffee Simmer Pot
Ingredients: 500 ml water; 3 tbsp whole coffee beans, lightly cracked; 1 vanilla pod, split, seeds scraped in; 1 tbsp dark brown sugar; 1 tsp cocoa powder; 2 orange-zest strips (5 cm, no pith); 1/8 tsp fine sea salt.
Steps: 1) Add all, pod included, to a 1-litre pan. Cracked beans scent slowly without bitterness; salt rounds the roast. 2) Bring just to a boil, then drop to a bare simmer. 3) Simmer uncovered 35 minutes, stirring at 10 minutes; add 100 ml hot water if halved. 4) Switch off; let pan cool in the room.
Scent: vanilla cream folded into roast coffee, cocoa-caramel underneath, orange lifting the top - plush, warm, never cloying.
Room scent only: never apply to skin or drink. Keep from children and pets; never leave unattended."""


# Ingredient balance: cracked whole beans (not ground) release roast slowly
# without bitterness; vanilla pod + brown sugar supply the creamy sweetness;
# cocoa deepens the base, orange zest lifts the top, and the tiny salt pinch
# rounds the roast so the sweetness never turns cloying.
REQUIRED_ELEMENTS = (
    "500 ml water",        # quantified base
    "3 tbsp",              # coffee quantity with unit
    "1 vanilla pod",       # vanilla quantity
    "35 minutes",          # timed simmer step
    "Room scent only",     # safety / room-only note
    "never apply to skin",
)


def validate(recipe: str) -> list[str]:
    """Return problems with the recipe text (empty list means valid)."""
    problems = []
    if not (1 <= len(recipe) <= 800) or not recipe.strip():
        problems.append(f"length {len(recipe)} outside 1-800 characters")
    for element in REQUIRED_ELEMENTS:
        if element not in recipe:
            problems.append(f"missing required element: {element!r}")
    # Exact-output hygiene: the gate reads the file as-is, so forbid any
    # leading/trailing whitespace, trailing newline, CR, or blank lines
    # that would silently inflate the character count.
    if recipe != recipe.strip():
        problems.append("leading or trailing whitespace/newline")
    if "\r" in recipe:
        problems.append("carriage return (use LF only)")
    if "\n\n" in recipe:
        problems.append("blank line")
    if any(line != line.rstrip() for line in recipe.split("\n")):
        problems.append("trailing whitespace on a line")
    return problems


def main() -> int:
    problems = validate(RECIPE)
    if problems:
        for problem in problems:
            print(f"Invalid recipe: {problem}", file=sys.stderr)
        return 1

    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        # Probe writability; fall back to a local output directory if needed.
        probe = os.path.join(output_dir, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)

    print(f"Wrote {len(RECIPE)} characters to {output_path}")
    print(RECIPE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
