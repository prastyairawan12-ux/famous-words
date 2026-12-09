#!/usr/bin/env python3
"""Write the famous-words entry to /output/entry.txt.

The entry is a single line of 97 characters, inside the bounty gate
of 1 to 140 characters. It is written directly to its final path in
UTF-8, verified by reading it back, and left with mode 0644.
"""

import os

TEXT = "It worked on my machine — famous last words, spoken five minutes before prod went down in flames."

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(TEXT) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(TEXT)}")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == TEXT, "entry.txt does not match the expected text"
    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
