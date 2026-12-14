#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You — rebuild entry.

Writes one line (25 words or fewer) in the voice of a phone battery down to
its last 3% charge to /output/entry.txt. Deterministic: no network, no
clock, no randomness, no input.
"""
import os

ENTRY = "I'm at 3% because you tracked your dumplings for 40 minutes like they owed you money."

def check_entry(text: str) -> str:
    """Guard the brief's hard limits before anything reaches /output."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    words = len(text.split())
    if words > 25:
        raise ValueError(f"entry must be 25 words or fewer, got {words}")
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
