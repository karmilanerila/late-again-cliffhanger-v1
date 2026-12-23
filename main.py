#!/usr/bin/env python3
"""Write the late-again excuse to /output/entry.txt."""

import os

LINE = (
    "I was in the parking lot on time, but my podcast ended on a "
    "cliffhanger and stole twelve minutes."
)


def main() -> None:
    # Gate check: one line, 1-160 characters, never blank.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
