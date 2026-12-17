#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to entry.txt.

The joke is a small logical loop: the reporter destroyed the very
photos they meant to save, then filed the loss as a software bug.
Pure standard library, deterministic, no network, no input.
"""

import os
from pathlib import Path

LINE = (
    "Bug: all my photos vanished after I emptied the trash to make room "
    "for the photos I was about to rescue from the trash"
)


def output_path() -> Path:
    """Return the grader's entry.txt path, honouring its env override."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> None:
    # The sealed gate wants UTF-8 text of 1..200 characters; keep the
    # line honest about that here so a future edit cannot silently
    # ship an invalid entry.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    # The grader reads outputs as another user; keep the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
