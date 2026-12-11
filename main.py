#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest restart popup line (at most 199
characters) to <MAKEFUN_OUTPUT_DIR>/entry.txt, defaulting to
/output/entry.txt when the variable is unset.
"""

import os

LINE = (
    "Restart required. Your 40 unsaved tabs, the 3-hour report, and the "
    "password you never wrote down die in 10 minutes. "
    "Don't worry - the update will survive."
)


def main():
    # The gate refuses anything over 199 characters or blank, so fail
    # loudly here instead of shipping an entry the judge never sees.
    if not LINE.strip() or len(LINE) > 199:
        raise ValueError("popup line must be 1-199 characters, got %d" % len(LINE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("Wrote %d characters to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
