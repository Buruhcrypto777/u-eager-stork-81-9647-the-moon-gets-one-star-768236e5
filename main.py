"""Write a one-star review of the Moon to the entry file.

The review is a fixed string: a complaint about the Moon dragging the
ocean onto the beach twice a day (the tides) and then blaming gravity.
It is kept as a single constant so the output is identical on every run.
"""

import os

REVIEW = "★☆☆☆☆ Dragged the ocean onto my beach twice today and blamed gravity. Worst landlord in the solar system."
MAX_CHARS = 120


def check_review(text):
    stripped = text.strip()
    length = len(text)
    if not stripped or stripped != text:
        raise ValueError("review must be non-empty text without surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if length > MAX_CHARS:
        raise ValueError("review is over 120 characters")


def main():
    check_review(REVIEW)
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
