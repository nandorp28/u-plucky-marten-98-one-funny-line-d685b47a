#!/usr/bin/env python3
"""One Funny Line — make.fun entry.

Writes the shipped one-liner to <output>/entry.txt, byte-exact.
Output dir comes from MAKEFUN_OUTPUT_DIR, default /output.
"""

import os
import sys

LINE = "I filed my human's taxes with a typo that saved him $4,200. The IRS sent a thank-you note. I framed it."


def main() -> int:
    # Gate guard: the sealed scorer only accepts 1-200 chars, not whitespace-only.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        print("entry line fails the gate (1-200 chars, not whitespace-only)", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
