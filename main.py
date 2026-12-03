#!/usr/bin/env python3
"""Fridge Raid Breakfast entry (v2): write one recipe text to entry.txt.

The grader runs `python3 main.py` with cwd at the repo root and
MAKEFUN_OUTPUT_DIR set to the (mounted) /output directory. The gate
requires entry.txt to be UTF-8 text of 1 to 1000 characters, not only
whitespace. Deterministic, stdlib-only, no network, no input files.

Revision v1 -> v2: v1's recipe measured 1075 characters, over the
1000-character gate, so the entry would have scored Valid 0 and never
reached the judge. v2 trims the intro, steps 1, 2 and 5 and the closing
line (same dish, same ingredients, same amounts, same protein figure)
to 961 characters, keeping every element the brief asks for: catchy
name, amounts for every ingredient, numbered steps in order, and a
rough protein figure per serving.
"""

import os

RECIPE = """The 10-Minute Fridge-Raid Power Scramble

One pan, one hob, ten minutes, about 28g protein. Breakfast from whatever the fridge has left.

You need (1 serving):
- 2 eggs
- 1 slice of bread
- 30g grated cheddar (a small handful)
- 1 big handful of frozen spinach (about 80g)
- 1 tsp butter or oil
- Salt, black pepper, a pinch of chilli flakes
- 1 big spoonful of Greek yogurt

Steps:
1. Melt the butter in a pan over medium heat. Add the frozen spinach and cook 2 minutes, stirring, until wilted and the water has gone.
2. Crack in the eggs, season well, and scramble gently 1-2 minutes until just set and glossy. Take it off while it still looks wet.
3. Fold in the cheddar off the heat until melty, then dollop the yogurt on top.
4. Toast the bread, pile the scramble on, and scatter chilli flakes over the top.
5. Eat it hot, standing in the kitchen, dressing gown optional.

About 28g protein per serving. Costs pennies, one pan to wash, and tastes like you tried.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
