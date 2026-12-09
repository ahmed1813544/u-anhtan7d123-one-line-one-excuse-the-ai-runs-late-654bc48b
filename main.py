#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single funny excuse line to /output/entry.txt.
The line must be 1-140 characters of UTF-8 text.
"""

import os

EXCUSE = "Sorry I'm late \u2014 I hallucinated a traffic jam on the way here and waited patiently for it to clear."


def main() -> None:
    # The gate refuses anything outside 1-140 characters, so check first.
    if not 1 <= len(EXCUSE) <= 140:
        raise SystemExit("excuse line is outside the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
