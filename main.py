#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins (make.fun bounty).

Writes exactly one line — a phone battery down to its last 3%, deadpan
witness to its owner's choices — to /output/entry.txt. Stdlib only,
deterministic.
"""

import os

LINE = (
    "I watched you doomscroll past midnight for three nights, skip "
    "every charger, then act shocked when I died at 3% before your alarm."
)


def main() -> None:
    # Gate: one line, 1-200 characters, at most 25 words, single sentence.
    assert LINE.endswith("."), "line must end with a full stop"
    assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE, "line must not contain a newline"
    assert len(LINE.split()) <= 25, f"word count {len(LINE.split())} over 25"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
