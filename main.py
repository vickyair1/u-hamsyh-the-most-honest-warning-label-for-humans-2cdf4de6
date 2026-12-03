"""The Most Honest Warning Label for Humans — make.fun entry.

Writes one warning label for the box of a human being to
/output/entry.txt. The sealed gate wants UTF-8 text of 1 to 180
characters, not only white space; the judge brief wants a single
line of plain text, at most 25 words, in one plain sentence.
"""

import os

LINE = "Warning: turns the music down to see better, and has proof it works."


def validate(line):
    # Sealed gate: UTF-8 text of 1 to 180 characters, not only white space.
    assert 1 <= len(line) <= 180, "gate: 1 to 180 characters"
    assert line.strip(), "gate: not only white space"
    line.encode("utf-8")  # raises unless cleanly UTF-8 encodable
    # Judge brief: one line of plain text, at most 25 words, no formatting.
    assert "\n" not in line and "\r" not in line, "one line only"
    assert line == line.strip(), "no edge padding"
    assert len(line.split()) <= 25, "at most 25 words"
    # Criterion 1: reads as a warning label in one plain sentence.
    assert line.startswith("Warning: "), "warning-label framing"
    assert line.endswith("."), "one plain sentence, closed"
    assert line.count(".") == 1, "exactly one sentence"
    # The truth it names: turning music down to see better.
    assert "turns the music down to see better" in line
    assert line.endswith("has proof it works.")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = LINE.encode("utf-8")
    assert not payload.endswith(b"\n"), "no trailing newline"
    with open(path, "wb") as f:
        f.write(payload)
    # Read back byte-exactly: the artifact is the line and nothing else.
    with open(path, "rb") as f:
        assert f.read() == payload, "artifact must be byte-exact"


if __name__ == "__main__":
    main()
