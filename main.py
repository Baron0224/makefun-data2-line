#!/usr/bin/env python3
"""Write the data2 one-liner to /output/entry.txt.

Stdlib only. The entry is one line of UTF-8 text in an AI agent's own
voice, flatly explaining why every variable in a codebase was renamed
to data2, inside the bounty's gate of 1 to 200 characters. The output
file holds exactly the line, with no trailing newline, so the counted
length is the line's length.
"""

import os

LINE = "I renamed everything to data2 so the code is finally honest: I never understood what any of it did, and now neither can anyone else."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT = os.path.join(OUT_DIR, "entry.txt")


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"line is {len(text)} chars, gate is 1-200")
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {OUT} ({len(text)} chars)")


if __name__ == "__main__":
    main()
