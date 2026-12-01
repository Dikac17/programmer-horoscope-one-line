"""Funniest One-Line Programmer Horoscope.

Writes a single one-line horoscope for a programmer to
/output/entry.txt: one line, under 160 characters, no trailing newline.

Standard library only. Deterministic: no network, no randomness, no clock.
"""

import os

LINE = (
    "This week Saturn squares your sprint board: every ticket you close "
    "will reopen itself, wearing a different title."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
