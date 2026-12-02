#!/usr/bin/env python3
"""Midnight Toast entry: writes the recipe deterministically to /output/entry.txt."""

import os

RECIPE = (
    "Midnight Grilled Peanut-Butter & Honey Toast\n"
    "\n"
    "One thick slice of white bread, and four pantry ingredients: "
    "1 tbsp butter, 1 tbsp smooth peanut butter, 1 tsp honey, "
    "a pinch of cinnamon.\n"
    "\n"
    "Spread on the peanut butter, drizzle the honey, "
    "and dust with cinnamon. Butter the outside of the bread. "
    "Melt the butter in a pan over medium heat and fry the "
    "toast butter-side down for 2 minutes, until golden and crisp. "
    "Flip and fry 1 minute more, so the peanut butter turns warm and "
    "melty and the honey caramelises at the edges. "
    "Eat it hot, sticky-sweet and crunchy, in under 5 minutes."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters.
    assert 1 <= len(RECIPE) <= 600, f"recipe is {len(RECIPE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
