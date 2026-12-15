import sys


def main():
    """Print the words of the string S that are longer than the integer N."""
    try:
        if len(sys.argv) != 3:
            raise AssertionError("the arguments are bad")
        text = sys.argv[1]
        if not all(c.isalnum() or c == " " for c in text):
            raise AssertionError("the arguments are bad")
        try:
            n = int(sys.argv[2])
        except ValueError:
            raise AssertionError("the arguments are bad")
        words = filter(lambda word: len(word) > n, text.split())
        print([word for word in words])
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
