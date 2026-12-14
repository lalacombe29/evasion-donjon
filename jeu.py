"""Les règles du jeu, communes au joueur humain (jalon 1) et à l'agent (jalon 2)."""
import time

from personnage import Personnage
from guerrier import Guerrier
from monstre import BESTIAIRE, creer_monstre
from labyrinthe import Labyrinthe, MUR, POTION


def combat(heros: Personnage, monstre: Personnage) -> bool:
    """Combat automatique au tour par tour : le héros frappe, puis le monstre riposte
    s'il est encore vivant, jusqu'à ce que l'un des deux meure. On affiche chaque coup.
    Retourne True si le héros a gagné.
    Pour un Guerrier, affichez le calcul de l'armure, par exemple :
        Gobelin inflige 3 dégâts - 2 bloqués par l'armure = 1 PV perdus -> Conan (39/40 PV)
    (isinstance(heros, Guerrier) dit si le héros est un Guerrier ; get_armure() donne son armure)."""
    print(f"*** {heros} affronte {monstre} ! ***")
    while heros.est_vivant() and monstre.est_vivant():
        degats = heros.attaquer()
        monstre.subir_degats(degats)
        print(f"  {heros.get_nom()} inflige {degats} dégâts -> {monstre}")
        if monstre.est_vivant():
            degats = monstre.attaquer()
            heros.subir_degats(degats)
            if isinstance(heros, Guerrier):
                bloques = min(heros.get_armure(), degats)   # l'armure ne bloque pas plus que les dégâts
                perdus = degats - bloques
                print(f"  {monstre.get_nom()} inflige {degats} dégâts - {bloques} bloqués par l'armure = {perdus} PV perdus -> {heros}")
            else:
                print(f"  {monstre.get_nom()} inflige {degats} dégâts -> {heros}")
    return heros.est_vivant()

def entrer_case(heros: Personnage, labyrinthe: Labyrinthe, position: tuple[int, int]) -> bool:
    """Le héros veut entrer dans la case `position`. Applique les règles et retourne True
    s'il est entré dans la case :
    - mur : afficher « Aïe, un mur ! », il n'entre pas ;
    - monstre (symbole dans BESTIAIRE => créer le montre) : combat ; s'il gagne, la case est vidée et il entre ;
    - potion : il la boit, la case est vidée, il entre ;
    - sinon (couloir, sortie) : il entre."""
    l, c = position
    case = labyrinthe.get_case(l, c)
    if case == MUR:
        print("Aïe, un mur !")
        return False
    if case in BESTIAIRE:                       # G, K ou D
        monstre = creer_monstre(case)
        if combat(heros, monstre):
            labyrinthe.vider_case(l, c)
            return True
        return False
    if case == POTION:
        heros.boire_potion()
        labyrinthe.vider_case(l, c)
    return True
