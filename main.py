#!/usr/bin/env python3
"""One Pan, One Perfect Omelette -- make.fun entry.

Writes one complete omelette recipe to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, falling back to ./out/).
Standard library only, no network, deterministic: the same text
is written on every run.
"""

import os
import sys

RECIPE = """ONE PAN, ONE PERFECT OMELETTE - serves 1

3 large eggs, 1 tbsp butter, 2 tbsp milk, 30 g grated Gruyere, 2 tbsp diced ham, 1 tbsp chopped chives, salt and pepper.

1. Whisk the eggs, milk, salt and pepper for 20 seconds, just until blended.
2. Melt the butter in a 20 cm non-stick pan over medium heat for 1 minute, until foaming but not brown.
3. Pour in the eggs. Stir slowly for 20 seconds, then leave for 30 seconds to set.
4. Scatter the cheese, ham and chives over one half. Cook 30 seconds more, until the top is barely wet.
5. Fold into a golden half-moon, slide onto a warm plate and rest for 30 seconds.

Variations: (1) Mushroom and thyme - swap the ham for sauteed mushrooms and a pinch of thyme. (2) Smoked salmon and dill - swap the cheese for cream cheese, add salmon and dill after folding.

Tips: (1) Medium heat only - high heat makes rubber. (2) Take it off while the top still glistens; it sets on the plate. (3) A splash of cold water in the eggs adds lift.
"""


def main():
    # Gate guard: the sealed scorer needs UTF-8 text of 1-1000
    # characters, not only white space. Fail loudly rather than
    # ever writing an invalid entry.
    if not RECIPE.strip() or not 1 <= len(RECIPE) <= 1000:
        print(
            "error: recipe is %d characters, outside the 1-1000 gate"
            % len(RECIPE),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
