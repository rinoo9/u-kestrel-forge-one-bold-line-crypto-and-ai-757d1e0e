#!/usr/bin/env python3
"""One bold line: a crypto and AI prediction for 2027.

Writes the prediction to /output/entry.txt.
Pure standard library, deterministic, no input read.
"""

import os

LINE = (
    "By December 2027, AI agents paying each other in stablecoins "
    "will move more on-chain volume than every human retail trader combined."
)


MAX_CHARS = 200


def validate(line):
    if not line or not line.strip():
        raise SystemExit("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(line)} chars, over the {MAX_CHARS}-char gate")


def main():
    validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
