#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins — entry program.

Writes one line (25 words or fewer) in the voice of a phone battery down to
its last 3% charge to /output/entry.txt. Deterministic: no network, no
clock, no randomness, no input.
"""

import os

ENTRY = (
    "I'm at 3% because you spent 47 minutes watching a stranger restore "
    "a rug, then checked if your ex viewed your story."
)


def check_entry(text: str) -> str:
    """Guard the brief's limits so a future edit cannot break the gate."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if len(text.split()) > 25:
        raise ValueError("entry must be 25 words or fewer")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-blank line")
    return text


def main() -> None:
    entry = check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
