#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse — entry program.

Writes the vacuum's excuse for missing a spot to entry.txt
in MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = "I marked that corner clean after 0 passes because my own map told me the dust there was decorative."


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
    # not only white space, a single line.
    assert 1 <= len(ENTRY) <= 120, "entry outside 1-120 chars"
    assert ENTRY.strip(), "entry is only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
