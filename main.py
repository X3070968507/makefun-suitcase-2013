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


def render() -> str:
    """The exact file content: the validated line plus one newline."""
    return validate(LINE) + "\n"


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    content = render()
    # Write beside the target, then replace, so a reader never sees a
    # half-written entry; read back to confirm the bytes on disk.
    tmp = OUTPUT.with_suffix(".tmp")
    tmp.write_text(content, encoding="utf-8", newline="\n")
    tmp.replace(OUTPUT)
    if OUTPUT.read_text(encoding="utf-8") != content:
        raise OSError("entry.txt did not round-trip after writing")


if __name__ == "__main__":
    main()
