#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun bounty entry.

Writes one short, funny Yelp review written by a dog about an everyday
subject (a squirrel on the fence), with the star rating as part of the joke.

Why this line: pure dog logic (a squirrel doing nothing is the rudest thing
imaginable), the verdict is driven by the chase, and the tail — "1 star,
would chase again" — re-reads the whole complaint as a dog who loved every
second of it. The star count contradicts the recommendation on purpose:
that contradiction IS the punchline.
"""

import os

REVIEW = (
    "The squirrel sat on the fence ALL AFTERNOON doing absolutely nothing, "
    "which is the rudest thing anyone has ever done to me \u2014 "
    "1 star, would chase again."
)


def main() -> None:
    text = REVIEW.strip()
    lines = text.splitlines()
    assert len(lines) == 1, "entry must be exactly one line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Echo the entry plus its gate numbers so a run's stdout alone proves
    # the entry is one line of 1-200 non-blank characters.
    print(text)
    print(f"[gate] lines={len(lines)} chars={len(text)} valid=True")


if __name__ == "__main__":
    main()
