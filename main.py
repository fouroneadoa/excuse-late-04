#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — entry writer (stdlib only)."""
import os
import sys

ENTRY = (
    "My dentist found a tooth he swears isn't mine; "
    "three hygienists have been voting on whose it is since 8:04."
)


def validate(entry: str) -> None:
    """Gate: one line, 1-200 characters, not only white space."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 200:
        raise ValueError(f"entry is {len(entry)} characters, over the 200 cap")


def entry_byte_count(entry: str) -> int:
    """Tie-break is fewer bytes, so report the UTF-8 size."""
    return len(entry.encode("utf-8"))


def output_dir() -> str:
    """Grader sets MAKEFUN_OUTPUT_DIR; OUT_DIR is the fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main() -> int:
    validate(ENTRY)
    print(
        f"entry: {len(ENTRY)} chars / {entry_byte_count(ENTRY)} bytes",
        file=sys.stderr,
    )
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
