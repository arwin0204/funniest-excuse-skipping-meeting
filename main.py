#!/usr/bin/env python3
"""Write the funniest one-line excuse for skipping a meeting.

Deterministic, no network, no randomness: the program writes a single
line (under the 140-character gate) to /output/entry.txt, honouring the
OUTPUT_DIR environment variable when set (the harness runs with
OUTPUT_DIR=/output).
"""

import os

EXCUSE = (
    "Sorry, I can't make it \u2014 my Wi-Fi died and my laptop "
    "is holding a funeral for it."
)


def main() -> None:
    # Gate: the sealed scorer requires 1-140 characters, not only
    # whitespace, on a single line.
    assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} chars"
    assert "\n" not in EXCUSE
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
