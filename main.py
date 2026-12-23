#!/usr/bin/env python3
"""Write the late-again excuse to entry.txt.

The bounty gate is strict and simple, so this script mirrors it exactly:
the entry must be a single non-blank line of 1-160 characters, written
verbatim (no trailing newline) to ``entry.txt`` inside
``$MAKEFUN_OUTPUT_DIR`` when that directory exists, otherwise ``/output``,
falling back to the current directory for local runs. Keeping the gate
check in code means a future edit that breaks the one-line rule fails
loudly here instead of silently producing an invalid entry.
"""

import os

LINE = (
    "I was in the parking lot on time, but my podcast ended on a "
    "cliffhanger and stole twelve minutes."
)


def main() -> None:
    # Gate check (mirrors the bounty rules): exactly one line,
    # 1-160 characters, never blank or whitespace-only.
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip(), "entry must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
