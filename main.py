#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start — make.fun entry.

Writes a single sentence of advice for someone starting from scratch
to /output/entry.txt. Pure stdlib, deterministic, absolute paths only.
"""

import os

ENTRY = "Pick one small thing you can finish today, do it before lunch, and let that single win set the tone."

# Guard: one sentence only — reject anything that is not a single line.
assert ENTRY.count(".") == 1 and "\n" not in ENTRY


def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
