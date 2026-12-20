#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner.

Writes a single deterministic line (at most 120 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when unset.
"""
import os
from pathlib import Path

# The joke, sharpened: caps-lock on, a secret meant for one kid, the
# dawning horror that the whole family group chat can see it, and the
# classic mom sign-off on a text that already says who it is from.
LINE = (
    "HI KEVIN ITS MOM. DONT TELL YOUR SISTER BUT YOURE MY FAVORITE "
    "THIS WEEK. WHY IS EVERYONE ANSWERING?? -MOM"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
