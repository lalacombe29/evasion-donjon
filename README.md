# L'Évasion du Donjon

Projet de Louis-Arthur LACOMBE (A) 25% et Yohan DIXNEUF (B) 75% - TD13-16 Structures de données & Algorithmique, EIGSI

## Le jeu

Le héros (un guerrier, un archer ou un magicien) doit s'échapper d'un labyrinthe peuplé de gobelins, de squelettes et de dragons. On joue soit dans le noir (on ne voit que les passages autour de soi), soit en mode lumière (toute la carte est affichée en couleur). Un agent automatique peut aussi jouer seul : il suit le plus court chemin (menu 3), ou cherche un chemin sûr, où il survit même si les monstres frappent toujours au maximum (menu 4).

## Installation

    python -m venv .venv
    .venv\Scripts\activate
    python -m pip install -r requirements.txt

## Lancer le jeu

Avec l'environnement `.venv` activé (sinon `colorama` est introuvable) :

    python main.py

Pour lancer les tests :

    python tests.py

## Menu

1. Jouer (dans le noir)
2. Jouer (mode lumière)
3. Agent : plus court chemin
4. Agent : chemin sûr

## Commandes

z (nord), q (ouest), s (sud), d (est), x (quitter)

## Organisation du code

- `main.py` : point d'entrée du jeu, menu, choix du héros et boucle de jeu
- `personnage.py` : classe abstraite `Personnage` (nom, PV, potion), modèle de toutes les autres classes
- `guerrier.py` : classe `Guerrier`, frappe selon sa force et son armure réduit les dégâts reçus
- `archer.py` : classe `Archer`, tire des flèches qui touchent selon sa dextérité (dague sans flèche)
- `magicien.py` : classe `Magicien`, lance des boules de feu qui coûtent du mana (bâton sans mana)
- `monstre.py` : classe `Monstre` (dégâts aléatoires) et le bestiaire (Gobelin, Squelette, Dragon)
- `labyrinthe.py` : classe `Labyrinthe`, lit la carte d'un fichier, la décrit, l'affiche en couleur, donne les voisins d'une case
- `jeu.py` : les règles communes au joueur et à l'agent, `combat()` et `entrer_case()`
- `noeud.py` : classe `Noeud`, un nœud de l'arbre des chemins (position, parent, enfants, profondeur)
- `agent.py` : classe `Agent`, construit l'arbre des chemins, trouve le plus court chemin et le chemin sûr, et le suit
- `tests.py` : les tests de chaque classe (affiche « KO » si un test échoue)
- `niveaux/` : les cartes des niveaux 1 et 2
- `PROMPTS.md` : le journal d'utilisation de l'IA
- `CLAUDE.md` : les instructions données à l'IA (Claude Code)
