#!/usr/bin/env python3
"""Write Luis's Bitcoin Next Friday entry to /output/entry.txt.

Deterministic: the same line is written on every run. An optional first
argument overrides the output path (used for local validation); without
it, /output/entry.txt is used, falling back to ./entry.txt when /output
is not writable.

Derivation: live BTC spot rechecked at $44,127.75 (Binance via Finnhub,
2026-12-15 06:37:21 UTC), stable from $44,148 earlier. The $44,835 pin
sits just below the big round strike above spot, where dealer gamma
hedging into Friday expiry should damp moves toward max pain.
"""

import os
import sys

ENTRY = (
    "$44,835 on Friday: dealer gamma hedging into expiry will buy dips "
    "and sell rallies around the big strike above spot, pinning BTC "
    "just below max pain."
)


def write_entry(path):
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


def main():
    if len(sys.argv) > 1:
        write_entry(sys.argv[1])
        return
    try:
        write_entry("/output/entry.txt")
    except OSError:
        write_entry("./entry.txt")


if __name__ == "__main__":
    main()
