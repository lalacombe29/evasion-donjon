"""JALON 2 : un nœud de l'arbre des chemins (même idée que les nœuds d'arbre du TD9-10,
mais avec une LISTE d'enfants au lieu d'un fils gauche et d'un fils droit)."""


class Noeud:
    """Une case du labyrinthe, son parent (la case d'où l'on vient) et ses enfants
    (les cases où l'on peut aller ensuite). La racine est le départ : son parent vaut None."""

    def __init__(self, position: tuple[int, int], parent: "Noeud | None" = None) -> None:       #Noeud ou None entre guillemets pour dire que c'est un type qui n'existe pas encore (on est en train de le définir). Sinon, Python ne comprend pas ce qu'est Noeud.
        self._position: tuple[int, int] = position
        self._parent: Noeud | None = parent
        self._enfants: list[Noeud] = []

    def get_position(self) -> tuple[int, int]:   #savoir quelle case regarder
        return self._position

    def get_parent(self) -> "Noeud | None":
        return self._parent

    def get_enfants(self) -> list["Noeud"]:         #Les enfants d'un nœud sont les cases où l'on peut aller ensuite.
        return self._enfants

    def ajouter_enfant(self, enfant: "Noeud") -> None:
        self._enfants.append(enfant)

    def profondeur(self) -> int:
        """Nombre de pas depuis la racine : 0 pour la racine, sinon 1 + la profondeur du parent (récursif !)."""
        if self._parent is None:          # pas de parent : c'est la racine
            return 0
        return 1 + self._parent.profondeur()
