#!/usr/bin/env python3
"""Cold brew concentrate recipe entry: writes one recipe to /output/entry.txt."""
import os

RECIPE = (
    "100g extra-coarse coffee + 600g cold water (1:6) in a jar. "
    "Stir, cover, steep 18h in fridge. Paper-filter, never squeeze. "
    "Dilute 1:2. Stop at 18h: longer pulls bitter compounds."
)


def main():
    # Gate: 1-180 UTF-8 characters. This recipe is 177 characters.
    assert 1 <= len(RECIPE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
