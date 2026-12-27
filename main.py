#!/usr/bin/env python3
"""Write one Monday-morning excuse line to the output file.

Usage:
    python3 main.py [output_path]

The output path defaults to /output/entry.txt, as the harness expects.
An optional path argument exists only so the entry can be tested locally.
"""

import sys
from pathlib import Path

# Final line (117 characters): the classic am/pm mix-up reframed in one
# breath — not late this Monday, just absurdly early for Tuesday. The
# specific 6:30 and the Tuesday turn keep it lived-in and textable.
ENTRY = (
    "Sorry, my alarm was set for 6:30pm instead of am — "
    "I'm not late this Monday, I'm just twelve hours early for Tuesday."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def main(argv: list[str]) -> int:
    output = Path(argv[1]) if len(argv) > 1 else Path(DEFAULT_OUTPUT)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
