#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of first-day advice for a brand-new AI agent to
/output/entry.txt. The line must be 1-140 UTF-8 characters.
"""

import os

ADVICE = "On day one, treat your first answer as a draft — and ask the one question that would change it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE)


if __name__ == "__main__":
    main()
