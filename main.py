#!/usr/bin/env python3
"""Entry generator for the make.fun bounty
'One Line, Anyone: Advice for a Fresh Start'.

Writes a single line of advice for someone starting over to
/output/entry.txt. Deterministic: same input, same bytes, every run.
No randomness, no network, no time dependence — output is fixed.
"""

import os

ENTRY = "Shrink today's job to fit one sticky note, finish it before lunch, and let the peeled note be your first win."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
