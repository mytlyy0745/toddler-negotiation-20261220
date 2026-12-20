"""Toddler's One-Line Negotiation — judged-artifact text entry.

Writes a single funny line a toddler says while negotiating with a
parent over bedtime: simple words, toddler logic, and a
can't-count-yet loophole that lands on the first read.
"""

import os

ENTRY_TEXT = (
    "You said five more minutes, but I don't know counting yet, "
    "so I still have all five, okay?"
)


def main() -> None:
    text = ENTRY_TEXT.strip()
    assert text, "entry text must be non-empty"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert len(text) + 1 <= 118, "entry plus trailing newline must fit in 118 characters"

    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")


if __name__ == "__main__":
    main()
