#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes a single original sales line to /output/entry.txt.
Deterministic: no network, no clock, no randomness.
"""

import os

LINE = (
    "Vampire, you've spent 400 years dodging the sun \u2014 one bottle "
    "of SPF 50 turns it into weather, so buy it and meet the daylight "
    "you've only heard about."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
