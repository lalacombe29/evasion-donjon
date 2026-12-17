"""JALON 2 : un agent qui connaît toute la carte et joue tout seul (toujours un Guerrier)."""
import math
import time     #pause entre 2 pas

from guerrier import Guerrier
from monstre import BESTIAIRE, creer_monstre
from labyrinthe import Labyrinthe, POTION, SORTIE
from jeu import entrer_case
from noeud import Noeud


class Agent:
    def __init__(self, heros: Guerrier, labyrinthe: Labyrinthe) -> None:
        self._heros: Guerrier = heros
        self._labyrinthe: Labyrinthe = labyrinthe

    def construire_arbre(self, a_eviter: list[tuple[int, int]] | None = None) -> Noeud:        #elle reçoit a_eviter et si y'a rien c'est None   
        """Construit l'arbre des chemins, niveau par niveau, à partir du départ (la racine).
        Chaque case n'apparaît qu'UNE fois dans l'arbre (voir le pseudo-code dans le sujet).
        Étape 6 : les cases dont le symbole est dans `eviter` sont traitées comme des murs."""
        racine = Noeud(self._labyrinthe.get_depart())               #racine = case départ
        deja_dans_arbre: list[tuple[int, int]] = [racine.get_position()]       #la liste des cases déjà mises dans l'arbre sinon l'agent fait des allers-retours A-B-A-B-A-B-...
        file: list[Noeud] = [racine]          # la file d'attente du TD9-10 : enfiler = append, défiler = pop(0)   
        while len(file) > 0:
            noeud = file.pop(0)                 #tant qu'il reste des nœuds à traiter, on retire le premier de la file et on le renvoie.
            for voisin in self._labyrinthe.voisins(noeud.get_position()):       #on regarde toutes les cases voisines qui ne sont pas des murs, grâce à voisins() de labyrinthe.py.
                if voisin not in deja_dans_arbre and (a_eviter is None or voisin not in a_eviter):          #on garde la voisine seulement si deux conditions sont vraies : elle n'est pas encore dans l'arbre ; elle n'est pas à éviter.
                    enfant = Noeud(voisin, noeud)           #on crée le nouveau nœud, avec le nœud actuel comme parent. On le relie ensuite comme enfant : le lien va donc dans les deux sens.
                    noeud.ajouter_enfant(enfant)
                    deja_dans_arbre.append(voisin)          #on note la case comme visitée, pour ne pas la remettre dans l'arbre plus tard.
                    file.append(enfant)                     #on met le nouveau noeud à la fin de la file  
        return racine                                       #on renvoie la racine. La file est vide.

    def chercher_sortie(self, racine: Noeud) -> Noeud | None:
        """Parcours en largeur de l'arbre, comme affichage_largeur() au TD9-10, mais au lieu d'afficher
        chaque nœud, on s'arrête au premier nœud qui est sur la SORTIE et on le retourne.
        None si la sortie n'est pas dans l'arbre."""
        file: list[Noeud] = [racine]
        while len(file) > 0:
            noeud = file.pop(0)                 #=construite_arbre() : on prend le premier nœud de la file, on regarde s'il est sur la sortie, sinon on met ses enfants à la fin de la file.
            l, c = noeud.get_position()
            if self._labyrinthe.get_case(l, c) == SORTIE:
                return noeud                          #si la case de ce nœud est la sortie, on renvoie le nœud tout de suite.
            for enfant in noeud.get_enfants():
                file.append(enfant)                 #sinon, on ajoute ses enfants à la fin de la file, pour les regarder plus tard.
        return None                             #si la file est vide et qu'on n'a pas trouvé la sortie, il n'y a pas de chemin.

    def plus_court_chemin(self, a_eviter: list[tuple[int, int]] | None = None) -> list[tuple[int, int]]:        
        """Construit l'arbre, cherche le nœud de la sortie, puis remonte de parent en parent jusqu'à la racine. Retourne la liste des positions, du départ à la sortie ([] si pas de chemin)."""
        racine = self.construire_arbre(a_eviter)            #on construit l'arbre, puis on cherche le nœud de la sortie. a_eviter est simplement transmis à construire_arbre().
        noeud = self.chercher_sortie(racine)            
        if noeud is None:
            return []               #si la sortie est introuvable, on renvoie une liste vide.
        chemin = []             #le chemin commence vide, et on va le remplir en remontant de parent en parent depuis la sortie jusqu'à la racine.
        while noeud is not None:                #on remonte de parent en parent, depuis la sortie jusqu'à la racine.
            chemin.insert(0, noeud.get_position())      #À chaque tour, on ajoute la position au début de la liste avec insert(0, ...)
            noeud = noeud.get_parent()              
        return chemin                           #renvoie le chemin complet.
        

    def suivre(self, chemin: list[tuple[int, int]], pause: float = 0.2) -> None:
        """Joue le chemin pour de vrai, case par case, avec entrer_case() (les mêmes règles que le joueur),
        en affichant toute la carte à chaque pas (time.sleep(pause) pour avoir le temps de voir).
        S'arrête si le héros meurt ou atteint la sortie."""
        for position in chemin[1:]:                 # « toutes les cases sauf la première ». La première est le départ, où le héros se trouve déjà.
            if not entrer_case(self._heros, self._labyrinthe, position):   # on essaie d'entrer dans la case, avec les mêmes règles que le joueur. False s'il est mort et True s'il est entré   
                break                                                       #Si entrer_case() renvoie False, le héros est mort pendant un combat : break arrête la boucle.
            self._labyrinthe.afficher(position)                             # on affiche la carte avec le héros à sa nouvelle position, puis ses PV.
            print(self._heros)                      #on affiche ses pv  et le héros   
            time.sleep(pause)                                       #On attend pour avoir le temps de voir l'agent avancer pour que l'affichage soit lisible.
            if self._labyrinthe.get_case(position[0], position[1]) == SORTIE:       #si les positions dans le tuples ( , ) sont égales à la position de la sortie, on a gagné et on s'arrête.
                print("VICTOIRE ! L'agent s'est échappé !")
                return
        if not self._heros.est_vivant():
            print("GAME OVER : l'agent est mort...")
    # ---------------- Étape 6 : le chemin sûr ----------------

    def pertes_au_pire(self, symbole: str) -> int:
        """PV perdus par le guerrier contre ce monstre si le monstre frappe toujours au maximum.
        Le guerrier frappe en premier : il lui faut tours = math.ceil(pv_du_monstre / force) coups,
        donc le monstre riposte (tours - 1) fois, de (degats_max - armure) à chaque fois (jamais négatif).
        Exemple : contre un Dragon -> 35."""
        monstre = creer_monstre(symbole)
        tours = math.ceil(monstre.get_pv() / self._heros.get_force())          # déterminer (pv/force) nb coups pour tuer le monstre (math.ceil = arrondir au dessus)
        par_riposte = max(0, monstre.get_degats_max() - self._heros.get_armure())  # PV perdus par riposte et max evite les pv négatifs  
        return (tours - 1) * par_riposte                                       # il meurt avant sa dernière riposte donc tour - 1

    def pv_au_pire(self, chemin: list[tuple[int, int]]) -> int:
        """PV restants à la sortie si on suit ce chemin « au pire » :
        un monstre enlève ses pertes au pire, une potion rend 15 PV (sans dépasser le maximum).
        Retourne 0 si le guerrier meurt en route."""
        pv = self._heros.get_pv()
        for position in chemin[1:]:                 #calcul des pv : on part des PV actuels du héros, puis on parcourt chaque case du chemin, sauf le départ.
            case = self._labyrinthe.get_case(position[0], position[1])
            if case in BESTIAIRE:
                pv = pv - self.pertes_au_pire(case)             #un monstre enlève ses pertes au pire
            elif case == POTION:
                pv = min(self._heros.get_pv_max(), pv + 15)         #une potion rend 15 PV, sans dépasser le maximum.
            if pv <= 0:
                return 0
        return pv
