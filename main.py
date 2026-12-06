"""One Perfect Dish: Nasi Liwet Solo.

A small program whose only job is to write one concrete Indonesian
recipe to /output/entry.txt, exactly as the bounty asks. The output is
fully deterministic: the same recipe, byte for byte, on every run.
"""

import os

RECIPE = """NASI LIWET SOLO - rice steamed in coconut milk, the way Solo cooks it. Serves 4.

The rice: 400 g jasmine rice, rinsed; 500 ml thin coconut milk; 2 salam leaves; 2 lemongrass stalks, bruised; 3 garlic cloves, sliced; 1 tsp salt.

To serve: 200 g shredded ayam kampung, fried crisp; 150 g labu siam, julienned and stir-fried with garlic; 2 boiled eggs, halved; fried shallots; sambal terasi.

1. Rinse the rice until the water runs clear, then tip it into a pot with the coconut milk, salam, lemongrass, garlic and salt.
2. Bring to a gentle boil, stir once, cover, turn the heat to its lowest, and steam 25 minutes without lifting the lid.
3. Rest 10 minutes, fluff with a fork, and fish out the leaves and stalks.
4. Spoon the rice into a mound, crown it with chicken, labu siam and egg, and scatter fried shallots over everything.

Lift the lid and the steam smells of coconut, salam and woodsmoke - sweet, savoury, unmistakably Solo. One spoonful and the whole table goes quiet."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()
