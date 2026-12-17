"""L'Évasion du Donjon - point d'entrée du jeu : python main.py"""
from personnage import Personnage
from guerrier import Guerrier
from archer import Archer
from magicien import Magicien
from labyrinthe import Labyrinthe, DIRECTIONS, SORTIE
from jeu import entrer_case
from monstre import BESTIAIRE
from agent import Agent


def choisir(question: str, reponses: list[str]) -> str:
    """Pose la question jusqu'à obtenir une des réponses autorisées (fourni)."""
    choix = ""
    while choix not in reponses:
        choix = input(question).strip().lower()         #.strip() enlève les espaces autour, et .lower() met en minuscules
    return choix


def choisir_heros() -> Personnage:
    """Demande la classe et le nom du héros, et le crée.
    Héros conseillés : Guerrier(nom, 40, 6), Archer(nom, 40, 0.85, 15), Magicien(nom, 30, 40)."""
    choix = choisir("Votre héros : 1. Guerrier   2. Archer   3. Magicien\n> ", ["1", "2", "3"])
    nom = input("Son nom : ").strip()
    if choix == "1":
        return Guerrier(nom, 40, 6)
    elif choix == "2":
        return Archer(nom, 40, 0.85, 15)
    else:
        return Magicien(nom, 30, 40)
    


def jouer(heros: Personnage, labyrinthe: Labyrinthe, lumiere: bool) -> None:
    """Jalon 1 : la boucle de jeu, le joueur se déplace à la main.
    Tant que le héros est vivant :
      - afficher la vue du héros (labyrinthe.decrire) ou, en mode lumiere, toute la carte (labyrinthe.afficher),
        puis le héros (print(heros)) ;
      - lire une touche : choisir("Déplacement (z/q/s/d), x pour quitter : ", list(DIRECTIONS) + ["x"]) ;
      - calculer la case de destination grâce à DIRECTIONS, puis appeler entrer_case() ;
      - si le héros est entré : il change de position ; si c'est la SORTIE -> VICTOIRE !
    Si le héros meurt : GAME OVER."""
    position = labyrinthe.get_depart()              #le héros commence sur la case de départ

    while heros.get_pv() > 0:
        if lumiere:
            labyrinthe.afficher(position)           #afficher la carte en couleur  
        else:
            labyrinthe.decrire(position)
        print(heros)
        touche = choisir("Déplacement (z/q/s/d), x pour quitter : ", list(DIRECTIONS) + ["x"])  #list(DIRECTIONS) donne les clés du dictionnaire, et on y ajoute "x". Toute autre touche est refusée par choisir()
        if touche == "x":
            print("Vous avez abandonné le donjon.")
            return
        nom, d_ligne, d_colonne = DIRECTIONS[touche]                            #on déballe ces 3 valeurs dans trois variables.
        nouvelle_position = (position[0] + d_ligne, position[1] + d_colonne)            #On ajoute le déplacement à la position actuelle
        if entrer_case(heros, labyrinthe, nouvelle_position):
            position = nouvelle_position                            #Le héros change de position seulement si entrer_case() renvoie True
            if labyrinthe.get_case(*position) == SORTIE:
                print("VICTOIRE !")
                return
    print("GAME OVER")      # on sort de la boucle seulement si le héros n'a plus de PV


def main() -> None:
    print("=== L'Évasion du Donjon ===")
    mode = choisir("1. Jouer   2. Jouer (mode lumiere)   3. Agent : plus court chemin   4. Agent : chemin sûr\n> ", ["1", "2", "3", "4"])
    niveau = choisir("Niveau 1 ou 2 ? ", ["1", "2"])
    if niveau == "1":
        labyrinthe = Labyrinthe("niveaux/niveau1.txt")
    else:
        labyrinthe = Labyrinthe("niveaux/niveau2.txt")
    if mode in ("1", "2"):
        jouer(choisir_heros(), labyrinthe, lumiere=(mode == "2"))
    elif mode == "3":
        agent = Agent(Guerrier("Agent", 40, 6), labyrinthe)
        agent.suivre(agent.plus_court_chemin())                     #On crée un agent qui contrôle un Guerrier. On calcule le plus court chemin, puis il le suit
    elif mode == "4":
        agent = Agent(Guerrier("Agent", 40, 6), labyrinthe)
        a_eviter: list[tuple[int, int]] = []                        #On crée l'agent, une liste vide de cases à éviter
        chemin = agent.plus_court_chemin(a_eviter)
        while chemin != []:                     #Tant qu'il existe un chemin, on l'examine. Une liste vide veut dire « pas de chemin »
            if agent.pv_au_pire(chemin) > 0:
                agent.suivre(chemin)            #Si le Guerrier survit au pire sur ce chemin, il est sûr : l'agent le suit
                return
            print("Trop dangereux !", chemin)
            for position in chemin:
                if labyrinthe.get_case(position[0], position[1]) in BESTIAIRE:    #On parcourt ses cases et on ajoute chaque monstre du chemin à la liste a_eviter
                    a_eviter.append(position)     # on évite les monstres de ce chemin
            chemin = agent.plus_court_chemin(a_eviter)              #On recalcule un chemin en traitant ces monstres comme des murs car trop dangereux on risque de mourir.  
        print("Pas de chemin sûr : l'agent reste à l'abri.")

if __name__ == "__main__":
    main()
