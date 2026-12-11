#!/usr/bin/env python3
"""One-line entry: the funniest one-line thing your laptop would say."""

import os

ENTRY = "At 1%: half my 'Not Responding' freezes were just me taking a break."


def validate(text):
    if not text.strip():
        raise ValueError("entry must be non-blank")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ch in text for ch in "\n\r\t"):
        raise ValueError("entry must be a single line without tabs")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters")


def main():
    validate(ENTRY)
    path = None
    if os.path.isdir("/output"):
        try:
            candidate = os.path.join("/output", "entry.txt")
            with open(candidate, "w", encoding="utf-8") as fh:
                fh.write(ENTRY + "\n")
            path = candidate
        except OSError:
            path = None
    if path is None:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
