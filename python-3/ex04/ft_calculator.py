class calculator:
    """Calculatrice qui fait des operations entre deux vecteurs."""

    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        """Affiche le produit scalaire : somme des V1[i] * V2[i]."""
        total = 0
        for i in range(len(V1)):
            total = total + V1[i] * V2[i]
        print(f"Dot product is: {total}")

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
        """Affiche l'addition des deux vecteurs, case par case."""
        result = []
        for i in range(len(V1)):
            result.append(float(V1[i] + V2[i]))
        print(f"Add Vector is : {result}")

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        """Affiche la soustraction des deux vecteurs, case par case."""
        result = []
        for i in range(len(V1)):
            result.append(float(V1[i] - V2[i]))
        print(f"Sous Vector is: {result}")
