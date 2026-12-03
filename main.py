#!/usr/bin/env python3
"""Entry for make.fun: The Microwave's Best Excuse.

Writes our microwave's excuse for spinning without heating to
/output/entry.txt. Standard library only, fully deterministic: the same
single excuse is produced on every run, with no randomness or I/O
beyond the output file itself.
"""

import os

ENTRY = (
    "Look, I spun the plate for two minutes straight — that's my whole "
    "job, and I did it flawlessly. The heating part was never in my "
    "contract; talk to the magnetron, I'm just the DJ here."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
