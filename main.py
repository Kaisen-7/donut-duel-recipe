"""Donut Duel — writes the recipe to /output/entry.txt."""
import os

TEXT = (
    "Brown-butter glazed donuts (12). Dough: 500g bread flour, 60g sugar, "
    "7g instant yeast, 8g salt, 240ml warm milk (38C), 2 eggs, 60g soft "
    "butter, 1 tsp vanilla, 1/2 tsp nutmeg. Mix all but butter 3 min; add "
    "butter, knead 8 min until smooth and elastic. Rise covered 60-75 min, "
    "until doubled. Roll 1.5cm thick, cut 8cm rings with 3cm holes, proof "
    "on floured parchment 30 min until puffy. Fry in 5cm of 175C neutral oil, "
    "45-60 seconds per side, until deep golden; drain on a rack 2 min. "
    "Glaze: brown 80g butter until nutty, whisk with 250g icing sugar, "
    "60ml warm milk, 1 tsp vanilla, pinch of salt. Dip warm donuts once, "
    "let set 5 min, dip again. Eat within the hour, while the crumb is "
    "still steaming and the glaze crackles."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, "entry must fit the 1000-character gate"
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    else:
        print(TEXT)


if __name__ == "__main__":
    main()
