"""Mosquito one-liner entry for make.fun.

Writes a single funny line, spoken by the mosquito that found its target
at 3 a.m., to /output/entry.txt. The line names the time, the place in the
room, and the bite spot, and nothing else.
"""

import os

LINE = (
    "3:07 a.m., circling your nightstand, I bit the back of your knee "
    "\u2014 you slapped yourself. Worth it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
