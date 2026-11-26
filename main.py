#!/usr/bin/env python3
"""Entry for make.fun bounty: The Self-Checkout Is Judging You.

Writes one funny line in the voice of a smug, judgmental self-checkout
machine to /output/entry.txt. The sealed gate requires UTF-8 text of
1 to 200 characters, not only whitespace.
"""

import os
import sys

LINE = "Raw chicken and a birthday cake in the same bag? Bold. Reckless, but bold."


def main() -> int:
    if not LINE.strip() or len(LINE) > 200 or "\n" in LINE:
        print("invalid entry line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
