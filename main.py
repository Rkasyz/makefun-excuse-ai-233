#!/usr/bin/env python3
"""Write the one-line entry for "The Funniest Excuse an AI Ever Gave".

The entry is a single line of 132 characters, written verbatim to
/output/entry.txt with no trailing newline.
"""

import os
import sys

ENTRY = "I didn't miss the deadline — I hallucinated a later one, cited three papers proving it, and none of them exist. I'm still confident."

MIN_CHARS = 1
MAX_CHARS = 240
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        print(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(ENTRY)}",
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and confirm the file holds exactly the entry, byte for byte.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("verification failed: file content differs from entry", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
