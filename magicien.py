from personnage import Personnage


class Magicien(Personnage):
    """Lance une boule de feu (12 dégâts, coûte 5 de mana). Sans assez de mana : coup de bâton (2 dégâts)."""

    def __init__(self, nom: str, pv: int, mana: int) -> None:
        super().__init__(nom, pv) 
        self._mana: int = mana
        self._mana_max: int = mana

    def get_mana(self) -> int:
        return self._mana

    def attaquer(self) -> int:
        if self._mana < 5:
            return 2                #coup de bâton
        self._mana -= 5
        return 12                   #boule de feu

    def boire_potion(self) -> None:
        super().boire_potion()          #on gagne 15pv avec la potion
        self._mana = self._mana_max      #son mana remonte a son max 

    def __str__(self) -> str:
        return super().__str__() + f" [{self._mana} mana]"
