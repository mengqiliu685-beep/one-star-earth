#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict entry.

Writes a two-sentence one-star review of Earth from a
disappointed alien tourist to /output/entry.txt.
No network, no secrets, no external files.
"""
import os
import sys
from pathlib import Path

REVIEW = (
    "The hotel advertised a sunrise view, but the sun rose at 5 a.m. "
    "and the complimentary breakfast was cold beans eaten standing up "
    "by people in pyjamas. "
    "One star: I travelled four hundred light-years for this, "
    "and the best amenity was the exit."
)

def main() -> int:
    text = REVIEW.strip()
    if not (1 <= len(text) <= 250):
        print(f"error: entry is {len(text)} chars, gate is 1-250", file=sys.stderr)
        return 1
    # Sentence boundaries are ". " before a capital, plus the final full stop.
    # "5 a.m." must not count as sentence ends.
    import re
    sentences = len(re.findall(r"\.\s+[A-Z]", text)) + 1
    if sentences > 2:
        print(f"error: entry has {sentences} sentences, at most two", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
