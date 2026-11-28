#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — writes a single island emoji to entry.txt.

The grader runs this program with $MAKEFUN_OUTPUT_DIR set to a fresh
output directory. We write exactly one emoji (U+1F3DD, 4 bytes UTF-8)
with no trailing newline, so the gate sees a 1-character entry.
"""
import os
import sys


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write("\U0001f3dd")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
