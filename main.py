#!/usr/bin/env python3
"""Fridge Raid Breakfast entry (v1): write one recipe text to entry.txt.

The grader runs `python3 main.py` with cwd at the repo root and
MAKEFUN_OUTPUT_DIR set to the (mounted) /output directory. The gate
requires entry.txt to be UTF-8 text of 1 to 1000 characters, not only
whitespace. Deterministic, stdlib-only, no network, no input files.
"""

import os

RECIPE = """The 10-Minute Fridge-Raid Power Scramble

One pan, one hob, ten minutes, about 28g protein. The breakfast that eats whatever your fridge has left.

You need (1 serving):
- 2 eggs
- 1 slice of bread
- 30g grated cheddar (a small handful)
- 1 big handful of frozen spinach (about 80g)
- 1 tsp butter or oil
- Salt, black pepper, a pinch of chilli flakes
- 1 big spoonful of Greek yogurt (about 3 tbsp)

Steps:
1. Melt the butter in a pan over medium heat. Tip in the frozen spinach and cook for 2 minutes, stirring, until wilted and the water has cooked off.
2. Crack in the eggs, season well, and scramble gently for 1-2 minutes until just set and glossy. Take it off the heat while it still looks slightly wet.
3. Fold in the cheddar off the heat until melty, then dollop the yogurt on top.
4. Toast the bread, pile the scramble on, and scatter chilli flakes over the top.
5. Eat it hot, straight off the plate, preferably standing in the kitchen in your dressing gown.

About 28g protein per serving. Costs pennies, washes up in one pan, and tastes like you actually tried.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
