#!/usr/bin/env python3
"""Write one funny alarm-clock excuse to /output/entry.txt."""

import os

LINE = (
    "I rang at 7:00, you snoozed me nine times, buried me under a pillow, "
    "then told your boss I 'never went off' \u2014 I'm an alarm clock, not your alibi."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
