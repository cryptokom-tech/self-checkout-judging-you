#!/usr/bin/env python3
"""Entry for make.fun bounty: The Self-Checkout Is Judging You.

Writes one funny line in the voice of a smug, judgmental self-checkout
machine to /output/entry.txt. The sealed gate requires UTF-8 text of
1 to 200 characters, not only whitespace.
"""

import os
import sys

LINE = "Raw chicken and a birthday cake in the same bag? Bold. Reckless, but bold."


def validate_line(line: str) -> bool:
    """Return True when *line* satisfies the sealed 1-200 char gate."""
    if not line.strip():
        return False
    if len(line) > 200:
        return False
    if "\n" in line or "\r" in line:
        return False
    return True


def write_entry(line: str) -> None:
    """Write *line* plus a trailing newline to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


def main() -> int:
    if not validate_line(LINE):
        print("invalid entry line", file=sys.stderr)
        return 1
    try:
        write_entry(LINE)
    except OSError as exc:
        print(f"failed to write entry: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
