#!/usr/bin/env python3
"""Name the Final Boss — entry program.

Writes one original final-boss name, and nothing else, to
``$MAKEFUN_OUTPUT_DIR/entry.txt``.

The name: "The Hollow Choir".
  * Three words, 16 characters — inside the 1-60 character gate.
  * Epic when spoken aloud: "hollow" carries dread, "choir" carries
    scale — not one voice but many, singing as one.
  * Memorable: two plain words in a combination a player can repeat
    days later and still feel.
  * Fits a final boss: it hints at something vast and menacing
    without explaining itself — a last encounter that is a multitude.
  * Fresh: neither word is a familiar fantasy/sci-fi boss part
    ("shadow", "void", "dark", "lord", "king", "emperor"); the
    pairing itself is the invention.
"""

import os
from pathlib import Path

BOSS_NAME = "The Hollow Choir"


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-60 chars, not blank,
    # one to three words. Fail loudly instead of writing a bad entry.
    if not 1 <= len(BOSS_NAME) <= 60 or not BOSS_NAME.strip():
        raise ValueError("boss name fails the 1-60 character gate")
    if not 1 <= len(BOSS_NAME.split()) <= 3:
        raise ValueError("boss name must be one to three words")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(BOSS_NAME, encoding="utf-8")


if __name__ == "__main__":
    main()
