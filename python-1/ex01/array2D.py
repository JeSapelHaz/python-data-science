def slice_me(family: list, start: int, end: int) -> list:
    """Print the shape of the 2D list family, then return the rows
    from start to end (family[start:end]) and print the new shape.

    Print an error and return an empty list if the arguments are bad.
    """
    try:
        if type(family) is not list or len(family) == 0:
            raise AssertionError("family must be a non-empty list")
        if type(start) is not int or type(end) is not int:
            raise AssertionError("start and end must be integers")
        for row in family:
            if type(row) is not list:
                raise AssertionError("family must be a list of lists")
            if len(row) != len(family[0]):
                raise AssertionError("all rows must have the same size")

        nb_columns = len(family[0])
        print(f"My shape is : {(len(family), nb_columns)}")

        new_family = family[start:end]
        print(f"My new shape is : {(len(new_family), nb_columns)}")
        return new_family
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return []


def main():
    """Small test of slice_me."""
    family = [[1.80, 78.4], [2.15, 102.7], [2.10, 98.5], [1.88, 75.2]]
    print(slice_me(family, 0, 3))


if __name__ == "__main__":
    main()
