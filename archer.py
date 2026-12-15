import random

from personnage import Personnage


class Archer(Personnage):
    """Tire des flèches (10 dégâts si le tir réussit). Sans flèche : coup de dague (2 dégâts)."""

    def __init__(self, nom: str, pv: int, dexterite: float, fleches: int) -> None:
        super().__init__(nom, pv) 
        self._dexterite: float = dexterite
        self._fleches: int = fleches

    def get_fleches(self) -> int:
        return self._fleches

    def attaquer(self) -> int:
        if self._fleches == 0:
            return 2
        self._fleches -= 1
        if random.random() < self._dexterite:   #donne un nombre au hasard entre 0 et 1 et si plus petit que la dextérité, le tir touche et fait 10 de degats, sinon le tir rate et ne fait rien
            return 10
        return 0

    def __str__(self) -> str:
        return super().__str__() + f" [{self._fleches} flèches]"
