"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable forecast to /output/entry.txt.
The call: custody flips first. By the end of 2027 a measurable pile
of bitcoin sits in 2-of-3 multisigs where AI agents hold two of the
keys and the human key is only the backup. The 55% confidence and
the 7,300 BTC threshold make the line provable right or wrong when
2027 closes, and the spare-tire image carries the whole idea.
"""

import os

CONFIDENCE = "55% chance"
DEADLINE = "by Dec 2027"
THRESHOLD = "7,300+ BTC sits in 2-of-3 multisigs"
MECHANISM = "AI agents hold two keys"
CLOSING_IMAGE = "the human is the spare tire"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def build_entry():
    entry = (
        f"{CONFIDENCE}: {DEADLINE}, {THRESHOLD}: "
        f"{MECHANISM}, {CLOSING_IMAGE}."
    )
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if "\n" in entry or not entry.strip():
        raise ValueError("entry must be one non-blank line")
    return entry


def main():
    entry = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
