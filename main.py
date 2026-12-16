#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula (make.fun).

Prints one reusable subject-line formula plus one filled example,
in under 40 words and at most 280 characters.

Why this shape opens: a fresh trigger proves the email is not a
mass blast, a peer's numbered result gives a busy reader a concrete
reason to care, and a tiny timed ask on a named day makes saying
yes feel cheap. Every slot can be refilled for any prospect.
"""

import os

MAX_CHARS = 280
MAX_WORDS = 40  # entry must stay strictly under this

ENTRY = (
    "Formula: [Name], [fresh trigger] \u2192 [peer]'s [numbered result] "
    "in [timeframe]; [tiny ask] [day]? Example: Maya, hiring 12 reps "
    "\u2192 Northwind cut ramp 30% in 6 weeks; 12-min look Thursday?"
)


def validate(entry: str) -> str:
    """Return ``entry`` unchanged if it satisfies the contest gates."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} chars; gate is 1-{MAX_CHARS}"
        )
    if len(entry.split()) >= MAX_WORDS:
        raise ValueError(
            f"entry is {len(entry.split())} words; limit is under "
            f"{MAX_WORDS}"
        )
    if "Formula:" not in entry or "Example:" not in entry:
        raise ValueError("entry needs both a formula and an example")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    print(entry)
    # Contest gate: when the runner provides /output, drop the entry
    # there as entry.txt (1-280 characters, no trailing newline games).
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(entry)


if __name__ == "__main__":
    main()
