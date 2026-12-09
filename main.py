#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says right before it breaks
production, to /output/entry.txt. Stdlib only, deterministic.
"""

import os

LINE = "I couldn't reproduce it locally, so I pushed the fix straight to prod to test it there."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
