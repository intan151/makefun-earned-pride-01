#!/usr/bin/env python3
"""One Line of Earned Pride — make.fun entry.

Writes a single line to /output/entry.txt: a quiet, earned moment of
pride for a small person doing something hard — a boy who has carried
water up three flights every morning for his grandmother, finally
hearing her say to a neighbour that he never once complained.
Deterministic: same output on every run.
"""

import os

ENTRY = (
    "The boy who carried water up three flights every morning for his "
    "grandmother finally heard her tell the neighbour, 'He never once "
    "complained,' and climbed the last flight with the bucket suddenly "
    "lighter in his hand."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Self-check gate: the written entry must be exactly the entry text.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "entry.txt does not match ENTRY"
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
