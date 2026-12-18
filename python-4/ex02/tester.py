from callLimit import callLimit


@callLimit(3)
def f():
    """Fonction de test f."""
    print("f()")


@callLimit(1)
def g():
    """Fonction de test g."""
    print("g()")


def main():
    """Teste le decorateur callLimit."""
    for i in range(3):
        f()
        g()


if __name__ == "__main__":
    main()
