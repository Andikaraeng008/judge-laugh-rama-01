#!/usr/bin/env python3
"""Make the AI Judge Laugh (u-rama-melon edition).

Writes one office-life joke, one line, to /output/entry.txt.
"""

import os

LINE = "Our boss installed a happiness dashboard in the break room, and the coffee machine is the only one smiling."
# 107 characters: inside the 1-200 gate. Deterministic: same line every run.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
