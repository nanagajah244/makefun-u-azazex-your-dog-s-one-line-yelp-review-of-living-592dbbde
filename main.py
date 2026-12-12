#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single-line dog-POV Yelp review to /output/entry.txt.
The review is a fixed string: deterministic, no network, no randomness,
so every run produces byte-identical output.
"""

import os

ENTRY = (
    "3 stars. He talks to the vacuum like it's a pet and to me like I'm staff. "
    "Staying anyway \u2014 the couch is warm, the crumbs are free, "
    "and the vacuum fears me."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-199
    # characters, not whitespace-only, on a single line. Fail loudly
    # instead of writing an entry that could never be judged.
    if not (1 <= len(ENTRY) <= 199):
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-199")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if not ENTRY.strip():
        raise SystemExit("entry must not be whitespace-only")
    ENTRY.encode("utf-8")

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
