"""Entry for make.fun's "One Line: The Worst Advice You Ever Actually Followed" bounty.

Writes one funny one-line confession: the worst advice the writer ever
actually followed, and what it cost them. Then prints the same line to stdout.
"""

import os

ENTRY = (
    "My boss said 'fake it till you make it,' so I faked knowing Excel \u2014 "
    "and spent six months hiding from a pivot table that knew I was lying."
)


def validate(entry):
    """Gate check: 1-140 chars, not all whitespace, exactly one line."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(entry)}")
    if "\n" in entry.strip():
        raise ValueError("entry must be exactly one line")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with whitespace")
    return entry


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
