def callLimit(limit: int):
    """Decorator: the function can be called limit times."""
    count = 0

    def callLimiter(function):
        """Take the function to limit."""

        def limit_function(*args: any, **kwds: any):
            """Call the function if the limit is not reached."""
            nonlocal count
            if count < limit:
                count = count + 1
                return function(*args, **kwds)
            print(f"Error: {function} called too many times")

        return limit_function

    return callLimiter
