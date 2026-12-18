from abc import ABC, abstractmethod


class Character(ABC):
    """Classe abstraite qui represente un personnage."""

    def __init__(self, first_name, is_alive=True):
        """Constructeur : prend un prenom et un etat (vivant ou non)."""
        self.first_name = first_name
        self.is_alive = is_alive

    @abstractmethod
    def die(self):
        """Methode abstraite : chaque enfant doit l'ecrire."""
        pass


class Stark(Character):
    """Classe qui represente un membre de la famille Stark."""

    def __init__(self, first_name, is_alive=True):
        """Constructeur de Stark : appelle celui de Character."""
        super().__init__(first_name, is_alive)

    def die(self):
        """Le personnage meurt."""
        self.is_alive = False
