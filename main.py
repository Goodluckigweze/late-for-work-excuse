#!/usr/bin/env python3
"""Late-for-Work Excuse — make.fun entry.

Writes the single funniest late-for-work excuse (one line, <=120 chars)
to /output/entry.txt when run.
"""

import os

ENTRY_TEXT = "Sorry I'm late \u2014 the lift died, so I carried a stranger's fridge up six flights, then the lift started working."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
