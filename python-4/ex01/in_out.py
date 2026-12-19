def square(x: int | float) -> int | float:
    """Return x squared."""
    return x * x


def pow(x: int | float) -> int | float:
    """Return x to the power x."""
    return x ** x


def outer(x: int | float, function) -> object:
    """Return a function that applies function to the last result."""
    count = x

    def inner() -> float:
        """Apply function and return the new value."""
        # nonlocal pour modifier count de outer
        nonlocal count
        count = function(count)
        return count

    return inner
