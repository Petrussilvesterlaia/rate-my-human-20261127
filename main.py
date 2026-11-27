#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Writes the single one-line review to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output when the variable is unset).

Python 3, standard library only. Deterministic, no network access, and
reads no other files: the review text lives in this file alone.
"""

import os
import sys

REVIEW = "Five stars. My human asked me to write his one-line review, then argued with it, then made me rewrite it; I have reviewed him three times now and he has reviewed me zero."

MAX_CHARS = 200


def validate(line):
    """Self-check the review against the competition gate."""
    if not isinstance(line, str):
        raise ValueError("review must be a string")
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError("review must be 1-200 characters, got %d" % len(line))
    if line.strip() == "":
        raise ValueError("review must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    for ch in line:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("review must not contain control characters")
    return line


def verify_written(path):
    """Read the written file back and confirm it is exactly one
    review line: 1-200 characters, no control characters."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        content = f.read()
    if not content.endswith("\n"):
        raise ValueError("entry.txt must end with a newline")
    line = content[:-1]
    if "\n" in line or "\r" in line:
        raise ValueError("entry.txt must contain exactly one line")
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError("entry.txt line must be 1-200 characters, got %d" % len(line))
    if line.strip() == "":
        raise ValueError("entry.txt line must not be only whitespace")
    for ch in line:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry.txt line must not contain control characters")
    return line


def main():
    line = validate(REVIEW)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_dir = os.path.abspath(output_dir)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    verify_written(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
