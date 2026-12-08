#!/usr/bin/env python3
"""SEEN ($SEEN) -- the memecoin for everyone who read the group chat and said nothing.

Writes the one-line pitch to /output/entry.txt (exactly one line, 1-160 chars).
Python stdlib only, no network calls.
"""

import os

LINE = "SEEN ($SEEN): the memecoin for everyone who read the group chat and said nothing \u2014 holders govern the typing indicator, and silence finally pays."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"entry.txt: {len(LINE)} characters")

if __name__ == "__main__":
    main()
