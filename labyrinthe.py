import os                           #construire le chemin du fichier

from colorama import Fore, Style, just_fix_windows_console    #mettre en couleur    

just_fix_windows_console()   # pour que les couleurs marchent dans le terminal Windows

# Les symboles de la carte
MUR = "#"
VIDE = "."
DEPART = "H"
SORTIE = "S"
POTION = "P"

# touche -> (nom de la direction, déplacement en ligne, déplacement en colonne)
DIRECTIONS: dict[str, tuple[str, int, int]] = {
    "z": ("nord", -1, 0),
    "s": ("sud", 1, 0),
    "q": ("ouest", 0, -1),
    "d": ("est", 0, 1),
}


class Labyrinthe:
    """Une grille de caractères lue dans un fichier texte (voir le dossier niveaux/).
    Une position est un tuple (ligne, colonne) ; la case en haut à gauche est (0, 0)."""

    def __init__(self, chemin_fichier: str) -> None:
        # chemin pris depuis le dossier de ce fichier : marche même si Python est lancé depuis un autre dossier
        chemin_fichier = os.path.join(os.path.dirname(os.path.abspath(__file__)), chemin_fichier)
        self._grille: list[list[str]] = []                          #On crée une liste vide
        with open(chemin_fichier, encoding="utf-8") as fichier:     #"utf-8" permet de lire correctement les accents
            for ligne in fichier:                               #on lit ligne par ligne
                if ligne.strip() != "":                          # on ignore les lignes vides (strip enleve les espaces si il ne reste rien)
                    self._grille.append(list(ligne.rstrip("\n")))  # une ligne devient une liste de caractères (rstrip enlève le retour à la ligne)
        self._depart: tuple[int, int] = (0, 0)          #on cherche H, et (0,0) c'est une valeur par defaut si pas de H)
        for l in range(len(self._grille)):              #on utilise range(len(liste)) parce qu'on a besoin des numéros, pas seulement du contenu des cases.
            for c in range(len(self._grille[l])):       
                if self._grille[l][c] == DEPART:           #cherche H
                    self._depart = (l, c)               #Quand on trouve le H, on retient sa position dans _depart
                    self._grille[l][c] = VIDE           #on remplace le H par un couloir (le héros va se déplacer sur cette case)

    def get_depart(self) -> tuple[int, int]:
        return self._depart

    def get_case(self, l: int, c: int) -> str:
        """Le contenu de la case (l, c). En dehors de la grille : on fait comme si c'était un mur."""
        if l < 0 or l >= len(self._grille) or c < 0 or c >= len(self._grille[0]):       # si on est en dehors de la grille, on renvoie un mur
            return MUR
        return self._grille[l][c]           #sinon on renvoie le contenu de la case (l, c)

    def vider_case(self, l: int, c: int) -> None:
        """La case devient un couloir (monstre vaincu, potion bue)."""
        self._grille[l][c] = VIDE           #quand un monstre est vaincu ou qu'une potion est bue, pour qu'ils disparaissent de la carte.

    def decrire(self, position: tuple[int, int]) -> None:
        """Vue du héros, qui ne voit que immédiatement autour de sa case. Exemple d'affichage :
        Les passages possibles sont : nord, sud."""
        l, c = position                              # on « déballe » le tuple
        passages: list[str] = []                    #Une liste vide, qui va recevoir les noms des directions possibles
        for touche in DIRECTIONS:
            nom, dl, dc = DIRECTIONS[touche]         # ex : "nord", -1, 0
            if self.get_case(l + dl, c + dc) != MUR:
                passages.append(nom)                        #Si ce n'est pas un mur, on ajoute le nom de la direction à la liste
        print("Les passages possibles sont : " + ", ".join(passages))       #+ et passage collent les éléments de la liste : nord, sud

    def afficher(self, position_heros: tuple[int, int]) -> None:
        """Vue du héros, en mode lumière : affichage de toute la carte, en couleur (héros @ en vert, monstres en rouge...)."""
        for l in range(len(self._grille)):
            texte = ""
            for c in range(len(self._grille[l])):
                case = self._grille[l][c]
                if (l, c) == position_heros:
                    texte += Fore.GREEN + "@" + Style.RESET_ALL     #Fore.GREEN : « à partir d'ici, écris en vert » et reset c'est revenir à la couleur  
                elif case in "GKD":
                    texte += Fore.RED + case + Style.RESET_ALL
                elif case == POTION:
                    texte += Fore.MAGENTA + case + Style.RESET_ALL          #potion
                elif case == SORTIE:
                    texte += Fore.YELLOW + case + Style.RESET_ALL           #sortie
                else:
                    texte += case
            print(texte)

    # ---------------- Jalon 2 ----------------

    def voisins(self, position: tuple[int, int]) -> list[tuple[int, int]]:
        """Les cases voisines (nord, sud, ouest, est) qui ne sont pas des murs."""
        l, c = position
        resultat: list[tuple[int, int]] = []               #On déballe la position, et on prépare une liste vide pour le résultat.
        for touche in DIRECTIONS:
            nom, dl, dc = DIRECTIONS[touche]
            if self.get_case(l + dl, c + dc) != MUR:          #on teste les 4 directions, et on garde celles qui ne sont pas des murs
                resultat.append((l + dl, c + dc))
        return resultat                                         #renvoie une liste qui va servir pour construire_arbre()   
