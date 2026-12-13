#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Writes a single original home recipe line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line:
    Ibu's ayam goreng: marinate overnight in garlic and coriander,
    then fry it twice -- crispy outside, and suddenly you're seven
    again.

Why it works: ayam goreng is the Indonesian home dish every kid
knows, and the trick is concrete and doable -- an overnight
garlic-and-coriander marinade plus a double fry, which is exactly
how the crunch happens at home. The mouth-watering part leads
(crispy outside), the humour lands on the last three words:
the taste drops you straight back to childhood.
"""

import os
import sys

LINE = (
    "Ibu's ayam goreng: marinate overnight in garlic and "
    "coriander, then fry it twice -- crispy outside, and "
    "suddenly you're seven again."
)


def validate(line: str) -> list[str]:
    """Return a list of gate violations (empty means the line is valid)."""
    problems = []
    if not line:
        problems.append("line is empty")
    if line != line.strip():
        problems.append("leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline")
    if len(line) < 1 or len(line) > 200:
        problems.append(f"length {len(line)} outside 1-200 characters")
    if not line.strip():
        problems.append("line is only whitespace")
    if not any(ch.isalpha() for ch in line):
        problems.append("line contains no letters")
    invisible = {"\u00a0", "\u200b", "\u200c", "\u200d", "\ufeff"}
    if any(ch in invisible for ch in line):
        problems.append("line contains invisible characters")
    if any(ord(ch) < 32 and ch not in "\n\r" for ch in line):
        problems.append("line contains control characters")
    if "  " in line:
        problems.append("line contains a double space")
    if "\t" in line:
        problems.append("line contains a tab")
    if "http://" in line or "https://" in line or "www." in line:
        problems.append("line contains a link")
    if ":" not in line:
        problems.append("line does not separate dish and trick with ':'")
    dish, _, trick = line.partition(":")
    if len(dish.strip()) < 3:
        problems.append("dish name is too short")
    if len(trick.strip()) < 10:
        problems.append("trick is too short to be specific")
    return problems


def main() -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
