#!/usr/bin/env python3
"""Write the one-line entry: a phone battery at 3% judging its owner."""

import os
from pathlib import Path

LINE = "I'm at 3% because 'just one video' meant 47 minutes of a stranger pressure-washing his driveway, and you call that relaxing."


def main() -> None:
    words = LINE.split()
    assert 1 <= len(words) <= 25, f"line must be 1-25 words, got {len(words)}"
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 characters, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    raw = entry_path.read_bytes()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    assert text.endswith("\n") and not text.endswith("\n\n"), "must end with exactly one newline"
    line = text[:-1]
    assert line == LINE and line.strip(), "entry must match and not be blank"
    assert len(line.split()) <= 25
    print(f"OK {len(line.split())} words, {len(line)} chars: {line}")


if __name__ == "__main__":
    main()
