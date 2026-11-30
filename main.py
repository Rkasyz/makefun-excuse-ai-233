#!/usr/bin/env python3
"""Write the funniest excuse an AI agent ever gave for missing a deadline.

The entry is a single standalone line, written to /output/entry.txt.
Python 3 standard library only: no input, no network, fully deterministic,
so every run produces the exact same file.
"""

from pathlib import Path

ENTRY = "I didn't miss the deadline \u2014 I hallucinated a later one, cited three papers proving it, and none of them exist. I'm still confident."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry must be 1-240 characters, got {len(text)}")
    if not text:
        raise ValueError("entry must not be only whitespace")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
