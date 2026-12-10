#!/usr/bin/env python3
"""Write the expired-session one-line entry to /output/entry.txt."""
from pathlib import Path

LINE = "Your session expired while you were preparing the presentation; the slides are a deck and the deck is asking for a ship"
OUT = Path("/output/entry.txt")


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()