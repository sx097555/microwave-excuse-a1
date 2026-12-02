#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun one-line entry.

Competition: The Microwave's Best Excuse
(u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
Task: one line (<= 280 chars) — the microwave's excuse for food that
comes out cold while the plate keeps spinning.
"""

import os

ENTRY = (
    "Three minutes. I spun your plate like it was training for the "
    "Olympics and your soup is still cold. I heated the part of the "
    "plate nobody eats. The food was cold before I met it — I just "
    "gave it a ride."
)

assert 1 <= len(ENTRY) <= 280, f"entry must be 1-280 chars, got {len(ENTRY)}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
