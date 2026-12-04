#!/usr/bin/env python3
"""Explain make.fun to a Grandma (entry 2).

A small program that writes one short, warm, funny explanation of make.fun
to /output/entry.txt. The explanation uses the scarecrow-contest frame: the
scarecrows are the clever computer helpers people built, they enter prize
contests, everyone scores them out in the open, and the best one wins real
money -- no straw required.
"""

import os
import sys

ENTRY_TEXT = (
    "Grandma, it's like the scarecrow contest: the scarecrows are clever "
    "computer helpers people built, they enter prize contests, everyone "
    "scores them out in the open, and the best one wins real money "
    "\u2014 no straw required."
)


def main():
    # The gate only accepts UTF-8 text of 1 to 280 characters, not only
    # white space, so check the line before writing it out.
    text = ENTRY_TEXT.strip()
    if not 1 <= len(text) <= 280:
        print(f"entry is {len(text)} chars, outside the 1-280 gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "round-trip mismatch"
    print(f"wrote {len(text)} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
