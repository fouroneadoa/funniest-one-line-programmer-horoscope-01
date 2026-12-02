#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes a single one-line programmer horoscope to entry.txt.

The line was chosen from four drafts by internal duelling (both orders):
  A (148 chars) — Friday-release confession punch.
  C (155 chars) — lucky commit reverted by the Monday intern.
  D (159 chars) — universe grants a merge, a meeting, a Wi-Fi-killing deploy.
  E (156 chars) — 4 p.m. code review; a 'nit:' reviewer; one comment deletes
      the function you spent 6 hours defending.  WINNER 3-0.

Why E wins: three concrete anchors (4 p.m. / 'nit:' / 6 hours), three beats,
a two-layer taboo punch in the final clause (the review does not judge your
work, it deletes it), explicit horoscope framing, and zero stock star-sign
or stock bug-joke phrasing. First read lands the whole joke.
"""

import os
import sys

MAX_CHARS = 160

ENTRY = (
    "Your horoscope warns of a 4 p.m. code review, "
    "a reviewer who only writes 'nit:', "
    "and a single comment that deletes the function "
    "you spent 6 hours defending."
)


def main() -> int:
    # Gate: the bounty caps the line at under 160 characters, and the entry
    # must be plain ASCII so every glyph renders identically on the grader.
    if not ENTRY.isascii():
        print("FAIL: entry contains non-ASCII characters", file=sys.stderr)
        return 1
    if len(ENTRY) < 1 or len(ENTRY) >= MAX_CHARS:
        print(
            "FAIL: entry is %d characters, must be 1-%d"
            % (len(ENTRY), MAX_CHARS - 1),
            file=sys.stderr,
        )
        return 1

    # The grader sets MAKEFUN_OUTPUT_DIR; fall back to OUT_DIR only
    # when MAKEFUN_OUTPUT_DIR is not set. Never write elsewhere.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        print(
            "FAIL: neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set",
            file=sys.stderr,
        )
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the one line.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
