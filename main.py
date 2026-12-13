#!/usr/bin/env python3
"""Write a one-line Yelp review from a game character rating the player."""

import os
from pathlib import Path

ENTRY = "★★★★☆ Player revived me 12 times and still apologized to every barrel he broke; loyal, chaotic, would get ambushed with again."


def validate(entry: str) -> str:
    """Return the trimmed entry after checking the competition constraints."""
    entry = entry.strip()
    if not 1 <= len(entry) <= 199:
        raise ValueError("Entry must contain between 1 and 199 characters.")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be exactly one line.")
    if "★" not in entry:
        raise ValueError("Entry must include a star rating.")
    return entry


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validate(ENTRY) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
