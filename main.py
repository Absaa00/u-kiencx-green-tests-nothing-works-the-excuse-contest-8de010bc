#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest - entry generator.

Deterministic and fully offline. Writes exactly one excuse line
(under 140 characters) to /output/entry.txt, or to $ENTRY_OUTPUT
when set (local testing only).
"""

import os

EXCUSE = (
    "All 487 tests passed because each one tested the mock - "
    "the production database was never invited, and the UI never showed up either."
)


def main():
    line = EXCUSE.strip()
    assert len(line) < 140, "entry line must stay under 140 characters"
    assert "\n" not in line, "entry must be a single line"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
