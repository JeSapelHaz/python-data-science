from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """A king, child of Baratheon and Lannister."""

    def __init__(self, first_name, is_alive=True):
        """Init a King (Baratheon is the first parent)."""
        super().__init__(first_name, is_alive)

    def set_eyes(self, eyes):
        """Set the eyes color."""
        self.eyes = eyes

    def get_eyes(self):
        """Get the eyes color."""
        return self.eyes

    def set_hairs(self, hairs):
        """Set the hairs color."""
        self.hairs = hairs

    def get_hairs(self):
        """Get the hairs color."""
        return self.hairs
