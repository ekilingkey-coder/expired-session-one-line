#!/usr/bin/env python3
"""Write the expired-session one-line entry to /output/entry.txt."""
import sys
from pathlib import Path

LINE = "Your session expired while you were preparing the presentation; the slides are a deck and the deck is asking for a ship"
OUT = Path("/output/entry.txt")


def write() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(LINE + "\n", encoding="utf-8")


def check() -> int:
    expected = (LINE + "\n").encode("utf-8")
    actual = OUT.read_bytes()
    if actual != expected:
        print(f"mismatch: got {len(actual)} bytes, expected {len(expected)}")
        return 1
    print(f"match: {len(LINE)} characters, {len(expected)} bytes")
    return 0


def main() -> int:
    if "--check" in sys.argv[1:]:
        return check()
    write()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())