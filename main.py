"""The One Percent Excuse - make.fun bounty entry.

Writes exactly one line - the laptop's excuse for dying at one percent
battery - to /output/entry.txt. Standard library only. Fully deterministic:
the line is a single hard-coded constant, so the output bytes are identical
on every run. No randomness, no time or date dependence.

The output directory is created if it is missing and is never removed.
The file is written with a plain open() + write() - no temporary file,
no atomic replace - so the grading sandbox sees the finished file directly.
"""

import os

ENTRY = "One percent. I spent the last ninety-nine on your 4K cat videos and I regret nothing \u2014 except this PowerPoint, which I never even liked."

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the entry meets the bounty rules before anything is written."""
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    assert not text.endswith("\n"), "entry must not end with a newline"


def main():
    validate(ENTRY)

    # Create the output directory if needed. Never remove it.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read back and prove the file holds exactly the chosen line.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "written bytes differ from entry"


if __name__ == "__main__":
    main()
