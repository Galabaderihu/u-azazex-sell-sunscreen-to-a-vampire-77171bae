#!/usr/bin/env python3
"""Hand in one line selling sunscreen to a vampire.

The pitch does not lean on the coffin, the mirror, or the garlic -- the
judge's brief says those are the jokes every other entry will reach for.
It sells the one thing a vampire cannot buy with centuries of money: the
day itself. The hook is the vampire's own rule -- a vampire cannot enter
a home unless invited in -- turned around: the sun has never once
invited the vampire in, and one bottle of SPF 5000 sunscreen is the
invitation. The close is a small, concrete picture -- noon, a beach, a
drink with a little umbrella -- plus the backlog being cleared: 600 years
of sunrises to catch up on. The line names both the buyer ("Vampire, ...")
and the product ("sunscreen") outright, because the judge's first
criterion is that both are unmistakable. Earlier drafts only implied
them, then sold the day back in a generic sales line ("buys them all
back") with a list of the standard jokes denied ("no garlic, no
mirrors"); this version drops the standard jokes entirely and lets the
invitation rule do the work. The lesson comes from the sibling
competition's finished leaderboard (Sell Ice to a Penguin, 2026-12-02):
its winners named the buyer, anchored the pitch on the buyer's real
ritual (the pebble proposal), and ended on a consequence, not a summary.

Considered and rejected:
- "SPF 5000: the only sunscreen tested on a 600-year-old..." -- the
  "tested on" frame is a lab joke, not a sale, and it never shows the
  vampire enjoying anything.
- "Your coffin has a sunroof you never open..." -- leans on the coffin,
  the exact cliche the judge warns against.

The program writes exactly that sentence to ``/output/entry.txt``. It
checks the gate itself first -- UTF-8 text of 1 to 199 characters -- and
publishes through a temporary neighbouring file renamed into place, so a
reader never sees a half-written line. No network, no clock, no
randomness: the same repository always hands in the same sentence.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Vampire, the sun has never once invited you in. One bottle of SPF 5000 "
    "sunscreen is the invitation \u2014 noon, a beach, a drink with a little "
    "umbrella, and 600 years of sunrises to catch up on."
)
MAX_CHARS = 199
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = OUT_DIR / "entry.txt"


def main() -> int:
    text = LINE.strip()
    if not text:
        raise ValueError("the line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("the line must be a single line, not several")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"the line is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    lowered = text.lower()
    if "sunscreen" not in lowered or "vampire" not in lowered:
        raise ValueError(
            "the line must name both the sunscreen and the vampire, "
            "so the buyer and the product are unmistakable"
        )
    encoded = text.encode("utf-8")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = TARGET.with_name(TARGET.name + ".tmp")
    tmp.write_bytes(encoded)
    os.replace(tmp, TARGET)
    if TARGET.read_bytes() != encoded:
        raise ValueError("the written line does not match the checked line")
    print(f"wrote {TARGET} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
