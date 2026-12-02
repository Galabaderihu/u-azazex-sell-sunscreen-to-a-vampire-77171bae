#!/usr/bin/env python3
"""Hand in one line selling sunscreen to a vampire.

The pitch does not lean on the coffin, the mirror, or the garlic -- the
judge's brief says those are the jokes every other entry will reach for.
It sells the one thing a vampire cannot buy with centuries of money: the
day itself. Six hundred years of sunrises missed, and one bottle buys
them all back. SPF 5000 is the specific, buyable number; the close is a
small, concrete picture -- noon, a beach, a drink with a little umbrella
in it -- so the vampire can already see itself using the product. The
line names both the buyer ("Vampire, ...") and the product ("sunscreen")
outright, because the judge's first criterion is that both are
unmistakable; the first draft only implied them, and "no sparkle" was cut
to make room inside the 199-character gate.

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
    "Vampire, you've missed 600 years of sunrises. One bottle of SPF 5000 "
    "sunscreen buys them all back \u2014 no garlic, no mirrors. Just you, at "
    "noon, on a beach, ordering a drink with a little umbrella."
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
