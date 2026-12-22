#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line.

Writes one funny line, spoken by the mosquito, to /output/entry.txt.
The line names all three: the time (3:07 a.m.), the place in the room
(circling the nightstand), and the bite spot (the back of the knee).
"""

import os

ENTRY = (
    "3:07 a.m., circling your nightstand, I bit the back of your knee "
    "\u2014 you slapped yourself. Worth it."
)

# The gate allows 1-100 characters; keep the entry inside it by
# construction rather than trusting the literal alone.
MAX_CHARS = 100


def write_entry(path: str) -> None:
    """Write the one-line entry, refusing anything outside the gate."""
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate allows 1-100")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


def main() -> None:
    write_entry("/output/entry.txt")


if __name__ == "__main__":
    main()
