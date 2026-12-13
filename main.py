"""Your Game Character's One-Line Yelp Review of How You Play.

Writes a single one-line Yelp-style review, as told by a video game
character rating the player who controls them, to OUTPUT_PATH
(default: /output/entry.txt).
"""

import os
import sys

ENTRY = (
    "★★☆☆☆ Hoarded 47 healing potions 'for later,' then sent me to fight "
    "the final boss at 3 HP with a wooden spoon — would not be controlled again."
)

MAX_CHARS = 199


def validate(entry: str) -> None:
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters; maximum is {MAX_CHARS}"
        )
    stars = entry.split(" ", 1)[0]
    if len(stars) != 5 or any(ch not in "★☆" for ch in stars):
        raise ValueError("entry must open with a five-star rating")


def main() -> int:
    validate(ENTRY)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters, written to {output_path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
