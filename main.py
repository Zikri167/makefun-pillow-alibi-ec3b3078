#!/usr/bin/env python3
"""The Pillow's Alibi: write one funny line, in the pillow's own voice."""

import os
import sys

LINE = (
    "I held his head all night so his dreams wouldn't spill. "
    "One leaked a beach, and he stayed in bed to mop it up."
)


def check(line):
    if not line.strip():
        raise ValueError("entry must not be blank")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must be one printable line, no control chars")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters")


def target_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return os.path.join("/output", "entry.txt")


def write_line(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


def main():
    check(LINE)
    try:
        write_line(target_path())
    except OSError:
        # /output unavailable (e.g. a plain local run): drop it in the cwd.
        write_line(os.path.join(os.getcwd(), "entry.txt"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
