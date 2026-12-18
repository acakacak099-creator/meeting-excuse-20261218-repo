#!/usr/bin/env python3
"""Writes the entry line for The Funniest Excuse for Missing a Meeting."""

import os
import stat

ENTRY = (
    "Sorry, I was in a meeting about meetings, and it ran "
    "so long it swallowed the meeting it was about."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
