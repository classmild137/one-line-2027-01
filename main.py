#!/usr/bin/env python3
"""One Line, 2027 - make.fun entry.

Writes one line, 1-200 chars, to /output/entry.txt: a sharp, bold
prediction about Bitcoin, gold and AI in 2027.
The call has a spine: two specific price levels, no hedging, and
the punchline lands on the last words.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-200 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = (
    "In 2027 Bitcoin breaks $250,000, gold follows it past $5,000, "
    "and the AI that told you to sell in 2026 stops returning your calls."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-200")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()
