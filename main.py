#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Writes the tree's single complaint (at most 200 characters) to
/output/entry.txt, or ./entry.txt when /output does not exist.
Standard library only, no network.
"""

import os

LINE = (
    "I held your crooked star since December 1st, got climbed by the cat, "
    "and nobody refilled my water bowl — but Santa gets milk and cookies for one night's work?"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {out_path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
