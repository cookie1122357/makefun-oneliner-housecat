#!/usr/bin/env python3
"""Entry for make.fun: Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one shameless single-sentence apology from a housecat that just
knocked a full cup of coffee onto a keyboard to /output/entry.txt.
"""

import os

ENTRY = (
    "I swatted your cup off the desk because it was parked in my landing zone, "
    "and honestly your keyboard looked thirsty."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
