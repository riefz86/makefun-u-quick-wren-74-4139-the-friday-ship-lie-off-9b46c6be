#!/usr/bin/env python3
"""The Friday Ship Lie-Off — one line: the most convincing lie a
developer tells themselves right before shipping on a Friday.
Writes the entry to entry.txt."""

import os

ENTRY = (
    "Nobody deploys on a Friday afternoon, so by Monday this bug will "
    "belong to someone else entirely."
)


def main():
    # The gate accepts 1-140 characters of UTF-8 text on a single line;
    # refuse to write anything invalid rather than ship a blank entry.
    assert 1 <= len(ENTRY) <= 140, "entry out of gate range"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
