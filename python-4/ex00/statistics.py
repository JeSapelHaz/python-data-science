def get_mean(numbers):
    """Return the mean."""
    total = 0
    for n in numbers:
        total = total + n
    return total / len(numbers)


def get_median(numbers):
    """Return the median (middle of the sorted list)."""
    data = sorted(numbers)
    size = len(data)
    middle = size // 2
    if size % 2 == 1:
        return data[middle]
    return (data[middle - 1] + data[middle]) / 2


def get_quartile(numbers):
    """Return the quartiles (25% and 75%)."""
    data = sorted(numbers)
    size = len(data)
    q1 = data[size // 4]
    q3 = data[(size * 3) // 4]
    return [float(q1), float(q3)]


def get_var(numbers):
    """Return the variance."""
    mean = get_mean(numbers)
    total = 0
    for n in numbers:
        total = total + (n - mean) ** 2
    return total / len(numbers)


def get_std(numbers):
    """Return the standard deviation."""
    return get_var(numbers) ** 0.5


def ft_statistics(*args: any, **kwargs: any) -> None:
    """Print the statistics asked in kwargs."""
    numbers = list(args)

    for key in kwargs:
        action = kwargs[key]

        # pas de nombres -> ERROR
        if len(numbers) == 0:
            print("ERROR")
        elif action == "mean":
            print(f"mean : {get_mean(numbers)}")
        elif action == "median":
            print(f"median : {get_median(numbers)}")
        elif action == "quartile":
            print(f"quartile : {get_quartile(numbers)}")
        elif action == "std":
            print(f"std : {get_std(numbers)}")
        elif action == "var":
            print(f"var : {get_var(numbers)}")
