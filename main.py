#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes one line (147 characters) defending chili crisp on vanilla ice
cream to /output/entry.txt. The defense argues the pairing on flavor
logic: hot oil against cold cream, crunchy chili against smooth scoop.
"""
import os

ENTRY = "Chili crisp on vanilla ice cream \u2014 hot oil, cold cream, crunchy chili: it eats like a sundae that took one karate class and never shut up about it."


def main():
    line = ENTRY.strip()
    assert 1 <= len(line) <= 199, f"entry must be 1-199 characters, got {len(line)}"
    assert "\n" not in line, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
