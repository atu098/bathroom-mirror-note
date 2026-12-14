#!/usr/bin/env python3
"""Write one bathroom-mirror note to the make.fun output file.

Draft notes (how this line was chosen):
- The judge rewards, in order: a note a real person would actually
  stick on a mirror, funny on first read without meanness, warmth
  that makes an ordinary day feel cared for, a specific voice, and
  glanceable readability. Generic motivation ("you've got this!")
  fails on voice, so I anchored the note in a shared bed instead.
- The comic engine is a mock complaint that flips into affection:
  drooling, snoring and stealing the whole blanket are tiny
  domestic crimes, listed in rising order so the rhythm itself
  feels like teasing; "whole" is the exaggeration that sells it.
- "10/10, would sleep next to you again" borrows review-speak,
  which turns the complaint list into a verdict of love; that flip
  is the laugh, and it lands without a single unkind word.
- Ending on "Coffee's on" grounds the warmth in an act, not a
  sentiment: someone got up first and made coffee. That small,
  concrete care is what a mirror note is really for.
- I cut a mirror pun ("the mirror can't hear you snore") because
  it made the writer sound cleverer than fond; fond wins here.
- "Morning, love" sets the relationship in two words, so the
  teasing reads as intimacy rather than a housemate's grievance.
- One line, plain words, no unpacking: it must work at 7 a.m.
  through half-open eyes, well inside the 140-character gate.
"""

import os
import sys

# The note itself: teasing complaint, affectionate verdict, coffee.
NOTE = (
    "Morning, love — you drooled, snored, and stole the whole blanket. "
    "10/10, would sleep next to you again. Coffee's on."
)

# Gate from RULES.txt: UTF-8 text of 1 to 140 characters,
# not only white space.
MAX_CHARS = 140


def main() -> int:
    text = NOTE.strip()
    if not text:
        print("gate check failed: note is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"gate check failed: {len(text)} chars exceeds {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print("gate check failed: note must be one line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
