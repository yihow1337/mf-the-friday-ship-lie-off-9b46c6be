#!/usr/bin/env python3
"""The Friday Ship Lie-Off: emit the one-liner as the artifact.

The line lives in entry.txt beside this file, so the text that ships is the
text under version control. Deterministic by construction: no clock, no
randomness, no network -- the same bytes every run.

Output: $MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt.
Gate: UTF-8, 1 to 140 characters, not only whitespace.
"""

import os
import sys

LIMIT = 140
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def read_line() -> str:
    """The single line, stripped of the source file's trailing newline."""
    with open(SOURCE, encoding="utf-8") as handle:
        return handle.read().strip()


def main() -> int:
    text = read_line()
    if not text or len(text) > LIMIT:
        print("gate would reject: %d chars" % len(text), file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")

    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
