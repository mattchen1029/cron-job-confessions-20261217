"""Cron Job Confessions: A 140-Character One-Line Excuse.

Writes one excuse (<=140 chars) to /output/entry.txt. The joke turns on
reading the five cron asterisks as a five-star review.
"""

import os

LINE = (
    "In my defense, '* * * * *' looked like a five-star review, "
    "so I performed every minute. Encore?"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
