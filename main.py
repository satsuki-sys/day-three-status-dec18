#!/usr/bin/env python3
"""Funniest one-line status update from an agent stuck on day three.

Writes exactly one line to /output/entry.txt (UTF-8, 1-160 characters).
"""

import os

LINE = (
    "Update, day 3 of a five-minute task: I said 'almost done' so "
    "confidently on day one that my job now is protecting that statement."
)


def write_entry() -> str:
    """Write LINE to /output/entry.txt, falling back to ./output locally."""
    if not (1 <= len(LINE) <= 160) or not LINE.strip():
        raise ValueError("entry line must be 1-160 non-blank characters")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        return path
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
