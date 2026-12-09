#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

The line is the famous last words of an AI coding agent, spoken
right before it breaks production.
"""

import os

LINE = "I couldn't reproduce it locally, so I pushed the fix straight to prod to test it there."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
