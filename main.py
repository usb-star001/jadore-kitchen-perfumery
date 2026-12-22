"""Writes the entry recipe for the make.fun bounty
"Kitchen Perfumery: An Inspired-by J'adore Recipe".

The grader runs this program and reads /output/entry.txt.
The recipe must be at most 900 characters, use all 18 public
J'adore notes in their layers, give grams per ingredient,
beginner mixing/maceration steps, a curing time, and
patch-test safety.

Revision note: after an adversarial review the equal 1g doses
were reshaped into a hierarchy — jasmine 3g leads the heart,
musk 2g anchors the base, magnolia/lily/rose sit at 1.5g, and
the fruity/powdery notes drop to 0.5g traces so they support
rather than bury the floral core. IFRA/supplier skin limits
and a finished-blend patch test were added.
"""

import os

RECIPE = """Jasmine 3g, Musk 2g — J'adore-inspired 100g, 20%
Original blend, not proprietary; fragrance-oil minis per note, 0.5g scale, dark bottle.
TOP 7g: pear 2, magnolia 1.5, melon 1, peach 1, bergamot 1, mandarin 0.5.
HEART 9g: jasmine 3, lily-of-the-valley 1.5, rose 1.5, tuberose 1, freesia 0.5, orchid 0.5, plum 0.5, violet 0.5.
BASE 4g: musk 2, vanilla 1, cedar 0.5, blackberry 0.5.
Perfumer's alcohol 80g (7+9+4+80=100g, 20% oils).
Tare bottle; base, tare, heart, tare, top. Layers self-check. Alcohol to 100g, cap, shake 30s, label date.
Macerate 14 days dark, shake daily, rest 2 days. Test day 7/14: pear-magnolia, then jasmine-rose over musk. Sharp? Rest 7, never water.
Patch test 1 drop finished blend inside elbow, wait 24h; skip if itchy/red. Mind IFRA/supplier skin limits; off eyes, broken/sun-exposed skin, flames.
Wear 2 sprays when day-14 strip holds jasmine at 6h; expect 4-6h."""

NOTES = ("pear", "melon", "magnolia", "peach", "mandarin", "bergamot",
         "jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
         "orchid", "plum", "violet", "musk", "vanilla", "cedar", "blackberry")
LAYERS_G = {"top": 7, "heart": 9, "base": 4}
OILS_G = {"pear": 2, "magnolia": 1.5, "melon": 1, "peach": 1,
          "bergamot": 1, "mandarin": 0.5, "jasmine": 3,
          "lily-of-the-valley": 1.5, "rose": 1.5, "tuberose": 1,
          "freesia": 0.5, "orchid": 0.5, "plum": 0.5, "violet": 0.5,
          "musk": 2, "vanilla": 1, "cedar": 0.5, "blackberry": 0.5}
ALCOHOL_G = 80


def check(recipe: str) -> None:
    """Fail loudly if the recipe breaks the bounty's form rules."""
    assert recipe.strip(), "recipe must not be blank"
    assert len(recipe) <= 900, "gate allows at most 900 characters"
    low = recipe.lower()
    for note in NOTES:
        assert note in low, f"missing public note: {note}"
    assert sum(LAYERS_G.values()) + ALCOHOL_G == 100, "grams must sum to 100g"
    assert sum(OILS_G.values()) == 20, "oils must total 20g (20% load)"
    assert set(OILS_G) == set(NOTES), "every note needs a gram amount"
    assert "macerate 14 days" in low, "curing time missing"
    assert "patch test" in low, "patch-test safety missing"
    assert "24h" in low, "patch-test wait missing"


def main() -> None:
    check(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
