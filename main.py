"""Self-Incriminating Bug Lines: The Long Comedy Jam entry.

Writes exactly one bug-report subject line to /output/entry.txt. The
reporter is plainly the culprit: they deleted the file themselves,
emptied the Trash, and even held a farewell ceremony for it, yet the
line still files the failed recovery as the app's bug. The turn lands
on the last few words, and the whole line reads in one breath.
"""

from pathlib import Path

# One line, well inside the gate's 1-200 character window.
SUBJECT_LINE = (
    "Bug: recovery failed on the file I deleted, emptied from Trash, "
    "and held a small farewell ceremony for"
)

OUTPUT_PATH = Path("/output/entry.txt")


def check_line(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("subject line must be a single line")
    return line


def main() -> None:
    line = check_line(SUBJECT_LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
