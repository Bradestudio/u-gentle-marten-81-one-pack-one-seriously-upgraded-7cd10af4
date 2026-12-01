#!/usr/bin/env python3
"""Entry program for make.fun competition
u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4
"One Pack, One Seriously Upgraded Bowl".

Writes one complete upgraded instant-noodle recipe (992 chars,
within the 1-1000 character gate) to /output/entry.txt.
Standard library only. No network, no file reads, no imports
beyond the standard library.
"""

import os

ENTRY = """GARLIC-BUTTER MISO NOODLES

BROTH (400 ml water): seasoning sachet, 1 tbsp miso, 1 tsp butter, 1 tsp soy sauce, 1 tsp sesame oil, 1/2 tsp sugar, 1/4 tsp chilli.
PROTEIN: 80 g chicken thigh.
VEGETABLES: 60 g cabbage, 40 g spring onion, 30 g sweetcorn.
EGG: 1 egg. TOPPINGS: 1 tbsp sesame seeds, 1 tsp fried garlic, 1 lime wedge.

METHOD (12 min, one pot):
1. Boil water on high; whisk in miso, butter, soy, sugar, chilli.
2. Add chicken; medium heat, 3 min.
3. Add noodles + sachet; medium-high 2 min, stir once.
4. Add cabbage, corn; 1 min.
5. Crack in egg, lid on, low 2 min — white set, yolk runny.
6. Off heat; rest 1 min; bowl up. Top: onion, sesame, garlic, lime.

VARIATIONS: (1) Spicy peanut — peanut butter + sriracha instead of miso. (2) Green garden — tofu instead of chicken, peas + spinach in step 4.

TIPS: (1) Past 3 min noodles go soggy; they finish while resting. (2) Miso first — it seasons the water, not just the surface. (3) Lime last, off heat, so the broth stays bright."""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
