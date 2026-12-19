import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """Return a random id of 15 letters."""
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """A student."""

    name: str
    surname: str
    active: bool = True
    # init=False -> pas dans le constructeur
    login: str = field(init=False)
    id: str = field(init=False)

    def __post_init__(self):
        """Set login and id after init."""
        self.login = self.name[0] + self.surname
        self.id = generate_id()
