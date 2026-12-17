#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes a single line (1-140 UTF-8 characters, not whitespace-only)
to /output/entry.txt.
"""

from pathlib import Path

LINE = "'Just wing the toast — sincerity beats preparation,' my brother said. I called the bride by her ex's name. Twice."

OUTPUT = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Fail closed unless line is exactly one non-blank line of 1-140 chars."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must not contain control characters")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not line.strip():
        raise ValueError("entry must not be whitespace-only")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    # Ensure the line is encodable as UTF-8 before writing anything.
    line.encode("utf-8")
    return line


def main() -> None:
    line = validate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
