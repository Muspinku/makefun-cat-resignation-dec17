#!/usr/bin/env python3
"""The cat resigns — fourteen tail-pulls, one warning for leaving.

A single formal line, at the gate's edge: 152 characters, 25 words.
The toddler got promoted for 'gentle hands'; the cat got written up
for walking away. This runner guards both limits and writes the
line to the output folder.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Dear Management, I resign: your toddler pulled my tail 14 times, "
    "got promoted to 'gentle hands,' and I received a performance "
    "warning for leaving again."
)


def guard(line: str) -> None:
    if len(line) > 200:
        raise SystemExit(f"line is {len(line)} chars, over the 200 gate")
    words = line.split()
    if len(words) > 25:
        raise SystemExit(f"line is {len(words)} words, over the 25 gate")
    if "\n" in line:
        raise SystemExit("the resignation must be one line")
    if "14 times" not in line or "leaving again" not in line:
        raise SystemExit("the grievance and the twist must both survive")


def main() -> int:
    guard(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} chars, {len(LINE.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
