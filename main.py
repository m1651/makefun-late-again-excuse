#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes a single original excuse for arriving late to /output/entry.txt.
Deterministic: the same line is written on every run.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my dog learned to open the front door, "
    "so I spent twenty minutes negotiating with him on the front lawn."
)

OUTPUT_PATH = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
