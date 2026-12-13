#!/usr/bin/env python3
"""AI coworker one-liner, version 4.

Writes exactly one line about working with an AI coworker to
entry.txt in the output directory ($MAKEFUN_OUTPUT_DIR, default
/output). The gate allows 1 to 120 characters of UTF-8 text.

Version 4 is the numbers-settle-a-bill angle: forty pages written
in a minute, thirty-nine deleted over three hours, one page net.
The arithmetic is the joke, and the reader can audit it.

Every number has its counter-number: 40 against 39, a minute
against 3 hours, and the spelled-out "one page" is the settled
balance rather than a bare digit. "Together" makes it a coworker
story instead of a complaint: the productivity is jointly owned.
"""

import os
import sys

ENTRY = "The AI wrote 40 pages in a minute; I spent 3 hours deleting 39, so together we netted one page."

STOCK_PHRASES = (
    "per my last prompt",
    "as an ai",
    "never sleeps",
    "24/7",
    "hallucinated",
)

MIN_CHARS = 1
MAX_CHARS = 120


def check_single_line(line):
    """The bounty wants one line: no embedded line breaks."""
    assert "\n" not in line, "entry must be a single line"
    assert "\r" not in line, "entry must be a single line"
    assert line == line.strip(), "entry must not have padding"
    return line


def check_length(line):
    """Hold the gate cap: 1 to 120 characters, not only whitespace."""
    assert MIN_CHARS <= len(line) <= MAX_CHARS, len(line)
    assert line.strip(), "entry must not be only whitespace"
    return len(line)


def check_not_stock(line):
    """Reject the crowded clusters everyone else submits."""
    lowered = line.lower()
    for phrase in STOCK_PHRASES:
        assert phrase not in lowered, phrase
    return line


def check_punctuation(line):
    """A workplace notice ends flat, with a full stop."""
    assert line.endswith((".", '."')), line[-2:]
    return line


def check_subject(line):
    """The line must be about the AI coworker, plainly."""
    assert "AI" in line, line
    return line


def check_consequence(line):
    """The line must carry an object, a witness, or a consequence."""
    markers = ("fridge", "shelf", "full", "compromised", "cc's",
               "netted", "retired", "boat")
    lowered = line.lower()
    assert any(marker in lowered for marker in markers), line
    return line


def validate(line):
    """Run every entry check and return the line unchanged."""
    check_single_line(line)
    check_length(line)
    check_not_stock(line)
    check_punctuation(line)
    check_subject(line)
    check_consequence(line)
    return line


def output_path():
    """Resolve where entry.txt belongs for this run."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def write_entry(line):
    """Write the validated line with no trailing newline."""
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def main():
    line = validate(ENTRY)
    write_entry(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
