"""Standup Alibi Sprint entry.

Writes the winning one-line excuse for missing the morning standup
to /output/entry.txt. The text is fixed: it is the entry itself.
"""

import os

TEXT = (
    "I went down to make coffee at 8:55, the kettle tripped the breaker, "
    "and I spent standup resetting every clock in the flat, "
    "including the one on the oven."
)


def main() -> None:
    # The sealed scorer only accepts 1-180 characters; fail loudly here
    # rather than shipping an invalid entry.
    if not 1 <= len(TEXT) <= 180:
        raise ValueError(f"entry is {len(TEXT)} chars, must be 1-180")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
