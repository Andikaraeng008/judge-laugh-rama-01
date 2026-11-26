#!/usr/bin/env python3
"""Make the AI Judge Laugh (u-rama-melon edition).

Writes one office-life joke, one line, to /output/entry.txt.
"""

import os

LINE = "My boss calls us a family, so I asked if I could be the cousin nobody invites to meetings."
# Candidate Rama 1 (boss calls us a family, 90 characters) — chosen by Ahmad.
# 90 characters: inside the 1-200 gate. Deterministic: same line every run.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
