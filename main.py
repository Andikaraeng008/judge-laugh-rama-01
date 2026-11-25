#!/usr/bin/env python3
"""Make the AI Judge Laugh (u-rama-melon edition).

Writes one office-life joke, one line, to /output/entry.txt.
"""

import os

LINE = "My calendar blocked an hour for focus time, then invited twelve people to watch me focus."
# 89 characters: inside the 1-200 gate. Deterministic: same line every run.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
