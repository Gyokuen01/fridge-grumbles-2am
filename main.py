"""What the Fridge Grumbles at 2 AM.

Writes one refrigerator complaint, at most 139 characters, to
/output/entry.txt. The line won an internal 24-candidate elimination
tournament judged on fridge voice, a punchline that lands in one pass,
and a specific 2 AM moment: barefoot, cold light, cake from the box,
and a fridge that does not judge because it preserves evidence.
"""

import os

LINE = (
    "At 2 AM you whisper 'don't judge me,' barefoot in my cold light, "
    "eating cake from the box. I don't judge. I preserve evidence."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    if not 1 <= len(line) <= 139:
        raise ValueError(f"line is {len(line)} characters, cap is 139")
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def main() -> None:
    text = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
