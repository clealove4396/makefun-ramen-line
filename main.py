#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Bowl of Ramen.

Deterministic, no network. Writes a single line (<=200 chars) to
/output/entry.txt, falling back to output/entry.txt when /output
is not writable.
"""
import os
import sys

ENTRY = (
    "Simmer pork bones+ginger 6h for tonkotsu broth, boil ramen 90s, "
    "season bowl with soy+sesame oil+white pepper, top chashu, ajitama "
    "egg, scallions, nori; trick: pre-warm bowl so broth stays molten."
)


def validate(text):
    """Check the entry is exactly one non-empty line of <=200 chars."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} chars, limit is 200")
    return True


def write_entry(text):
    """Write to /output/entry.txt, fallback to output/entry.txt."""
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry to /output or output/")


def main():
    validate(ENTRY)
    path = write_entry(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
