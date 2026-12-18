from S1E9 import Character


class Baratheon(Character):
    """Representing the Baratheon family."""

    def __init__(self, first_name, is_alive=True):
        """Constructeur : un Baratheon a les yeux bruns et cheveux noirs."""
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"

    def die(self):
        """Le personnage meurt."""
        self.is_alive = False

    def __str__(self):
        """Texte affiche par print(objet)."""
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"

    def __repr__(self):
        """Texte affiche quand on montre l'objet (ex: dans une liste)."""
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"


class Lannister(Character):
    """Representing the Lannister family."""

    def __init__(self, first_name, is_alive=True):
        """Constructeur : un Lannister a les yeux bleus et cheveux clairs."""
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"

    def die(self):
        """Le personnage meurt."""
        self.is_alive = False

    def __str__(self):
        """Texte affiche par print(objet)."""
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"

    def __repr__(self):
        """Texte affiche quand on montre l'objet (ex: dans une liste)."""
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"

    @classmethod
    def create_lannister(cls, first_name, is_alive=True):
        """Cree et renvoie un nouveau Lannister (sans ecrire Lannister())."""
        return cls(first_name, is_alive)
