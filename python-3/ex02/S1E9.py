from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract class for a character."""

    def __init__(self, first_name, is_alive=True):
        """Init with a first name and if alive."""
        self.first_name = first_name
        self.is_alive = is_alive

    @abstractmethod
    def die(self):
        """Abstract method, the children must write it."""
        pass


class Stark(Character):
    """Representing the Stark family."""

    def __init__(self, first_name, is_alive=True):
        """Init a Stark with the Character init."""
        super().__init__(first_name, is_alive)

    def die(self):
        """Make the character die."""
        self.is_alive = False
