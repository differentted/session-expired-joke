"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (1-199 characters) to /output/entry.txt:
the "your session has expired, please log in again" notice,
rewritten to be as funny and as painful as possible.
"""

import os

LINE = (
    "Your session has expired. It outlived your motivation, your free "
    "trial, and your last relationship - log in again and start over, "
    "like everything else in your life."
)


def main() -> None:
    # Gate: the entry must be exactly one line of 1-199 characters.
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, must be 1-199"
    assert "\n" not in text, "must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
