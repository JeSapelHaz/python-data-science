class calculator:
    """Calculatrice qui fait des operations entre un vecteur et un nombre."""

    def __init__(self, vector):
        """Constructeur : garde le vecteur (une liste de nombres)."""
        self.vector = vector

    def __add__(self, object) -> None:
        """Ajoute le nombre a chaque element puis affiche le resultat."""
        result = []
        for value in self.vector:
            result.append(float(value + object))
        self.vector = result
        print(self.vector)

    def __mul__(self, object) -> None:
        """Multiplie chaque element par le nombre puis affiche."""
        result = []
        for value in self.vector:
            result.append(float(value * object))
        self.vector = result
        print(self.vector)

    def __sub__(self, object) -> None:
        """Soustrait le nombre a chaque element puis affiche."""
        result = []
        for value in self.vector:
            result.append(float(value - object))
        self.vector = result
        print(self.vector)

    def __truediv__(self, object) -> None:
        """Divise chaque element par le nombre puis affiche."""
        if object == 0:
            print("Error: division by zero")
            return
        result = []
        for value in self.vector:
            result.append(float(value / object))
        self.vector = result
        print(self.vector)
