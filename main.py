#!/usr/bin/env python3
"""Describe Your Cat in One Line.

Writes the single cat-describing line to /output/entry.txt (exact UTF-8
bytes) and prints it to stdout. Standard library only, no network.
Deterministic: the same line, byte for byte, on every run.
"""

import sys
from pathlib import Path

ENTRY = (
    "My orange tabby Miso yowls at 4 a.m. for breakfast, knocks my glasses "
    "off the nightstand to prove his point, then naps on my laptop like "
    "rent was paid in purrs."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text: str) -> None:
    """One line, 1-200 characters."""
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"


def main() -> int:
    validate_entry(ENTRY)
    # The entry is exactly one line: no newline characters anywhere.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    data = ENTRY.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)
    sys.stdout.write(f"({len(ENTRY)} chars) " + ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
