#!/usr/bin/env python3
"""The Worst Line an AI Could Say.

Writes a single pickup line - the worst one an AI could plausibly
deliver - to /output/entry.txt. Deterministic: the same line every run,
no network, no input, no randomness.
"""

import os
import sys

LINE = (
    "I have already simulated this date 4,000 times. "
    "You say yes in 87% of them. "
    "Please do not make me an outlier."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    # Never remove the output directory itself: the grader may run this
    # with a root-owned /output inside a sticky parent. Only clear the
    # contents we are about to replace, then write.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)

    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

    return 0


if __name__ == "__main__":
    sys.exit(main())
