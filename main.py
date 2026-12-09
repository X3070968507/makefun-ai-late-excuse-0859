#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun entry."""

import os

ENTRY = "Sorry I'm late — I hit traffic: 47 open tabs, and not one of them would let me merge."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"Entry must be 1-140 chars, got {len(ENTRY)}"
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
