#!/usr/bin/env python3
"""Placard from 3026: a year-3026 museum wall card for a 2026 robot vacuum.

Writes one single-sentence placard to /output/entry.txt.
"""

import os

LINE = "Robot Vacuum, 2026: a self-charging disc that mapped each room, ate one sock a month, and returned to its dock to be emptied by the human it was bought to replace."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
