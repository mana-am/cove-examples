"""A first Python script: greet, count words and print a small table.

Run it with a name to greet someone else: python3 hello.py Cove
"""

import sys
from collections import Counter


def word_counts(text: str) -> Counter[str]:
    """Count how often each word appears, ignoring case and punctuation."""
    words = (word.strip(".,!?").lower() for word in text.split())
    return Counter(word for word in words if word)


def main(argv: list[str]) -> None:
    name = argv[1] if len(argv) > 1 else "Python on Cove"
    print(f"Hello from {name}!")
    text = "The cove is calm. The water is clear, and the code is calm too."
    for word, count in word_counts(text).most_common(5):
        print(f"{word:>6} {'#' * count}")


if __name__ == "__main__":
    main(sys.argv)
