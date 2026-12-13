import sys


def filter_words(text: str, n: int) -> list:
    """Return the words of text whose length is greater than n."""
    # lambda argument: expression
    longer_than = lambda word: len(word) > n  # noqa: E731
    words = text.split(" ")
    # [what to keep for item in iterable if condition]
    result = [
        word
        for word in words
        if longer_than(word)
    ]
    return result


def get_number(value: str) -> int:
    """Convert value to an integer, or raise an AssertionError."""
    try:
        return int(value)
    except ValueError:
        raise AssertionError("the arguments are bad")


def main():
    """Parse arguments (a string and an integer) and print the words."""
    try:
        if len(sys.argv) != 3:
            raise AssertionError("the arguments are bad")
        text = sys.argv[1]
        n = get_number(sys.argv[2])
        print(filter_words(text, n))
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
