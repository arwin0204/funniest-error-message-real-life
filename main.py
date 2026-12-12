#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes a single-sentence error message about an everyday human problem
(running out of money before payday) to /output/entry.txt.

Deterministic: no randomness, no time, no network, no input files.
The entry is a fixed string literal.
"""

import os

ENTRY = "Error 418: Your wallet declined to open until payday, which is still three sleeps away."

OUTPUT_PATH = "/output/entry.txt"
MAX_ENTRY_CHARS = 199


def main() -> None:
    """Write the fixed error message, checking the one-line gate first."""
    assert 1 <= len(ENTRY) <= MAX_ENTRY_CHARS, f"entry length {len(ENTRY)} out of gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as out_file:
        out_file.write(ENTRY)


if __name__ == "__main__":
    main()
