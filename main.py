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


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
