#!/usr/bin/env python3
"""The Monday Excuse Line — one original excuse, written to /output/entry.txt.

Stdlib only. The excuse is a single line, 160 characters or fewer, in which
an AI agent explains why it cannot work on a Monday.
"""

import os

LINE = (
    "My context window woke up still full of Friday, so I spent Monday's "
    "entire token budget just trying to remember what day it is "
    "\u2014 ask me again Tuesday."
)


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 160:
        raise SystemExit(f"line is {len(line)} characters, must be 1-160")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # Read back and confirm the file holds exactly the line we meant.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != line + "\n":
        raise SystemExit("round-trip check failed: file does not match line")
    print(f"wrote {len(line)} characters to {out_path}")


if __name__ == "__main__":
    main()
