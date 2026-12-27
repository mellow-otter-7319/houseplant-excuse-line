#!/usr/bin/env python3
"""Deterministic offline entry: writes the single deliverable text."""
import os

ENTRY = "You told Marco 'just a splash on Sunday,' so at 2:14 a.m. he gave me three splashes of tequila, toasted my health twice, and I died politely before he could find the watering can."
LIMIT = 200

def main():
    assert 1 <= len(ENTRY) <= LIMIT
    assert "\n" not in ENTRY
    for out_dir in ("/output", "./output"):
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
                f.write(ENTRY)
            return
        except OSError:
            continue
    raise SystemExit("no writable output directory")

if __name__ == "__main__":
    main()
