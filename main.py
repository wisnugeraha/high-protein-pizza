"""Entry for make.fun: Pitch the 1 kg High-Protein Pizza.

Writes the one-liner pitch to /output/entry.txt (1-600 characters,
per the kit gate) and prints it to stdout.
"""

import os

# Protein maths behind the "over 120 g" claim (whole 1 kg pizza):
# 250 g chicken breast ~78 g + 150 g mozzarella ~33 g +
# 200 g Greek yoghurt ~20 g + 250 g flour ~25 g = ~156 g total,
# so "over 120 g" is a conservative, believable figure.
ENTRY = (
    "One kilo of pizza, over 120 g of protein \u2014 and it still tastes like "
    "pizza. The base is Greek-yoghurt dough: 200 g thick yoghurt kneaded "
    "into 250 g flour, rolled thin and baked till golden and crisp at the "
    "edges. On top: rich tomato sauce, 250 g sliced chicken breast, 150 g "
    "mozzarella and a handful of cherry tomatoes. Chicken and cheese do the "
    "heavy lifting; the yoghurt dough adds more. Fifteen minutes at 220\u00b0C "
    "in a home oven, no special kit, nothing fancy to buy. Slice it, share "
    "it \u2014 or eat the lot: a whole kilo that fills you up instead of "
    "weighing you down."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
