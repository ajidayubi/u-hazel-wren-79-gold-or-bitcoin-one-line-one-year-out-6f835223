#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

A zero-dependency Python 3 program. It holds one fixed line -- the pick
between gold and Bitcoin as the better store of value a year from today,
with the reason -- checks it against the bounty gate (1 to 140
characters, exactly one line, not only whitespace), and writes it, with
no trailing newline, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). No time, no randomness, no network, no input.
"""

import os
import sys

LINE = (
    "Gold: record central-bank buying plus soft real yields make the metal "
    "with no counterparty the safer store, even if a rally leaves it flat."
)

MIN_CHARS = 1
MAX_CHARS = 140


def _validate(line):
    """Mirror the bounty gate: 1-140 chars, one line, not only whitespace."""
    if not isinstance(line, str):
        raise ValueError("line must be text")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError("line must be %d-%d characters, got %d" % (MIN_CHARS, MAX_CHARS, len(line)))
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    line.encode("utf-8")


def main():
    _validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        raw = f.read()
    if raw != data:
        raise RuntimeError("entry.txt did not round-trip byte for byte")
    if raw.endswith(b"\n") or raw.endswith(b"\r"):
        raise RuntimeError("entry.txt must not end with a newline")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
