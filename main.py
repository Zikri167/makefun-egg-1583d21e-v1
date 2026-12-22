#!/usr/bin/env python3
"""One egg, upgraded by one pantry savior: chili crisp.

Why it works: frying the egg directly in the chili-crisp oil crisps the
white's edges while the crunchy, garlicky bits spooned over the jammy yolk
add heat, salt, and texture a plain egg lacks -- one spoonful, no extra steps.
"""
import os

LINE = (
    "Fry one egg right in a spoonful of chili crisp — that one spoonful is "
    "the oil, sauce, and crunch: lacy edges, jammy yolk, garlicky heat in 3 minutes."
)

assert len(LINE) <= 180, len(LINE)
assert "\n" not in LINE


def main() -> None:
    out_dir = "/output"
    if os.path.isdir(out_dir) and os.access(out_dir, os.W_OK):
        path = os.path.join(out_dir, "entry.txt")
    else:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
