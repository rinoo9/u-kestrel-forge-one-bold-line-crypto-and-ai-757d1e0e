#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, checkable prediction about crypto and AI in 2027
to /output/entry.txt. Pure standard library, deterministic, no network.
"""

import os

ENTRY = (
    "By December 2027, an autonomous AI agent will execute a single "
    "on-chain trade larger than $1 billion with no human signing, "
    "approving, or watching it."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    if not line or not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > 200:
        raise ValueError("entry must be at most 200 characters")
    return line


def main():
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
