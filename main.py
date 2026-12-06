#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production - entry program.

Writes one original funny excuse for deleting the production database to
/output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).
The line is fixed and hand-written for this bounty.

The joke: the developer reports the migration as a total success, then
the punchline reframes it - every row went exactly where instructed,
and the instruction was /dev/null. The twist lands on the last two
words, the detail (migration, rows, /dev/null) is concrete developer
texture, and it dodges every stock angle in the field: no "I thought
prod was the replica", no "the backup was on the server I wiped",
no "I thought it was staging". At 97 characters it sits comfortably
inside the 140-character cap. The program validates the line against
the competition gate first: UTF-8 text, 1-140 characters, not only
whitespace, one single line.
"""

import os
import sys

LINE = (
    "The migration ran perfectly \u2014 every row moved exactly where "
    "I told it to. I told it to /dev/null."
)


def main():
    text = LINE
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 140:
        print(
            "gate failure: entry is %d characters, gate needs 1-140"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any((ord(ch) < 32 and ch != "\t") or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
