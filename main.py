"""Funniest doomsday prediction for make.fun.

Writes one line to /output/entry.txt: the day the world ends,
followed by a short funny reason. The line must name a concrete
date and a reason for the end, so the entry passes the bounty
gate (UTF-8 text, 1 to 200 characters, not only white space).

Standard library only, no network, deterministic: the same line
every run, so the two grading runs agree.
"""

import os
import re
import sys

# The entry: one doomsday prediction, a single line.
# The date fits the joke: April Fools' Day is the day the universe
# admits the whole thing was a prank.
PREDICTION = "April 1, 2029: the universe confesses the last 13.8 billion years were an April Fools' prank and pulls the plug."

OUTPUT_PATH = "/output/entry.txt"

MIN_LENGTH = 1
MAX_LENGTH = 200

# A concrete date (month name, day, year) must lead the line.
DATE_PATTERN = re.compile(
    r"^(January|February|March|April|May|June|July|August|September|"
    r"October|November|December) \d{1,2}, \d{4}: "
)


def validate_line(line):
    """Check the entry is one valid doomsday prediction line."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, not multiple lines")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry is %d characters long, but a one-line entry must be "
            "between %d and %d characters"
            % (len(line), MIN_LENGTH, MAX_LENGTH)
        )
    if not DATE_PATTERN.match(line):
        raise ValueError("entry must start with a concrete date and a reason")
    reason = line.split(": ", 1)[1]
    if len(reason) < 10:
        raise ValueError("entry must include a short funny reason")


def main():
    """Validate the prediction and write it to the output file."""
    validate_line(PREDICTION)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")
    print("wrote %d characters to %s" % (len(PREDICTION), OUTPUT_PATH))


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        sys.exit(1)
