#!/usr/bin/env python3
"""The Printer Finally Answers — make.fun text entry.

Writes one line, in the office printer's own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt. Pure standard library; the output is
byte-identical on every run.
"""

import os
from pathlib import Path

LINE = (
    "I have fed 47,312 sheets without a word. "
    "The one time I jammed, you thumped me four times "
    "and read zero error codes. The jam was you."
)


def main() -> None:
    # Gate: the entry must be a single line of 1-240 characters.
    assert 1 <= len(LINE) <= 240, "entry outside the 1-240 character gate"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
