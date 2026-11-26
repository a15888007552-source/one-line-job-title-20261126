"""Weirdest Job Title: Blind Judge Showdown.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line must stay within the bounty's 60-character limit.
"""

from pathlib import Path
import os

LINE = "Senior Vice President of Apologising to the Printer"


def entry_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_line(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


def main() -> None:
    # Second revision: kept the title to one deadpan twist (apologising to the printer) on an otherwise straight corporate title, and nothing else.
    write_line(entry_path())


if __name__ == "__main__":
    main()
