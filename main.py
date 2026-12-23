"""One line spoken by a suitcase right after the trip.

Writes the line to /output/entry.txt as UTF-8, exactly one line.
Standard library only.
"""

from pathlib import Path

LINE = (
    "You sat on me to zip in three fridge magnets and a snow globe, "
    "then left me unopened by the door like I was the souvenir."
)

OUTPUT = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Enforce the brief: exactly one line, 1-160 characters, no padding."""
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    return line


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(validate(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
