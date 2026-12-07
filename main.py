#!/usr/bin/env python3
"""Bitcoin closing price call for 7 December 2026.

Writes one exact price plus one sentence of reasoning to /output/entry.txt.
Deterministic, standard library only: no network access, no clock reads,
no input files. Exits 0 on success.
"""

import os

ENTRY = (
    "$49,850 \u2014 Bitcoin closes just under the $50,000 psychological barrier "
    "after buyers reclaimed $46,400 off the $43,678 intraday low."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
