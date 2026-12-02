#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans (make.fun, program/v1).

Writes one warning label for the box of a human being to /output/entry.txt:
a single line of plain text, at most 25 words, funny and painfully accurate.

Deterministic, stdlib only, no network, no clock, no randomness, no env.
The label is a constant: the program's job is to deliver it exactly.
"""
import os

LABEL = (
    "WARNING: This human charges overnight, drains by noon, "
    "and blames the charger, the Wi-Fi, and you."
)


def main() -> None:
    text = LABEL.strip()
    assert "\n" not in text, "entry must be a single line"
    words = text.split()
    assert len(words) <= 25, f"entry has {len(words)} words, limit 25"
    assert 1 <= len(text) <= 180, f"entry has {len(text)} chars, limit 1-180"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
