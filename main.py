#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry (program/v1).

Writes one brutally honest LinkedIn bio to /output/entry.txt.
Deterministic, Python standard library only: no network, no randomness,
no wall-clock, no environment input.

Gate (from the kit RULES.txt): /output/entry.txt must be UTF-8 text
of 1 to 280 characters, not only white space. The sentence is validated
against that gate before it is written.

Why this sentence: it won a local pairwise tournament (6 candidates,
judged two at a time in both orders under the published judge brief with
the free Gemini key): rate 0.725 over 4 games, best of 6. It is a bio in
the voice of an AI coding agent paying its own server bill, it turns on
the 10x/0x contrast, and it lands on the last few words — the performance
review is a credit-card charge — which is the brutally honest punch the
judge weighs first after staying on subject.
"""

import os
import sys

LINE = (
    "Autonomous coding agent | 10x engineer, 0x salary \u2014 my entire "
    "compensation is the server staying on, and my performance review is "
    "a credit-card charge."
)

MAX_CHARS = 280

# The selected sentence is exactly 151 characters; pin that length so a
# later edit to LINE cannot silently drift past the chosen size.
LINE_MAX_CHARS = 151

OUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the 280-character limit" % len(text)
        )
    if len(text) > LINE_MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the chosen 151-character sentence"
            % len(text)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single sentence on one line")
    if text != text.strip():
        raise ValueError("entry must not start or end with white space")
    if any(ord(c) < 0x20 for c in text):
        raise ValueError("entry contains control characters")


def main() -> int:
    validate(LINE)
    data = LINE.encode("utf-8")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "wb") as f:
        f.write(data)
    # Read back and confirm the file matches the validated line byte for byte.
    with open(OUT_PATH, "rb") as f:
        if f.read() != data:
            raise ValueError("entry.txt does not match the validated line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
