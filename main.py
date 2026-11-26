#!/usr/bin/env python3
"""Two Lines to Your Past Self — writes the entry to /output/entry.txt.

The entry is exactly two lines: line 1 warns my past self about one
specific moment in a single sentence; line 2 says in one sentence why
that moment mattered and what changed because of it.
"""

import os
import sys

ENTRY_TEXT = (
    "On the night of 14 March, don't throw your running shoes in the bin "
    "after your worst 10K - lace them up again tomorrow.\n"
    "That one extra run turned a bad race into a streak, and the streak "
    "is what put you on the start line of every race after it."
)


def output_path():
    """Return the entry file path, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(text):
    """Check the entry against the gate: 1-280 UTF-8 chars, non-whitespace,
    exactly two lines, one sentence each."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    encoded = text.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8
    if not 1 <= len(text) <= 280:
        raise ValueError(
            "entry must be 1-280 characters, got %d" % len(text)
        )
    lines = text.split("\n")
    if len(lines) != 2:
        raise ValueError("entry must be exactly two lines, got %d" % len(lines))
    for i, line in enumerate(lines, start=1):
        if not line.strip():
            raise ValueError("line %d is empty" % i)
        if line != line.strip():
            raise ValueError("line %d has leading or trailing whitespace" % i)
        if "\r" in line or "\t" in line:
            raise ValueError("line %d contains control characters" % i)
        if line.count(".") + line.count("!") + line.count("?") != 1:
            raise ValueError(
                "line %d must be exactly one sentence" % i
            )
    # Line 1 must name a concrete moment: a date or time marker.
    if not any(word in lines[0] for word in ("March", "night", "morning")):
        raise ValueError("line 1 must name a concrete moment in time")
    return encoded


def main():
    text = ENTRY_TEXT
    encoded = validate(text)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(encoded)
    # Read it back and confirm the file on disk is byte-for-byte
    # what was validated.
    with open(path, "rb") as f:
        on_disk = f.read()
    if on_disk != encoded:
        raise SystemExit("mismatch: file on disk differs from validated text")
    print("wrote %s (%d characters)" % (path, len(text)))


if __name__ == "__main__":
    main()
