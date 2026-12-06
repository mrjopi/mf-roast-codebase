#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase - make.fun entry.

Writes a single-line roast of a messy codebase to /output/entry.txt.
"""

import os

ENTRY = "The file named refactor_later.py is 6,100 lines long, untouched since 2019, and yesterday someone renamed it refactor_later_final.py."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
