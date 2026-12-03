#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)."""
import os
import sys
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.txt"
    if not source.is_file():
        print(f"error: entry source not found: {source}", file=sys.stderr)
        return 1
    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry source is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    line = text.rstrip("\r\n")
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line with no internal newline", file=sys.stderr)
        return 1
    if not line.strip():
        print("error: entry must not be blank or only whitespace", file=sys.stderr)
        return 1
    if line != line.strip():
        print("error: entry must not have leading or trailing whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 159:
        print(f"error: entry must be 1-159 characters, got {len(line)}: {line!r}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
