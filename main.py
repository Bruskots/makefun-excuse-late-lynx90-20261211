#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes a single line (at most 200 characters) to /output/entry.txt.
The line is the entry: a short, unexpected excuse built around a GPS
that reroutes the narrator through the past, so the delay is the
timeline's fault, not theirs.
"""

import os

EXCUSE = (
    "Sorry I'm late, my GPS sent me via 2019 and I had "
    "to wait for the timeline to catch up."
)


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
