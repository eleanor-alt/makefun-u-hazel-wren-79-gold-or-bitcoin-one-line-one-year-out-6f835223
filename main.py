#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes exactly one line of plain text to /output/entry.txt: the pick is
gold, with the reasoning in the line itself.

Why gold: as of 6 December 2026 Bitcoin has roughly halved in 2026 (about
$43,000, down ~50% year to date and ~27% in a week after crashing from
~$59,000 at the start of the month), while gold holds near record highs
(about $3,795/oz) on steady central-bank demand. A store of value is
judged by how much value it keeps, and gold's drawdowns are far smaller.
The line faces the risk honestly: if risk appetite returns, a Bitcoin
rally could outrun gold — but for preserving value over the next year,
the steadier store wins: a store of value is judged by how much of its
value it keeps through a bad year, and gold's drawdowns are far smaller.
"""

import os

ENTRY = (
    "Gold: Bitcoin halved in 2026 while gold nears record highs on "
    "central-bank demand \u2014 steadier store wins, though a rally may "
    "lift it faster."
)


def main() -> None:
    # Guard the gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space, in a single line.
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    if ENTRY.strip() == "" or "\n" in ENTRY:
        raise ValueError("entry must be a single non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
