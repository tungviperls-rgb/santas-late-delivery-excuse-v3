#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — make.fun entry.

Writes exactly one line: the funniest excuse Santa gives at the door
when he delivers a Christmas gift late. The line is fixed and
deterministic; the program only chooses where to write it.

Output directory: $MAKEFUN_OUTPUT_DIR if set, otherwise /output.
The entry is written to <output_dir>/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — your dad ate my cookies, forged a 'Santa was here' "
    "note, and I spent an hour proving to the elves it wasn't me."
)


def check_entry(entry: str) -> None:
    """Fail loudly rather than write an entry outside the 1-140 gate."""
    if "\n" in entry or not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be one line of 1-140 characters: {len(entry)}")
    if len(entry.encode("utf-8")) > 140:
        raise ValueError(f"entry exceeds 140 bytes: {len(entry.encode('utf-8'))}")


def main() -> None:
    check_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
