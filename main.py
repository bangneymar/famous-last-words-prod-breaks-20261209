#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes the one line an AI coding agent says in the instant right
before it breaks production, to /output/entry.txt.
Deterministic: no randomness, no network, no input.
"""

import os

ENTRY = "Found it: the users are still in the database."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
