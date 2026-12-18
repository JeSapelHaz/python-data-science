def square(x: int | float) -> int | float:
    """Renvoie x au carre."""
    return x * x


def pow(x: int | float) -> int | float:
    """Renvoie x puissance x."""
    return x ** x


def outer(x: int | float, function) -> object:
    """Renvoie une fonction qui applique 'function' a chaque appel.

    Le resultat est garde en memoire entre les appels.
    """
    count = x

    def inner() -> float:
        """Applique la fonction sur la derniere valeur et la renvoie."""
        # nonlocal : on modifie la variable 'count' de outer
        nonlocal count
        count = function(count)
        return count

    return inner
