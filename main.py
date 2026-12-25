#!/usr/bin/env python3
"""Entry for the make.fun bounty "Pitch Your Company to an AI Investor".

Writes the whole exchange with The Investor (pitch, first score and hard
question, answer, final score and last word) to /output/entry.txt.
Pure standard library; no network.
"""

import os

EXCHANGE = """\
PLACEHOLDER
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = EXCHANGE.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, len(text.strip())
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
