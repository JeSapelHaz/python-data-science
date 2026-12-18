def callLimit(limit: int):
    """Decorateur : la fonction ne peut etre appelee que 'limit' fois."""
    count = 0

    def callLimiter(function):
        """Recoit la fonction a proteger."""

        def limit_function(*args: any, **kwds: any):
            """Appelle la fonction si la limite n'est pas atteinte."""
            nonlocal count
            if count < limit:
                count = count + 1
                return function(*args, **kwds)
            print(f"Error: {function} called too many times")

        return limit_function

    return callLimiter
