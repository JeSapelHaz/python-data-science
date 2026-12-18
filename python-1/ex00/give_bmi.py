def is_number(value) -> bool:
    """Return True if value is an int or a float (but not a bool)."""
    return type(value) is int or type(value) is float


def give_bmi(height: list[int | float],
             weight: list[int | float]) -> list[int | float]:
    """Return the list of BMI values computed from height and weight.

    BMI = weight / (height * height)
    Print an error and return an empty list if the arguments are bad.
    """
    try:
        if type(height) is not list or type(weight) is not list:
            raise AssertionError("height and weight must be lists")
        if len(height) != len(weight):
            raise AssertionError("height and weight must have the same size")
        bmi = []
        for i in range(len(height)):
            h = height[i]
            w = weight[i]
            if not is_number(h) or not is_number(w):
                raise AssertionError("values must be int or float")
            if h <= 0 or w <= 0:
                raise AssertionError("values must be greater than 0")
            bmi.append(w / (h * h))
        return bmi
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return []


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Return a list of booleans: True if the BMI is above the limit.

    Print an error and return an empty list if the arguments are bad.
    """
    try:
        if type(bmi) is not list:
            raise AssertionError("bmi must be a list")
        if not is_number(limit):
            raise AssertionError("limit must be an int or a float")
        result = []
        for value in bmi:
            if not is_number(value):
                raise AssertionError("values must be int or float")
            result.append(value > limit)
        return result
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return []


def main():
    """Small test of give_bmi and apply_limit."""
    bmi = give_bmi([2.71, 1.15], [165.3, 38.4])
    print(bmi, type(bmi))
    print(apply_limit(bmi, 26))


if __name__ == "__main__":
    main()
