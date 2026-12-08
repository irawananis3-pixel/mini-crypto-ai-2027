#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027 — make.fun mini entry.

Running this program writes exactly one bold prediction to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output): UTF-8 text,
one line, no trailing newline.
"""

import os

LINE = (
    "By December 2027, an autonomous AI agent will earn its first "
    "$1 million in on-chain fees and pay its own compute bill "
    "\u2014 no human ever touched its wallet."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
