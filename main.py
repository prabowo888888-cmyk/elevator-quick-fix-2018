#!/usr/bin/env python3
"""Write the elevator one-liner entry to entry.txt in MAKEFUN_OUTPUT_DIR.

The program uses only the Python standard library, performs no network
access, and writes only inside the directory named by MAKEFUN_OUTPUT_DIR
(default: /output). The output file contains exactly the one-line entry:
no trailing newline and no extra decoration, so repeated runs produce
byte-identical files.
"""

import os
from pathlib import Path

ENTRY = (
    "I stopped because the 5th floor button is the one that sticks, "
    "and the man who pressed it is the one who has been promising "
    "a quick fix since 2018."
)

MAX_ENTRY_CHARS = 160


def main() -> None:
    if len(ENTRY) > MAX_ENTRY_CHARS or "\n" in ENTRY:
        raise ValueError("entry must be a single line of at most 160 characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write raw UTF-8 bytes so the result does not depend on the
    # platform's default newline translation or text encoding.
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
