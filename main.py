#!/usr/bin/env python3
"""The Router's Alibi -- a make.fun program/v1 entry.

The program writes one comedic line, spoken in the voice of a WiFi
router explaining why it dropped the connection at exactly the wrong
moment, to /output/entry.txt.

The line is a fixed string, so the output is fully deterministic: two
runs produce byte-identical files. The program uses no network, no
clock and no randomness.
"""

import os
import sys

LINE = "I didn't lose the signal, I hid it. You ignored my blinking red light for weeks, so I took your big call hostage until you noticed me."

MAX_CHARS = 140

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_line(line):
    """Refuse to write a line that would fail the competition gate."""
    if not line or line.isspace():
        raise ValueError("entry line must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    line.encode("utf-8")


def main():
    check_line(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print("wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
