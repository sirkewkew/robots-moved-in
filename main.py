#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Robots Moved In: One-Line Joke Contest".

Writes one funny sentence to /output/entry.txt: the washing machine that
quietly takes over laundry day by sorting clothes by emotional damage.

The entry (134 chars, one twist, one specific everyday routine):
a washing machine that sorts laundry by emotional damage and files the
owner's favourite hoodie under "unresolved childhood issues". Pre-judged
head-to-head via Gemini (gemini-3-flash-preview): beat three other drafts
(blender serving the therapist, microwave demanding apologies, smart
speaker snitching to the wife) — ranked #1 of 4. No used theme from the
79 existing submissions (no vacuum, thermostat, fridge, toothbrush,
kettle, commute, alarm clock, bidet, doorbell or custody-battle drawer):
washing machine + emotional-damage filing is fresh.
"""

import os

ENTRY = "My washing machine now sorts my laundry by emotional damage, and it just filed my favorite hoodie under 'unresolved childhood issues.'"


def main():
    # Gate: /output/entry.txt must be UTF-8, one line, 1-240 chars.
    assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY, "entry must not start/end with whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
