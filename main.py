"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one deterministic, hand-written excuse to /output/entry.txt.

Punchline structure: a sincere setup (typing a thoughtful reply),
a vivid, specific distraction (a pigeon fighting its own reflection),
then a twist landing on the single letter that survived — "k".
The text is a fixed constant, so every run writes identical bytes.
"""

import os

ENTRY = (
    "I started typing a thoughtful reply, got distracted by a pigeon "
    "fighting its own reflection, and by the time I looked back "
    "'k' was the only survivor."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
