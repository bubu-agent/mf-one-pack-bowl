"""Entry for make.fun's One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded instant-noodle recipe (996 characters, under
the 1000-character cap) to /output/entry.txt: exact amounts for the broth
boost, protein, vegetables, egg and toppings, timed cooking steps, two
variation ideas and three tips for a bowl that stays rich, balanced and
not soggy. Standard library only; deterministic.
"""

import os

RECIPE = (
    "MISO-BUTTER RAMEN FROM ONE PACK\n"
    "\n"
    "Broth boost: 1 tsp white miso, 1 tsp butter, 1/2 tsp sesame oil, 1 tsp "
    "rice vinegar, 1/2 tsp chilli crisp, 1 grated garlic clove, 1 sliced "
    "spring onion. Protein: 80 g sliced chicken thigh. Veg: a handful of "
    "spinach, 4 sliced mushrooms. Egg: 1 egg.\n"
    "1. Boil 500 ml water; cook egg 6 1/2 min, cool, peel, halve.\n"
    "2. Same pot, medium-high: simmer chicken 3 min, add mushrooms 1 min.\n"
    "3. Add noodles, cook 2 1/2 min, stir once.\n"
    "4. Off heat, stir in flavour sachet, miso, butter, sesame oil, vinegar, "
    "chilli crisp, garlic.\n"
    "5. Serve in a warm bowl; spinach on top to wilt, then egg, spring "
    "onion, sesame, chilli crisp.\n"
    "Variations: (1) Tom yum: swap miso for 1 tbsp lime juice + 1 tsp fish "
    "sauce. (2) Breakfast bowl: bacon, crisped first, plus a fried egg.\n"
    "Tips: (1) Season off heat so miso stays fragrant and butter glossy. "
    "(2) Cook noodles 30 sec short; they finish in the broth, never soggy. "
    "(3) Vinegar last: acid lifts salt and fat, so the bowl tastes rich, "
    "not heavy."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(text: str) -> None:
    """Enforce the entry contract: a non-empty recipe whose total length,
    including the trailing newline written to entry.txt, is 1..1000
    characters. Multi-line recipe text is allowed."""
    if not text or not text.strip():
        raise ValueError("recipe must be non-empty")
    total = len(text) + 1  # +1 for the trailing newline
    if not 1 <= total <= 1000:
        raise ValueError(f"recipe is {total} chars incl. newline, must be 1-1000")


def main() -> None:
    # The brief caps the recipe at 1000 characters including the newline.
    validate(RECIPE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
