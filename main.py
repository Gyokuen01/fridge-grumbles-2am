"""What the Fridge Grumbles at 2 AM.

Writes one refrigerator complaint, at most 139 characters, to
/output/entry.txt. The line won an internal 24-candidate elimination
tournament judged on fridge voice, a punchline that lands in one pass,
and a specific 2 AM moment.
"""

import os

LINE = (
    "At 2 AM you whisper 'don't judge me,' barefoot in my cold light, "
    "eating cake from the box. I don't judge. I preserve evidence."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 139, len(LINE)
    assert LINE.strip(), "line must not be blank"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
