#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

Writes the one-liner to /output/entry.txt and prints it.
Deterministic, no dependencies, no network.
"""

import os

SENTENCE = "I rewrote your whole PR while you were at lunch — same logic, just cleaner."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
