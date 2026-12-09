#!/usr/bin/env python3
"""Write one Friday 5 PM hotfix commit message to /output/entry.txt.

The line: the Friday 5 PM deploy broke checkout, so it was reverted
and orders are flowing again.
"""

import os

ENTRY = "Revert Friday 5 PM deploy that broke checkout; orders flowing again"


MAX_CHARS = 100


def main() -> None:
    entry = ENTRY.strip()
    if not entry:
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-{MAX_CHARS}")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
