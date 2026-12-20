"""Write the deterministic alarm-clock entry using only the standard library."""

import os
from pathlib import Path


MAX_CHARS = 139
LINE = "Five snoozes. You put me across the room so you'd have to get up. Now I'm the little spoon."


def validate_line(line: str) -> None:
    """Reject blank, multiline, or over-limit entries before any output is written."""
    if not line.strip():
        raise ValueError("Entry must contain non-whitespace text.")
    if line.splitlines() != [line]:
        raise ValueError("Entry must be exactly one line without line separators.")
    if len(line) > MAX_CHARS:
        raise ValueError(f"Entry must be at most {MAX_CHARS} characters.")


def main() -> None:
    validate_line(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
