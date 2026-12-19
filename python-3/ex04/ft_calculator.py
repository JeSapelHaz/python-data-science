class calculator:
    """Calculator between two vectors."""

    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        """Print the dot product of V1 and V2."""
        total = 0
        for i in range(len(V1)):
            total = total + V1[i] * V2[i]
        print(f"Dot product is: {total}")

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
        """Print the sum of V1 and V2."""
        result = []
        for i in range(len(V1)):
            result.append(float(V1[i] + V2[i]))
        print(f"Add Vector is : {result}")

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        """Print V1 minus V2."""
        result = []
        for i in range(len(V1)):
            result.append(float(V1[i] - V2[i]))
        print(f"Sous Vector is: {result}")
