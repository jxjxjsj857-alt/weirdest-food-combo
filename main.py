#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Chili crisp on vanilla ice cream: hot oil meets cold cream, crunchy chili
against smooth vanilla. The defence is the contrast itself.
"""
import os

ENTRY = "Chili crisp on vanilla ice cream — hot oil, cold cream, crunchy chili: it eats like a sundae that took one karate class and never shut up about it."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")

if __name__ == "__main__":
    main()
