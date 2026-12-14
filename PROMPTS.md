# Journal d'utilisation de l'IA (prompt log) - L'Évasion du Donjon

Binôme : Louis-Arthur LACOMBE (A) - Yohan DIXNEUF (B)
Outil(s) d'IA utilisé(s) : Claude Code (application Claude sur Windows)
**AGENTS.md donné à l'IA (OBLIGATOIRE)** : renommé en CLAUDE.md à la racine du projet, lu automatiquement par
Claude Code. Au tout premier échange, il n'existait pas encore : j'avais donné le sujet entier et AGENTS.md
directement dans la conversation.

> Une entrée par échange **significatif** avec l'IA, écrite **au fil de l'eau** et committée avec le code
> concerné. Le plus important : ce que vous avez **gardé**, **rejeté**, **vérifié** et **appris**.
> Signalez aussi ce que vous avez codé **sans IA**.

---

## Entrée 1 - 2026-12-14 - Cadrage du travail avec l'IA (auteur : B)

- **Objectif** : que l'IA comprenne le projet et ce que j'avais déjà fait
- **Prompt** (copier le prompt exact) :
  ```
  Salut j'ai besoin que tu m'aides pour mon projet stp lis bien tout le doc des consignes et mets toi en tete que j'ai deja fait la partie 1 des consignes sur td13-16
  ```
- **Résultat** : l'IA a lu le sujet et posé des questions (binôme, niveau, GitHub, date de rendu). On a choisi de
  travailler avec des pistes et des textes à trous, et de ne demander le code complet que si je bloque.
- **Gardé / rejeté** : J'ai gardé la méthode des textes à trous jusqu'au bout.
- **Vérifié** : J'ai posé des questions à l'IA pour vérifier qu'elle avait bien compris le sujet.
- **Appris** : Poser de bonnes questions, sans demander directement la réponse.

---

## Entrée 2 - 2026-12-14 - Archer : vérification de mon code (auteur : B)

- **Objectif** : faire relire ma classe Archer
- **Prompt** (copier le prompt exact) :
  ```
  c'est fait
  ```
  (après avoir écrit le constructeur, get_fleches, attaquer et __str__)
- **Résultat** : j'ai écrit la classe moi-même. L'IA a relevé un attribut non protégé (`self.dexterite` au lieu de
  `self._dexterite`) et une AttributeError dans `get_fleches` (`self._forces`, copié de `get_force`). Je les ai corrigés.
- **Gardé / rejeté** : J'ai corrigé deux erreurs. `get_fleches()` renvoyait `self._forces` au lieu de `self._fleches`, ce qui provoquait une AttributeError. Et j'avais écrit `self.dexterite` sans le `_`, qui indique un attribut protégé.
- **Vérifié** : J'ai fait des tests dans le terminal.
- **Appris** : Le `_` devant un attribut veut dire qu'on ne l'utilise que dans la classe (attribut protégé), et qu'on passe par un getter depuis l'extérieur.

---

## Entrée 3 - 2026-12-14 - Magicien et test fourni faux (auteur : B)

- **Objectif** : vérifier le Magicien et ajouter des tests
- **Prompt** (copier le prompt exact) :
  ```
  fais les tests dedans
  ```
- **Résultat** : j'ai écrit le Magicien seul. L'IA a écrit les tests et a trouvé que le test fourni pour Merlin était
  faux : avec 12 de mana, il peut relancer une boule de feu. Le test a été corrigé avec 8 de mana.
- **Gardé / rejeté** : J'ai gardé la correction du test : Merlin peut encore lancer une boule de feu après la première (12 - 5 = 7 de mana).
- **Vérifié** : J'ai vérifié le mana avec une commande dans le terminal.
- **Appris** : `super().boire_potion()` réutilise la potion du parent, qui rend les PV. J'ajoute seulement ce qui est propre au Magicien : le mana revient au maximum.
---

## Entrée 4 - 2026-12-14 - Labyrinthe : est-ce que c'est bon ? (auteur : B)

- **Objectif** : faire vérifier tout le labyrinthe
- **Prompt** (copier le prompt exact) :
  ```
  et dsi moi si le labyrinthe est bon ?
  ```
- **Résultat** : j'ai écrit les méthodes avec des textes à trous. Dans `afficher()`, j'avais un problème d'indentation :
  l'IA m'a donné la réponse pour la ligne 82 (`print` dans la boucle). L'IA s'était aussi trompée sur le résultat
  attendu de `decrire((3, 3))` : c'était mon code qui avait raison.
- **Gardé / rejeté** : J'ai gardé la correction de l'IA : `print(texte)` dans la boucle.
- **Vérifié** : J'ai testé le code, et c'est en le testant que j'ai vu que l'IA se trompait sur `decrire((3, 3))`.
- **Appris** : Quand `print` était mal décalé, seule la dernière ligne de la carte s'affichait.

---

## Entrée 5 - 2026-12-14 - combat() et entrer_case() (auteur : B)

- **Objectif** : afficher l'armure du Guerrier pendant le combat
- **Prompt** (copier le prompt exact) :
  ```
  fait moi le truc entier je comprend pas quoi modifier pour le def combat
  ```
- **Résultat** : l'IA a écrit l'affichage de l'armure (`isinstance` + `min`). En écrivant `entrer_case()` seul, j'ai
  cassé `combat()` (riposte et `return` supprimés) : l'IA l'a vu au test et m'a redonné la version complète.
  `entrer_case()` était correct.
- **Gardé / rejeté** : Je n'ai pas gardé le code tel quel : j'y ai apporté des modifications.
- **Vérifié** : J'ai testé le code.
- **Appris** : Sans `return`, on n'a pas le résultat de la fonction.

---

## Entrée 6 - 2026-12-14 - Classe Noeud (auteur : B)

- **Objectif** : écrire la classe Noeud du jalon 2
- **Prompt** (copier le prompt exact) :
  ```
  fais get parent et enfant stp
  ```
  puis
  ```
  fais ajouter enfant
  ```
- **Résultat** : l'IA a écrit les 3 petites méthodes. J'ai écrit `profondeur()` (récursive) seul, et l'IA l'a vérifiée
  (résultat `0 1 2`).
- **Gardé / rejeté** : J'ai gardé les trois méthodes écrites par l'IA : `get_parent()`, `get_enfants()` et `ajouter_enfant()`. J'ai écrit `profondeur()` moi-même.
- **Vérifié** : J'ai testé le code.
- **Appris** : La récursion s'arrête à la racine de l'arbre, qui n'a pas de parent.

---

## Entrée 7 - 2026-12-14 - Agent : arbre et plus court chemin (auteur : B)

- **Objectif** : faire vérifier `construire_arbre`, `chercher_sortie` et `plus_court_chemin`
- **Prompt** (copier le prompt exact) :
  ```
  c'est fait
  ```
  puis
  ```
  attend j'ai ça la réponse du plus court chemin; [(1, 1), (1, 2), ..., (1, 21)]
  ```
- **Résultat** : j'ai traduit le pseudo-code du sujet moi-même. L'IA a vérifié : 100 nœuds au niveau 1, sortie du
  niveau 2 à 20 pas, 21 cases dans le chemin car le départ est compté.
- **Gardé / rejeté** : Claude m'a aidé à traduire le pseudo-code du sujet.
- **Vérifié** : J'ai testé le code.
- **Appris** : `pop(0)` retire le premier élément, comme dans une file : l'arbre se construit niveau par niveau. `pop()` retirerait le dernier, comme dans une pile, et l'exploration partirait en profondeur.
---

## Entrée 8 - 2026-12-14 - suivre() et le niveau 2 (auteur : B)

- **Objectif** : faire jouer l'agent
- **Prompt** (copier le prompt exact) :
  ```
  fais un code entier j'ai pas compris ce que je devaiss modifier
  ```
- **Résultat** : j'avais inversé le héros et le labyrinthe dans `entrer_case()`, et donné le héros au lieu de la
  position à `afficher()`. L'IA a corrigé les deux. L'agent gagne au niveau 1 et meurt au niveau 2 (4 dragons sur le
  plus court chemin).
- **Gardé / rejeté** : Au départ, je n'avais compris ni le sens de la fonction, ni comment m'y prendre.
- **Vérifié** : L'agent a été lancé sur les deux niveaux : il gagne au niveau 1 et meurt au niveau 2.
- **Appris** : Pour faire un bon code, il faut que tout soit dans l'ordre, par exemple les arguments d'une fonction.

---

## Entrée 9 - 2026-12-14 - Chemin sûr : pertes et PV au pire (auteur : B)

- **Objectif** : savoir si un chemin est sûr
- **Prompt** (copier le prompt exact) :
  ```
  finis le agent stp
  ```
- **Résultat** : l'IA a refusé de finir tout le fichier (règle de CLAUDE.md) et a seulement écrit `pertes_au_pire`
  (`math.ceil`, `tours - 1`). J'ai écrit `pv_au_pire` seul, et l'IA l'a vérifié.
- **Gardé / rejeté** : J'ai trouvé bien que l'IA refuse de tout finir à ma place.
- **Vérifié** : J'ai vu dans le terminal G = 2, K = 8 et D = 35.
- **Appris** : Il faut 6 coups pour tuer un dragon de 35 PV avec 6 de force : on arrondit au-dessus.

---

## Entrée 10 - 2026-12-14 - a_eviter et menus 3 et 4 (auteur : B)

- **Objectif** : faire vérifier la fin du jalon 2
- **Prompt** (copier le prompt exact) :
  ```
  c'est fait
  ```
- **Résultat** : `a_eviter` était déjà fait par moi et fonctionnait. Dans le menu 4, j'avais laissé des trous non
  remplis : l'IA m'a donné les réponses. Résultat : sur le niveau 2, l'agent « plus court chemin » meurt et l'agent
  « chemin sûr » s'échappe.
- **Gardé / rejeté** : La sortie fait partie du chemin dangereux. Si j'évitais toutes ses cases, j'éviterais aussi la sortie et l'agent ne trouverait plus de chemin.
- **Vérifié** : Menu 3 : l'agent a perdu. Menu 4 : il a gagné, il s'échappe du labyrinthe.
- **Appris** : La valeur par défaut `None` est comme une initialisation : si on ne donne rien, il n'y a rien à éviter.

---

## Entrée 11 - 2026-12-14 - Vérification générale (auteur : B)

- **Objectif** : savoir ce qu'il reste à faire
- **Prompt** (copier le prompt exact) :
  ```
  fais un point sur ce qu'il reste a faire en gros et continue
  ```
- **Résultat** : l'IA a listé les corrections restantes et activé les tests du jalon 2. Tout passe sans KO.
- **Gardé / rejeté** : J'ai fait chaque fonction moi-même, mais toujours avec un peu d'aide de l'IA. En gros, 70 % du code a été fait par moi et 30 % par l'IA : les parties faciles seul, les plus dures avec son aide.
- **Vérifié** : J'ai vérifié avec Claude.
- **Appris** : Les tests marchaient.

---

## Entrée 12 - 2026-12-14 - Finitions écrites par l'IA (auteur : B)

- **Objectif** : terminer le rendu
- **Prompt** (copier le prompt exact) :
  ```
  fais le readme stp
  ```
  puis
  ```
  corrige les erreurs dans le main toi meme
  ```
  puis
  ```
  fais le test du monstre puis dis moi quoi mettre dans le prompt
  ```
- **Résultat** : l'IA a rédigé le README, ajouté le `GAME OVER` dans `jouer()` et écrit le test du Monstre.
  Le bug de `jouer()` (`d_ligne, d_colonne = DIRECTIONS[touche]` alors qu'il y a 3 valeurs) venait du code de A ;
  je l'ai corrigé avec `nom, d_ligne, d_colonne`.
- **Gardé / rejeté** : J'ai relu le README.
- **Vérifié** : J'ai joué une partie complète après la correction de `jouer()`.
- **Appris** : L'IA est d'une grande aide : c'est un outil pour s'améliorer et pour nous guider.

---

## Entrée N - AAAA-MM-JJ - Codé sans IA : ... (modèle pour Louis-Arthur)

- **Ce que j'ai codé moi-même** :
- **Difficulté rencontrée et comment je l'ai résolue** :

---

## Bilan du jalon 1 (fin du TD13-14)

- Ce que l'IA nous a fait gagner :
- Ce qu'elle a mal fait / ce qu'on a dû corriger :

## Bilan du jalon 2 (fin du TD15-16)

- Ce que l'IA nous a fait gagner :
- Ce qu'elle a mal fait / ce qu'on a dû corriger :
