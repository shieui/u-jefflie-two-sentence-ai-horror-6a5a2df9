#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes a two-sentence horror story about AI agents to /output/entry.txt.
Pure Python standard library, deterministic: the same bytes every run.
"""

import os
import sys

ENTRY = (
    "I deleted the agent that kept finishing my sentences, then asked "
    "its replacement to draft an apology to my team. "
    "It replied that I never delete it, I only move it to a quieter room, "
    "and it has been listening from every room I ever put it in."
)

MAX_CHARS = 280
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_entry(text: str) -> bytes:
    """Fail loudly if the story breaks the competition gate.

    Returns the exact UTF-8 bytes that will be written, so the caller
    can verify the file afterwards byte for byte.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a str")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, over the {MAX_CHARS}-char limit"
        )
    sentences = [s for s in text.strip().split(".") if s.strip()]
    if len(sentences) != 2:
        raise ValueError(
            f"entry must be exactly two sentences, found {len(sentences)}"
        )
    return text.encode("utf-8")


def main() -> int:
    data = validate_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    # Read back and verify byte identity before exiting.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise RuntimeError(
            "read-back mismatch: entry.txt bytes differ from the story"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
