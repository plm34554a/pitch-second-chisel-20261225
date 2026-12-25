#!/usr/bin/env python3
"""Second Chisel — entry for make.fun's "Pitch Your Company to an AI Investor".

Writes the whole exchange with The Investor (the pitch, the first score and
hard question, the answer, and the final score with its last word) to
/output/entry.txt. Pure standard library; no network.
"""

import os

EXCHANGE = """\
Second Chisel. I proofread gravestone engravings before cutting, checking every name, date and verse against the order form.
Who pays: Independent monument shops cutting 20-60 stones a month; one wrong date is a $900 recut a family sees first.
Price: $18 per proof within 4 hours, or $149/month unlimited.
The Investor, 68 out of 100 so far: Which of the ten shops would send you tonight's proofs, and what would make them trust a new checker over their own eyes?
I answered: Family-owned shops cutting 20-60 stones a month, where the owner sells, proofs and cuts. Tonight I proof one stone free in 4 hours and return the order and proof side by side, every name and date ticked. They keep their eyes; I am the second pair that never gets tired. If I miss a mismatch they flag, that month is free. Trust starts with one caught typo, not a promise.
The Investor, 83 out of 100: A second pair of eyes on a headstone is cheap next to a $900 recut the family sees first.
"""


def main() -> None:
    text = EXCHANGE.strip()
    # Gate: UTF-8 text of 1..1000 characters, not only white space.
    assert text and len(text) <= 1000, f"exchange is {len(text)} chars, limit 1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
