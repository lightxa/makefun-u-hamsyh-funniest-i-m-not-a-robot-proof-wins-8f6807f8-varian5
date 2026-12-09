"""Cat-uprighting apology: a one-liner proof of humanity.

The script assembles a single sentence about a dizzy cat, checks it
character by character against the contest limits, and drops it into
the output file the harness reads.
"""

from pathlib import Path

TARGET_DIR = Path("/output")
TARGET_FILE = TARGET_DIR / "entry.txt"

FRAGMENTS = (
    "I rotated the upside-down cat until it was upright, ",
    "then apologized to it for making it dizzy.",
)


def stitch(parts):
    """Join the stored fragments into the finished line."""
    joined = ""
    for piece in parts:
        joined += piece
    return joined


def audit_line(line):
    """Scan the line char by char: length, word tally, one full stop."""
    length = 0
    words = 0
    inside_word = False
    stops = 0
    for ch in line:
        length += 1
        if ch == ".":
            stops += 1
        if ch.isspace():
            inside_word = False
        elif not inside_word:
            inside_word = True
            words += 1
    if not line.strip():
        raise ValueError("blank line")
    if not 1 <= length <= 250:
        raise ValueError("line length outside 1..250")
    if words > 25:
        raise ValueError("too many words")
    if stops != 1 or not line.rstrip().endswith("."):
        raise ValueError("must be exactly one sentence")
    return True


def emit_line():
    """Validate the stitched line, then write it to the output file."""
    line = stitch(FRAGMENTS)
    audit_line(line)
    TARGET_DIR.mkdir(parents=True, exist_ok=True)
    TARGET_FILE.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    emit_line()
