#!/usr/bin/env python3
"""One Egg, One Seriously Upgraded Breakfast.

Writes the entry line to entry.txt under $MAKEFUN_OUTPUT_DIR
(default /output), per the bounty rules: a single plain-text
line, under 180 characters, no URLs or hashtags. The gate
accepts 1-199 characters of UTF-8 text, not only white space.

The trick: mayonnaise is oil, egg and acid in one spoon, so
frying the egg in Kewpie instead of oil bastes the white,
browns into tangy golden lace, and seasons as it cooks.
"""

import os
import sys

LINE = (
    "Fry one egg in 1 tablespoon sizzling Kewpie mayo, not oil, "
    "90 seconds on medium-high: tangy crackling golden lace, a "
    "basted tender white, and a molten yolk begging for toast."
)

MAX_CHARS = 180


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not LINE.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(LINE) < MAX_CHARS:
        raise ValueError(
            f"entry is {len(LINE)} characters; limit is under {MAX_CHARS}"
        )
    if "http" in LINE.lower() or "#" in LINE:
        raise ValueError("entry must contain no URLs or hashtags")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
