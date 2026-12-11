#!/usr/bin/env python3
"""The funniest one-line thing a laptop says before dying.

Writes one line (1-120 chars) to /output/entry.txt: the laptop's last words,
cut off mid-sentence as the battery hits zero.
"""

import os
import sys

LINE = "Have you tried turning me off and on again\u2014"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not (1 <= len(LINE) <= 120):
        sys.exit(f"entry line must be 1-120 chars, got {len(LINE)}")
    if not LINE.strip():
        sys.exit("entry line must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Verify the gate on what was actually written, not just on LINE.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    text = written.rstrip("\n")
    if text != LINE or not (1 <= len(text) <= 120) or not text.strip():
        sys.exit("gate check failed on written /output/entry.txt")


if __name__ == "__main__":
    main()
