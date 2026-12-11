#!/usr/bin/env python3
"""A dog's one-line Yelp review of living with his human.

Entry for make.fun's "Your Dog's One-Line Yelp Review of Living
With You". Writes a single line (at most 199 characters) to
/output/entry.txt. Pure Python 3.13 standard library, no network,
and every run writes byte-identical output.
"""

import os

# Four stars, not five: the complaints are real (rent paid in
# slippers, late dinner, thunder barking dismissed as drama), but
# the warm half of the bed settles it. Specific, dry, and the
# verdict lands last like a real review. Revised after the first
# local run: "one slipper a month" beats a vaguer rent joke, and
# keeping the stars up front makes it read as a review at a glance.
REVIEW = (
    "\u2605\u2605\u2605\u2605\u2606 Rent is one slipper a month, "
    "dinner's late, and my thunder barking gets called 'dramatic' "
    "\u2014 but he always gives me the warm half of the bed. "
    "Would live here again."
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Refuse to write anything the bounty gate would reject."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d characters" % MAX_CHARS)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main():
    line = check_gate(REVIEW)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
