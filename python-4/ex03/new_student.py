import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """Genere un id aleatoire de 15 lettres minuscules."""
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """Un etudiant : la dataclass cree __init__ et __repr__ toute seule."""

    name: str
    surname: str
    active: bool = True
    # init=False : on ne peut pas donner login ni id au constructeur
    login: str = field(init=False)
    id: str = field(init=False)

    def __post_init__(self):
        """Appelee juste apres __init__ : remplit login et id."""
        self.login = self.name[0] + self.surname
        self.id = generate_id()
