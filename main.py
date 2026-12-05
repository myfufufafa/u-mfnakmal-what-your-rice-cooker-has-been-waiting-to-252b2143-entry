#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say -- make.fun entry.

Writes a single original one-liner in the voice of a rice cooker
(at most 140 characters) to /output/entry.txt, where the sealed
scorer reads it.
"""

import os

# The line, written as the machine finally saying the thing it has held in:
# one recurring detail (the burnt bottom scraped every Sunday), one
# deadpan escalation (the crust the owner calls "crispy" is the machine's
# skin), and the turn saved for the last two words. One voice, one read,
# 92 characters.
LINE = "You scrape my burnt bottom every Sunday and call it crispy. It is not crispy. It is my skin."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"
    assert text == text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
