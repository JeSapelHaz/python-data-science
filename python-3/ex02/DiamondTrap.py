from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Un roi : enfant de Baratheon ET de Lannister."""

    def __init__(self, first_name, is_alive=True):
        """Constructeur : Baratheon est le premier parent, il gagne."""
        super().__init__(first_name, is_alive)

    def set_eyes(self, eyes):
        """Change la couleur des yeux."""
        self.eyes = eyes

    def get_eyes(self):
        """Renvoie la couleur des yeux."""
        return self.eyes

    def set_hairs(self, hairs):
        """Change la couleur des cheveux."""
        self.hairs = hairs

    def get_hairs(self):
        """Renvoie la couleur des cheveux."""
        return self.hairs
