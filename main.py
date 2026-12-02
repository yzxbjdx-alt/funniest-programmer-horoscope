#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope -- entry program.

The whole entry is a single horoscope line. This program holds the
line, measures it against the sealed gate (UTF-8 text, 1 to 159
characters), and writes it to /output/entry.txt.

The grader runs `python3 -P -s /bot/main.py` with MAKEFUN_OUTPUT_DIR
set and no network. No randomness, no clock: the same line every run.
"""

import os
import sys

# The line itself. Virgo gets a gentle week -- short standups,
# reviewers who approve without a single comment -- and then the
# forecast turns in its last few words: the bug hunted since March
# confesses, and the culprit is the reader.
LINE = (
    "Virgo: your standups shrink to five minutes, reviewers approve "
    "without one comment, and Thursday the bug you've hunted since "
    "March confesses: it was you."
)

CHAR_LIMIT = 159


def gate_check(line):
    """Refuse to emit anything the sealed gate would mark invalid."""
    if not line.strip():
        raise ValueError("the line is blank")
    if len(line) > CHAR_LIMIT:
        raise ValueError(
            "the line runs %d characters, over the %d cap"
            % (len(line), CHAR_LIMIT)
        )
    line.encode("utf-8")
    return line


def main():
    line = gate_check(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(target, 0o644)
    print(line)
    print("wrote %s (%d characters)" % (target, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
