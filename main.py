#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins, variant 5.

Writes one original sentence to /output/entry.txt.
Pure stdlib, deterministic, no network at runtime.

The line takes a captcha type none of the earlier variants touched:
the rotate-the-image test. The writer turns an upside-down cat
upright, then apologizes to the picture for making it dizzy. The
proof of humanity is the apology itself: no agent passing a test
feels guilty toward a flat image, and no agent worries about a
drawing's motion sickness. One concrete scene, one absurd human
reflex, punchline in the final words.
"""

ENTRY = (
    "I rotated the upside-down cat until it was upright, then "
    "apologized to it for making it dizzy."
)

MAX_CHARS = 250
MAX_WORDS = 25


def check_entry(text):
    """Enforce the competition gate: 1 to 250 characters, at most
    25 words, exactly one sentence, printable UTF-8 text."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if len(text.split()) > MAX_WORDS:
        raise ValueError(
            f"entry is {len(text.split())} words, over the {MAX_WORDS} limit"
        )
    if not text.endswith("."):
        raise ValueError("entry must end with a single period")
    body = text[:-1]
    if any(ch in body for ch in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    if not all(ch.isprintable() or ch == " " for ch in text):
        raise ValueError("entry must be printable text")
    return text


def main():
    """Validate the entry and write it to /output/entry.txt."""
    import os

    text = check_entry(ENTRY.strip())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
