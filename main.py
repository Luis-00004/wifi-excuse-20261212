#!/usr/bin/env python3
"""Write Luis's one-line Wi-Fi excuse entry to the harness output path."""

import os
import sys

LINE = (
    "I didn't drop you; I recused myself after witnessing your 3 a.m. "
    "search history, and my blinking lights have since developed amnesia."
)


def validate(line):
    """Ensure the entry is exactly one valid, non-empty line."""
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if not line.strip():
        raise ValueError("entry must not be whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line without newline characters")
    if line != LINE:
        raise ValueError("entry does not match the locked line")


def main(argv):
    validate(LINE)
    output_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    expected = LINE.encode("utf-8")
    with open(output_path, "wb") as handle:
        handle.write(expected)
    with open(output_path, "rb") as handle:
        actual = handle.read()
    if actual != expected:
        print("error: written entry failed byte-identical read-back check", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
