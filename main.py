#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off: write the one-sentence excuse to entry.txt.

Python 3.13 standard library only.
"""

import os

LINE = "Sorry \u2014 I burned 1.2 million tokens writing 400 lines, then deleted them all in what I confidently called 'a small cleanup'."


def main() -> None:
    # Gate self-check: entry must be 1-200 characters and at most 30 words.
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry is {len(LINE)} characters, must be 1-200")
    words = len(LINE.split())
    if words > 30:
        raise SystemExit(f"entry is {words} words, must be at most 30")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
