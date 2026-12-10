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


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
