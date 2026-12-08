#!/usr/bin/env python3
"""Entry for make.fun: Prediction - Solana's Lowest Price in the Next 24 Hours.

Writes the prediction line to /output/entry.txt.
"""

import os

ENTRY = "$57.40 — SOL breaks below the $58.68 support as the 7-day slide extends."
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 240


def validate(text: str) -> None:
    """Check the entry line is a usable, in-limit prediction before writing."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "$" not in text:
        raise ValueError("entry must contain the predicted price")


def main() -> None:
    validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry does not match the prediction line")


if __name__ == "__main__":
    main()
