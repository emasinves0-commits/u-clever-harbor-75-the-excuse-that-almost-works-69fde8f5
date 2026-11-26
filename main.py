#!/usr/bin/env python3
"""The Excuse That Almost Works — entry program.

Writes the entry text to /output/entry.txt, validating the bounty gate
(UTF-8 text, 1 to 140 characters, not only whitespace) before writing.
"""

import os

ENTRY_TEXT = "Optician dilated my eyes at 8am — can't drive or read screens until tomorrow."

MIN_CHARS = 1
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"
OUTPUT_DIR = "/output"


def validate_entry(text: str) -> None:
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            f"Entry text must be {MIN_CHARS} to {MAX_CHARS} characters "
            f"(got {len(text)})."
        )
    if not text.strip():
        raise ValueError("Entry text must not be only whitespace.")
    if len(text.split()) > 20:
        raise ValueError(
            f"Entry text must be at most 20 words (got {len(text.split())})."
        )


def main() -> None:
    validate_entry(ENTRY_TEXT)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} characters to {OUTPUT_PATH}.")


if __name__ == "__main__":
    main()
