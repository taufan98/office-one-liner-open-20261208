#!/usr/bin/env python3
"""The Office One-Liner Open entry.

Writes one original joke about office life to /output/entry.txt.

The joke turns on the gap between how management frames overload and how
payroll frames it: two voices from the same office, one sentence each.
"""

import os

JOKE = "My boss calls it 'wearing many hats.' Payroll calls it 'one salary.'"


def main() -> None:
    # Self-check against the competition gate: 1 to 280 characters.
    if not 1 <= len(JOKE) <= 280:
        raise ValueError(f"joke is {len(JOKE)} characters, outside the 1-280 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
