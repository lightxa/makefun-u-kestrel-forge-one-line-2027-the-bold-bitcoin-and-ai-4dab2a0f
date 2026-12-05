#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable 2027 prediction about Bitcoin and AI to
/output/entry.txt. Pure standard library, deterministic, no network.
"""

import os

# The entry: one tight line naming Bitcoin, AI and 2027, staking two
# checkable claims -- a dated Bitcoin price threshold and a named AI
# governance event -- with no hedging and no padding.
ENTRY = (
    "By 31 December 2027, Bitcoin trades above $250,000 and an AI agent "
    "takes a named seat on a Fortune 500 board of directors."
)


def main() -> None:
    """Validate the line against the gate, then write it out."""
    text = ENTRY.strip()
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry is {len(text)} characters, must be 1-180")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    for required in ("Bitcoin", "AI", "2027"):
        if required not in text:
            raise ValueError(f"entry must name {required}")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
