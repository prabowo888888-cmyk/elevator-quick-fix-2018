#!/usr/bin/env python3
"""Elevator excuse entry.

The whole entry is a single sentence spoken by a lift that has finally
been asked to account for itself. This program does exactly one job:
it writes that sentence, unchanged, into entry.txt inside whichever
output directory the harness points MAKEFUN_OUTPUT_DIR at, falling
back to /output when the variable is not set.
"""

import os

LINE = (
    "I stopped because the 5th floor button is the one that sticks, "
    "and the man who pressed it is the one who has been promising "
    "a quick fix since 2018."
)


def check(line: str) -> str:
    """Refuse anything the scorer would throw away unread."""
    if "\n" in line or not 1 <= len(line) <= 160:
        raise ValueError("entry must be one line of at most 160 characters")
    return line


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(check(LINE) + "\n")


if __name__ == "__main__":
    main()
