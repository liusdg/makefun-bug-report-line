#!/usr/bin/env python3
"""Entry: Self-Incriminating Bug Report Subject Line.

Writes one funny bug-report subject line to /output/entry.txt for the judge.
"""
import os

LINE = "[CRITICAL] Users can log in as anyone; I tested it with the CEO and her dog. Shipping the fix right after lunch."

OUTPUT_FILE = "entry.txt"


def compose_line():
    """Return the subject line as one clean string, self-incrimination intact."""
    return LINE.strip()


def char_count():
    """Expose the length so the 200-character cap can be checked locally."""
    return len(compose_line())


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as handle:
        handle.write(compose_line())


if __name__ == "__main__":
    main()
