"""Tests : lancer « python tests.py ». À compléter avec VOS propres tests (au moins un par classe)."""
from guerrier import Guerrier
from archer import Archer
from magicien import Magicien

print("avec Conan")
conan = Guerrier("Conan", 40, 6)
conan.subir_degats(5)
if conan.get_pv() != 37 :       # l'armure a absorbé 2 dégâts
    print("KO")
conan.subir_degats(1)
if conan.get_pv() != 37 :       # l'armure a tout absorbé 
    print("KO")
conan.subir_degats(100)
if conan.get_pv() != 0 :        # pas de PV négatifs
    print("KO")
if conan.attaquer() != 6 :
    print("KO")

print("avec Merlin")
# Test fourni corrigé : avec 12 de mana, il en reste 7 après une boule de feu (7 >= 5),
# donc la 2e attaque était encore une boule de feu. Avec 8 de mana, il n'en reste que 3.
merlin = Magicien("Merlin", 30, 8)
if merlin.attaquer() != 12:    # boule de feu : il reste 3 de mana
    print("KO")
if merlin.attaquer() != 2:     # plus assez de mana : coup de bâton
    print("KO")
if merlin.get_mana() != 3:     # le coup de bâton ne coûte pas de mana
    print("KO")
merlin.subir_degats(20)
merlin.boire_potion()
if merlin.get_mana() != 8:     # la potion remet le mana au maximum
    print("KO")
if merlin.get_pv() != 25:      # 10 PV + 15 de la potion
    print("KO")
if str(merlin) != "Merlin (25/30 PV) [8 mana]":
    print("KO")

print("avec Robin")
robin = Archer("Robin", 40, 1.0, 2)   # dextérité 1.0 : il touche toujours
if robin.attaquer() != 10:            # 1re flèche : touché
    print("KO")
if robin.attaquer() != 10:            # 2e flèche : touché
    print("KO")
if robin.get_fleches() != 0:          # les 2 flèches ont été consommées
    print("KO")
if robin.attaquer() != 2:             # plus de flèche : coup de dague
    print("KO")
if str(robin) != "Robin (40/40 PV) [0 flèches]":
    print("KO")

# À COMPLÉTER : des tests pour Monstre, Labyrinthe...
# ...


# Jalon 2 : enlever les # devant les lignes suivantes
# print("Jalon 2")
# from labyrinthe import Labyrinthe
# from agent import Agent
# agent = Agent(Guerrier("Agent", 40, 6), Labyrinthe("niveaux/niveau2.txt"))
# if agent.pertes_au_pire("D") != 35:
#     print("KO")
# sortie = agent.chercher_sortie(agent.construire_arbre())
# if sortie is None or sortie.profondeur() != 20:   # la sortie est à 20 pas de la racine
#     print("KO")
# if len(agent.plus_court_chemin()) - 1 != 20:      # 20 pas
#     print("KO")

print("Fin des tests. Se sont-ils tous bien passés ???")
