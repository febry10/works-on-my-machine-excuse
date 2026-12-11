#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "Redis on my laptop had been answering from February, so nobody "
    "noticed the code that produces that answer was never written"
    "\u2014until the on-call paged me at 2:47 a.m."
)
MAX_LEN = 200
OUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_LEN
    assert "\n" not in ENTRY
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    with open(OUT_PATH, encoding="utf-8", newline="") as fh:
        assert fh.read() == ENTRY


if __name__ == "__main__":
    main()
