#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes a single one-line complaint, in a pet cat's voice, to
/output/entry.txt. Deterministic: the same line on every run.
"""

import os

LINE = (
    "My human bought a litter box that cleans itself, "
    "so now a machine critiques my work before I've even left the room."
)


def main() -> None:
    # The gate requires 1-140 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
