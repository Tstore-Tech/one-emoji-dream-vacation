#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

Writes exactly one emoji to /output/entry.txt: a sailboat.

The sailboat is the dream vacation in a single glyph: an open-sea sailing
holiday, a postcard at a glance, one particular dream instead of any
holiday, and a fresher pick than the beach or the plane.

Candidates weighed against the judge's criteria (most important first):
  🏝️ desert island — strongest postcard, but the most obvious pick and the
     likeliest of the three fixed anchor texts (a byte-identical entry
     shares an anchor's rate and never enters the playoff).
  🏖️ beach with umbrella — same problem: the cliché every entrant reaches for.
  ✈️ plane — plainly travel, but generic: any trip, not one dream.
  🏄 surfer — specific and vivid, but reads as an activity, not the place.
  🗻 Mount Fuji — one iconic place, but a destination, not a vacation.
  ⛵️ sailboat — plainly a dream vacation (a sailing holiday), vivid at a
     glance, specific to one dream, a fresh pick, and readable at any size.
"""

import os

ENTRY = "\u26f5\ufe0f"  # ⛵ SAILBOAT + VARIATION SELECTOR-16 (emoji presentation)

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 8
# characters, not only white space. Check before writing so a bad entry
# fails loudly here instead of at the gate.
assert 1 <= len(ENTRY) <= 8, "entry must be 1 to 8 characters"
assert ENTRY.strip(), "entry must not be only white space"


def main():
    os.makedirs("/output", exist_ok=True)
    # Atomic write: a half-written file must never be what the gate reads.
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp, "/output/entry.txt")
    # Read back and confirm the file holds exactly the entry, nothing else.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
