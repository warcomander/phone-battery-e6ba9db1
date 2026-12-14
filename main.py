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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
