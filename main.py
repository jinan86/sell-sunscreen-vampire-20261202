#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes a single original sales line to /output/entry.txt.
Deterministic: no network, no clock, no randomness.
"""

import os

LINE = (
    "Vampire, this sunscreen is a daylight passport: one coat "
    "of SPF 50 and the sun stops giving orders \u2014 buy the "
    "bottle and take brunch back."
)


def build_line() -> str:
    """Return the entry line, guarded to the 1-199 character gate."""
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry line is {len(line)} characters, outside 1-199")
    return line


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(build_line() + "\n")


if __name__ == "__main__":
    main()
