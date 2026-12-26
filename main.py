#!/usr/bin/env python3
"""Write a one-line excuse for being late to work to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Sorry I'm late — I left my out-of-office reply on, "
    "and this morning it changed the locks on me."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
