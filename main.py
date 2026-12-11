"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes one funny line about the moment a phone dies at 1% battery
to /output/entry.txt (gate: UTF-8 text, 1-140 characters).
"""

import os

LINE = (
    "At 1%, I don't buy coffee anymore — I rent the outlet, "
    "and the latte is just my security deposit."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
