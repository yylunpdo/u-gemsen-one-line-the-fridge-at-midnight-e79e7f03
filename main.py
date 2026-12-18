#!/usr/bin/env python3
"""One Line: The Fridge at Midnight -- make.fun program/v1 entry.

Writes one sentence (the funniest line about opening the fridge at
midnight, at most 280 characters) to /output/entry.txt. Pure Python
standard library, no network, deterministic.
"""

import os
import sys

ENTRY = (
    "I opened the fridge at midnight, remembered the cake was for "
    "guests, noted the guests were asleep, and legally promoted "
    "myself to guest of honor."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    if not line.strip():
        raise ValueError("entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be exactly one finished sentence")
    for detail in ("fridge", "midnight", "cake", "guests", "guest of honor"):
        if detail not in line:
            raise ValueError("entry lost required detail: %s" % detail)
    return line


def main():
    line = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
