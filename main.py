"""Write one home cold brew concentrate recipe to the entry file."""

import os

RECIPE = (
    "100g fresh coarse (sea-salt) coffee + 800g cold water (1:8) in jar; "
    "stir, cover, steep 14h on counter. Strain, never squeeze grounds "
    "(bitterness!). Dilute 1:1 with water over ice."
)

LIMIT = 180


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def checked_recipe():
    text = " ".join(RECIPE.split())
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(len(text))
    return text


def main():
    text = checked_recipe()
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    print(len(text))


if __name__ == "__main__":
    main()
