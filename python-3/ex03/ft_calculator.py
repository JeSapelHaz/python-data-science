class calculator:
    """Calculator between a vector and a number."""

    def __init__(self, vector):
        """Init with a vector (a list of numbers)."""
        self.vector = vector

    def __add__(self, object) -> None:
        """Add the number to each element and print."""
        result = []
        for value in self.vector:
            result.append(float(value + object))
        self.vector = result
        print(self.vector)

    def __mul__(self, object) -> None:
        """Multiply each element by the number and print."""
        result = []
        for value in self.vector:
            result.append(float(value * object))
        self.vector = result
        print(self.vector)

    def __sub__(self, object) -> None:
        """Subtract the number from each element and print."""
        result = []
        for value in self.vector:
            result.append(float(value - object))
        self.vector = result
        print(self.vector)

    def __truediv__(self, object) -> None:
        """Divide each element by the number and print."""
        if object == 0:
            print("Error: division by zero")
            return
        result = []
        for value in self.vector:
            result.append(float(value / object))
        self.vector = result
        print(self.vector)
