#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late to Work (make.fun).

Writes the entered excuse, exactly as submitted, to /output/entry.txt.
The joke turns the classic traffic excuse inward: the jam is real,
it is just made of thoughts, and not one of them can navigate.
"""

import os

ENTRY = (
    "I got stuck in a traffic jam of my own thoughts and none of "
    "them knew the way to the office."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def verify(entry: str) -> None:
    """Gate-check the contest format before anything is written.

    One line of UTF-8 text, 1 to 140 characters, not only white
    space, no surrounding quotes or title smuggled into the entry.
    """
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit {MAX_CHARS}")
    if entry != entry.strip() or not entry.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    # Voice checks: first person, the traffic-jam image, and the
    # office destination must all survive any future edit intact.
    for anchor in ("I got stuck", "traffic jam of my own thoughts",
                   "way to the office"):
        if anchor not in entry:
            raise ValueError(f"entry lost its anchor: {anchor!r}")


def main() -> None:
    verify(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    headroom = MAX_CHARS - len(ENTRY)
    print(f"wrote {OUTPUT_PATH}: {len(ENTRY)}/{MAX_CHARS} chars "
          f"({headroom} to spare)")





if __name__ == "__main__":
    main()
