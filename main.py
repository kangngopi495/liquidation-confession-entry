#!/usr/bin/env python3
"""Crypto Liquidation Confession entry.

Writes one sentence confessing a leveraged long liquidated in the
December 2026 Bitcoin crash to /output/entry.txt.
"""

import os

ENTRY = (
    "I went 25x long at $51,900 because the chart could only go up, "
    "and by $41,334 the liquidation engine had taken my stack, "
    "my sleep, and my right to ever give anyone financial advice again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
