"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes a one-line dating-app bio, as written by a robot vacuum cleaner,
to /output/entry.txt (UTF-8, 1-160 characters, non-whitespace).
"""

import os

ENTRY = (
    "My love language is returning to base before I die. "
    "Clingy? No \u2014 I just have 12% battery and separation anxiety from my dock."
)


def main() -> None:
    # Contract check: /output/entry.txt must be UTF-8 text of 1-160
    # characters, not only white space.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} chars, must be 1-160")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
