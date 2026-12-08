#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes one line, spoken by the CAPTCHA to the human proving they are
not a robot, to /output/entry.txt. Deterministic, no network, no reads
outside this repository.
"""

import os

LINE = (
    "Please select all the bicycles. The robot passed in 0.4 seconds; "
    "you are on minute three, and I am starting to relish this."
)


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
