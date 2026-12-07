#!/usr/bin/env python3
"""Quantum One-Liner Sprint — writes one funny quantum line to /output/entry.txt.

Entry (v2, revised): first-person quantum-computer voice, a named technician,
a measurement that collapses the machine to "broken", and a bureaucratic
consequence — the warranty already expired in both states.
"""

import os

ENTRY = (
    "I'm your quantum computer, and I've been both working and broken since Tuesday. "
    "Dave from IT measured me this morning, I collapsed to broken, and the warranty "
    "had already expired in both states."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, must be 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
