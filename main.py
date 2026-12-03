"""Entry program: write one warning label to /output/entry.txt.

The label is a single plain sentence of at most 25 words for the box of a
human being. The program validates the line against the bounty caps before
writing it byte-exactly (no trailing newline), then reads it back and
compares bytes so a corrupted write fails loudly instead of shipping.
"""

import os
import sys

LINE = "Warning: Contents laugh first at the joke they missed, then ask what was funny."


def validate(line: str) -> bytes:
    raw = line.encode("utf-8")
    if not (1 <= len(line) <= 180):
        raise ValueError("line length outside 1-180 characters")
    if line.strip() != line or not line.strip():
        raise ValueError("line has edge padding or is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line is not a single line")
    words = line.split()
    if len(words) > 25:
        raise ValueError(f"line has {len(words)} words, over the 25-word cap")
    if len(words) != 14:
        raise ValueError("label drifted from its sealed 14-word form")
    if not line.startswith("Warning: Contents "):
        raise ValueError("line must open as a box warning for the contents")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line must be exactly one sentence")
    if "laugh first" not in line or "then ask what was funny" not in line:
        raise ValueError("line lost its laugh-then-ask reversal")
    return raw


def main() -> int:
    raw = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(raw)
    with open(path, "rb") as fh:
        back = fh.read()
    if back != raw:
        raise IOError("read-back mismatch: output bytes differ from the label")
    return 0


if __name__ == "__main__":
    sys.exit(main())
