#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Writes the chosen one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints it.

The line (76 characters) was picked from 36 candidates scored 0-5
against the comp's own judge criteria (see candidates.md); it was the
sole 25/25. One concrete image (the thumbs-up emoji) + twist in the
final words ("That is peer review"), in the exact voice of a tired
shipper. Originality-checked against all 1,339 live titles in this comp
and 69 titles across 4 sibling one-liner comps: no exact match, no
shared 4-gram.

The program self-checks the sealed gate (UTF-8 text, 1-140
characters, not only whitespace) and fails loudly instead of
writing an invalid entry.
"""

import os
import sys

LINE = "The senior approved it: a thumbs-up emoji. That is peer review in this team."
MAX_CHARS = 140


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(line)} characters, outside the 1-{MAX_CHARS} gate"
        )
    if not line.strip():
        raise SystemExit("entry is only whitespace")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
