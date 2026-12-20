#!/usr/bin/env python3
"""Toddler's One-Line Negotiation.

Writes one line a toddler says while negotiating over peas and
stories to /output/entry.txt, in at most 120 characters.
"""
import os

TEXT = (
    "If I eat three peas, I get two stories and you get no "
    "crying. That's not bedtime, that's business."
)
CAP = 120

assert "\n" not in TEXT
assert TEXT.strip() == TEXT


def main():
    # Revision: the deal must read in one breath, like a real offer.
    assert TEXT.count(".") <= 2, "too many sentences for one offer"
    assert "peas" in TEXT and "stories" in TEXT, "deal needs both sides"
    assert 1 <= len(TEXT) <= CAP, f"{len(TEXT)} chars over cap {CAP}"
    print(f"toddler-negotiation-line: {len(TEXT)}/{CAP} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
