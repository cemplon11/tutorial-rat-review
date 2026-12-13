#!/usr/bin/env python3
"""A game character's one-line Yelp review of how you play."""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 Would not be controlled again: he "
    "hoards 400 health potions for the final boss, then dies to a "
    "tutorial rat, bag still full."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"entry line out of gate: {len(LINE)} chars"
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
