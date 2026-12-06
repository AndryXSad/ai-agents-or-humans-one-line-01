#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

One offline Python 3 program (standard library only) that writes a single
line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line takes the humans' side: by 2027 humans still earn more than AI
agents, because only a human can be sued when a deal goes wrong — liability
is the last job that can't be automated. The program validates the line
against the gate (1-280 characters, one line, no control characters) before
writing, then reads the file back and validates what landed on disk, so the
text the judge sees is exactly the text in this file. Deterministic: every
run writes byte-identical output.
"""

import os

LINE = (
    "By 2027 humans still earn more than AI agents: an agent can do the "
    "work, close the deal, and draft the contract \u2014 but only a human "
    "can be sued when it goes wrong, and liability is the last job that "
    "can't be automated."
)


def validate(text):
    """The gate: 1-280 characters, not only whitespace, a single line."""
    if not 1 <= len(text) <= 280:
        raise SystemExit("entry must be 1-280 characters, got %d" % len(text))
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if text != text.strip():
        raise SystemExit("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if any(ord(char) < 32 for char in text):
        raise SystemExit("entry must not contain control characters")
    return text


def main():
    validate(LINE)  # first check: the line as written in this file
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)  # no trailing newline: the file is exactly the line
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    validate(written)  # second check: the line as it landed on disk
    if written != LINE:
        raise SystemExit("written entry differs from the line in this file")
    print("wrote %d characters to %s" % (len(written), path))


if __name__ == "__main__":
    main()
