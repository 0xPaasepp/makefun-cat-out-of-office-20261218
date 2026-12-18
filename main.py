#!/usr/bin/env python3
"""Cat's Out-of-Office: write the cat's one-line auto-reply."""

import os

LINE = (
    "My staff is on vacation, so I'm covering his inbox from the warm "
    "part of his laptop. Your emergency will be reviewed after my nap, "
    "which began last Tuesday."
)


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
