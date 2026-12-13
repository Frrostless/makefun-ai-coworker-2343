#!/usr/bin/env python3
"""AI coworker one-liner, version 5 (final).

Writes exactly one line about working with an AI coworker to
entry.txt in the output directory ($MAKEFUN_OUTPUT_DIR, default
/output). The gate allows 1 to 120 characters of UTF-8 text.

The final pick is the system-artifact angle: the AI's calendar
still treats the retired CFO as a current colleague and books a
1:1, and the absent man answers for himself, from his boat, in
two words. Witness, verbatim quote, and consequence in 82
characters, clear of the crowded prompt/promotion/never-sleeps
clusters in a very large field.

"Still" does the quiet work: this is not the first invite the
retired man has declined, and retirement has not updated the
system. The boat is the contrast object, the reply is the
witness speaking verbatim, and the calendar invite is the
artifact that refuses to learn. Nothing is explained, so the
punchline arrives at full speed.
"""

import os
import sys

ENTRY = 'The AI scheduled a 1:1 with our retired CFO, who replied from his boat: "Still no."'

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
