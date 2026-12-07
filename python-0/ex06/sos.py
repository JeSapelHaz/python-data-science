import sys


def encode_morse(text: str) -> str:
    """Return text encoded in Morse code.

    Raise an AssertionError if text is empty or contains a character
    that is neither alphanumeric nor a space.
    """
    NESTED_MORSE = {
        " ": "/ ",
        "A": ".- ",
        "B": "-... ", 
        "C": "-.-. ", 
        "D": "-.. ",
        "E": ". ", 
        "F": "..-. ", 
        "G": "--. ", 
        "H": ".... ",
        "I": ".. ", 
        "J": ".--- ", 
        "K": "-.- ", 
        "L": ".-.. ",
        "M": "-- ", 
        "N": "-. ", 
        "O": "--- ", 
        "P": ".--. ",
        "Q": "--.- ", 
        "R": ".-. ", 
        "S": "... ", 
        "T": "- ",
        "U": "..- ", 
        "V": "...- ", 
        "W": ".-- ", 
        "X": "-..- ",
        "Y": "-.-- ", 
        "Z": "--.. ",
        "0": "----- ", 
        "1": ".---- ", 
        "2": "..--- ", 
        "3": "...-- ",
        "4": "....- ", 
        "5": "..... ", 
        "6": "-.... ", 
        "7": "--... ",
        "8": "---.. ", 
        "9": "----. ",
    }
    text = text.upper()
    if text == "" or not all(c in NESTED_MORSE for c in text):
        raise AssertionError("the arguments are bad")
    return "".join(NESTED_MORSE[c] for c in text).rstrip()


def main():
    """Encode the single string given as argument into Morse code."""
    try:
        if len(sys.argv) != 2:
            raise AssertionError("the arguments are bad")
        print(encode_morse(sys.argv[1]))
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
