def ft_filter(function, iterable):
    """filter(function or None, iterable) --> filter object

Return an iterator yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true."""
    for item in iterable:
        if function is None:
            keep = bool(item)
        else:
            keep = bool(function(item))
        # yield item: gives one item, then waits for the next request
        if keep:
            yield item


def main():
    """Compare ft_filter with the expected results."""
    even = ft_filter(lambda x: x % 2 == 0, range(10))
    print(list(even))
    truthy = ft_filter(None, [0, 1, "", "a", None, [], [0]])
    print(list(truthy))


if __name__ == "__main__":
    main()
