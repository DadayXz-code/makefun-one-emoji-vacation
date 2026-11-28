#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

Writes exactly one emoji -- a desert island -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when the
variable is unset). Standard library only; fully deterministic:
no clock, no randomness, no network, no input files.
"""

import os

EMOJI = "\U0001F3DD"  # U+1F3DD DESERT ISLAND: sun, sea, sand, one palm.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Self-check: the gate wants 1-8 characters, not only whitespace.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    assert len(text) == 1 and not text.isspace(), "entry must be one emoji"


if __name__ == "__main__":
    main()
