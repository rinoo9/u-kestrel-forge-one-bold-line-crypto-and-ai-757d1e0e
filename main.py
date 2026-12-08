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


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
