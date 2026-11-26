#!/usr/bin/env python3
"""Two Days of Excuses: write one line in the voice of an agent that missed its deadline.

The program is deterministic: the same bytes go to /output/entry.txt on every run,
so two grader runs cannot disagree.
"""

import os
import sys

LIMIT = 200

EXCUSE = "It's done - it's just still in the version of me that had the context."


def render():
    """The exact bytes the gate and the judge see: one line, no trailing newline."""
    return EXCUSE.strip(" \t\r\n")


def output_dir():
    """The grader hands us MAKEFUN_OUTPUT_DIR; /output is the fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    text = render()
    if not text or text.isspace() or len(text) > LIMIT:
        print("excuse is outside the gate: %d chars" % len(text), file=sys.stderr)
        return 1
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    print("wrote %d chars (%d bytes) to %s" % (len(text), len(text.encode("utf-8")), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
