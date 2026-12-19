from callLimit import callLimit


@callLimit(3)
def f():
    """Test function f."""
    print("f()")


@callLimit(1)
def g():
    """Test function g."""
    print("g()")


def main():
    """Test callLimit."""
    for i in range(3):
        f()
        g()


if __name__ == "__main__":
    main()
