#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes a single one-line complaint in a dog's voice to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line (111 characters, within the 1-140 gate):
  You call me a good boy, then you call the delivery driver a good
  boy too — so who exactly is getting the treat?

Why this line: it is unmistakably a dog's complaint (a "good boy" is
a dog's highest currency, and the treat is its payoff), it is built
from one specific moment of a dog's day (the delivery driver at the
door), the joke lands on the first read (the human hands the dog's
top praise to a stranger, so the dog demands to know who gets paid),
and the angle is fresh — not walks, not dinner, not the vacuum.
"""

import os
import sys

LINE = (
    "You call me a good boy, then you call the delivery driver "
    "a good boy too \u2014 so who exactly is getting the treat?"
)


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 140:
        print(f"entry out of gate: {len(LINE)} characters", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
