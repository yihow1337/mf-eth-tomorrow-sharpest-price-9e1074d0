#!/usr/bin/env python3
"""Copy this entry's ETH forecast into the output directory.

entry.txt beside this script is the single source of truth, so there is no
embedded duplicate to drift out of sync, and every run writes identical bytes.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> int:
    with open(SOURCE, encoding="utf-8") as fh:
        entry = fh.read()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry)

    print("wrote %s (%d chars)" % (path, len(entry)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
