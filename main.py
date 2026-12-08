#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence (1-240 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Python 3 standard library only. No network. Deterministic: the same
sentence is written on every run.
"""

import os
import sys

# The selected sentence: gate each day's new badge behind a same-day
# check-in, so the check-in becomes the ticket every mint requires and
# a missed day costs that day's badge for good. One mechanism, one
# reading, tied to both loops the competition measures: daily
# check-ins (to qualify) and badge mints (daily-only, so mint today
# or lose it).
ENTRY = (
    "Open each day's new badge only to holders who checked in that day, "
    "so the check-in becomes the ticket to mint and missing a day means "
    "missing that badge for good."
)

MAX_CHARS = 240


def main() -> int:
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(ENTRY), MAX_CHARS)
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    # The task is ONE sentence: exactly one sentence-ending period,
    # no second sentence hiding after it.
    if ENTRY.count(".") != 1 or not ENTRY.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence")

    out_target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    out_path = (
        out_target
        if out_target.endswith(".txt")
        else os.path.join(out_target, "entry.txt")
    )
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")

    # Verify the gate on what was actually written: 1-240 characters,
    # not only whitespace, and byte-identical to the selected sentence.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY + "\n":
        raise ValueError("written entry does not match the selected sentence")
    if not 1 <= len(written.rstrip("\n")) <= MAX_CHARS:
        raise ValueError("written entry fails the 1-240 character gate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
