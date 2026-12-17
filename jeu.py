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
            if isinstance(heros, Guerrier):                 #Le isinstance sert donc de garde : on n'appelle get_armure() que si le héros est vraiment un Guerrier. Les autres héros passent dans le else, avec l'affichage simple.
                bloques = min(heros.get_armure(), degats)   # l'armure ne bloque pas plus que les dégâts (elle prend le min)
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
    case = labyrinthe.get_case(l, c)        #on déballe la position puis on regarde ce qu'il y a dedans la case
    if case == MUR:
        print("Aïe, un mur !")
        return False                            # le héros n'entre pas dans la case : on renvoie false
    if case in BESTIAIRE:                       # case in BESTIAIRE est vrai si le symbole est une clé du dictionnaire des monstres ("G", "K" ou "D").
        monstre = creer_monstre(case)           # on crée le monstre correspondant au symbole de la case
        if combat(heros, monstre):
            labyrinthe.vider_case(l, c)         #le monstre est mort on vide la case  
            return True                         #S'il gagne (combat() renvoie True) : le monstre disparaît de la carte (vider_case) et le héros entre.
        return False                            #S'il perd : il n'entre pas, et il est mort. La boucle de jouer() s'arrête alors, et c'est GAME OVER.
    if case == POTION:
        heros.boire_potion()                    #une potion. Le héros la boit, puis elle disparaît de la carte. heros.boire_potion(), pour un Magicien, son mana remonte aussi.
        labyrinthe.vider_case(l, c)
    return True
