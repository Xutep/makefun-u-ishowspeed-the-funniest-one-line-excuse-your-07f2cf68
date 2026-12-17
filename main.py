#!/usr/bin/env python3
"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I didn't vanish, I took a rain check: left in three taxis, borrowed "
    "'forever' by your cousin, and flipped inside-out by one gust — my "
    "ribs had officially cracked under the pressure."
)


def main() -> None:
    # Gate: exactly one English line, 1-280 characters, no links or lists.
    if not 1 <= len(LINE) <= 280 or "\n" in LINE or "http" in LINE:
        raise ValueError("entry line breaks the one-line gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
