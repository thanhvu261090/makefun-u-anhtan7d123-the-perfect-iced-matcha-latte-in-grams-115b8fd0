"""Write a short iced matcha latte recipe, every quantity in grams."""

import os

ENTRY = (
    "Sift 4g ceremonial matcha into a bowl, add 12g sugar and 50g water "
    "at 78°C, and whisk in a fast W motion for 20 seconds until smooth, "
    "glossy and lightly foamy. Fill a tall glass with 100g ice, pour in "
    "170g cold milk, then slowly pour the matcha over the back of a spoon "
    "so it floats in a green layer. Stir once before drinking. Tip: 78°C "
    "water, never boiling, keeps matcha sweet and vivid, not bitter."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
