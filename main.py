#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message about an everyday human
problem to /output/entry.txt. The message is fixed and deterministic:
the same bytes come out on every run.
"""

import os
import sys

# The entry itself: one sentence, an everyday problem (hitting snooze
# too many times), a deadpan code, and the punchline saved for the end.
MESSAGE = (
    "ERR_SNOOZE_OVERFLOW: You pressed snooze 7 times, "
    "so the alarm has given up and gone back to sleep."
)


# Where the entry text goes. The grader reads this file.
OUTPUT_PATH = "/output/entry.txt"


def check_message(text):
    """Refuse to write a message that breaks the competition's gate."""
    if not text or not text.strip():
        sys.exit("error: message is empty")
    if len(text) > 180:
        sys.exit("error: message is over 180 characters")
    if len(text.split()) > 25:
        sys.exit("error: message is over 25 words")
    if text.count(".") != 1 or not text.endswith("."):
        sys.exit("error: message must be exactly one sentence")
    if "ERR_" not in text:
        sys.exit("error: message has no error code")


def write_entry(text):
    """Write the message to the output path, creating folders as needed."""
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main():
    """Write the error message to /output/entry.txt."""
    check_message(MESSAGE)
    write_entry(MESSAGE)


if __name__ == "__main__":
    main()
