#!/usr/bin/env python3
"""Write one complete omelette recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.

Smoky chorizo & manchego, with exact amounts, timed steps, two
variations and three tips for a fluffy, golden, never-rubbery result.
Standard library only.
"""

import os


def build_recipe() -> str:
    title = "Smoky Chorizo & Manchego Omelette"
    ingredients = (
        "You need: 3 large eggs, 1 tbsp milk, 1 tbsp butter, "
        "30 g chorizo (diced), 30 g manchego (grated), "
        "2 tbsp red pepper (diced), 1 spring onion (sliced), "
        "salt and smoked paprika."
    )
    steps = [
        "Whisk eggs, milk, salt and paprika 20 seconds, until blended.",
        "Melt butter in a 20 cm pan over medium heat, 1 min, until foaming.",
        "Fry chorizo and pepper 1 minute.",
        "Pour in the eggs. On medium-low, stir gently with a spatula 20 seconds, until soft curds.",
        "Scatter the manchego and spring onion; cook 1 min, until edges set and centre is glossy.",
        "Fold, slide onto a plate and rest 30 seconds.",
    ]
    numbered = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(steps))
    variations = (
        "Variations: Mushroom & Gruyere — 60 g sliced mushrooms, sauteed "
        "2 min, instead of chorizo. Green & Goat — spinach, wilted 30 sec, "
        "plus 30 g goat's cheese and lemon zest."
    )
    tips = (
        "Tips: (1) Medium-low heat only — high heat turns eggs rubbery. "
        "(2) Off the heat while the centre is glossy; it finishes on the "
        "plate. (3) Don't over-whisk: streaks of white keep it fluffy."
    )
    return "\n\n".join([title, ingredients, numbered, variations, tips]) + "\n"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(build_recipe())


if __name__ == "__main__":
    main()
