# Journal d'utilisation de l'IA (prompt log) - L'Évasion du Donjon

Binôme : Louis-Arthur LACOMBE (A) - Yohan DIXNEUF (B)
Outil(s) d'IA utilisé(s) : Claude Code (application Claude sur Windows)
**AGENTS.md donné à l'IA (OBLIGATOIRE)** : renommé en CLAUDE.md à la racine du projet, lu automatiquement par
Claude Code. 

> Une entrée par échange **significatif** avec l'IA, écrite **au fil de l'eau** et committée avec le code
> concerné. Le plus important : ce que vous avez **gardé**, **rejeté**, **vérifié** et **appris**.
> Signalez aussi ce que vous avez codé **sans IA**.

---

## Entrée 1 - 2026-12-14 - Cadrage du travail avec l'IA (auteur : B)

- **Objectif** : que l'IA comprenne le projet et ce que j'avais déjà fait
- **Prompt** (copier le prompt exact) :
  ```
  Salut j'ai besoin que tu m'aides pour mon projet j'ai deja presque finit la partie 1 des consignes mais je suis bloqué (avec en piece jointe une photo de la fin de la partie 1)
  ```
- **Résultat** : l'IA a lu le prompt et posé des questions (binôme, niveau, GitHub, date de rendu). On a choisi de
  travailler avec des petits cours pour expliquer les fonctions et comment elles sont construites, et de ne pas donner le code complet.
- **Gardé / rejeté** : J'ai gardé la méthode des cours "explicatifs" jusqu'au bout.
- **Vérifié** : J'ai posé des questions à l'IA pour vérifier qu'elle avait bien compris le sujet.
- **Appris** : Poser de bonnes questions, sans demander directement la réponse.

---

## Entrée 2 - 2026-12-14 - Magicien et test fourni faux (auteur : B)

- **Objectif** : vérifier le Magicien et ajouter des tests
- **Prompt** (copier le prompt exact) :
  ```
  Peux tu corriger la classe magicien ?
  ```
- **Résultat** : j'ai écrit le Magicien seul. L'IA a trouvé que le test fourni pour Merlin était faux : avec 12 de mana, il peut relancer une boule de feu. Le test a été corrigé avec 8 de mana.
- **Gardé / rejeté** : J'ai gardé la correction du test : Merlin peut encore lancer une boule de feu après la première (12 - 5 = 7 de mana).
- **Vérifié** : J'ai vérifié le mana avec une commande dans le terminal.
- **Appris** : `super().boire_potion()` réutilise la potion du parent, qui rend les PV. J'ajoute seulement ce qui est propre au Magicien : le mana revient au maximum.
---

## Entrée 3 - 2026-12-14 - Labyrinthe : est-ce que c'est bon ? (auteur : B)

- **Objectif** : faire vérifier tout le labyrinthe
- **Prompt** (copier le prompt exact) :
  ```
  Dsi moi si le labyrinthe est bon ?
  ```
- **Résultat** : Dans `afficher()`, j'avais un problème d'indentation : l'IA m'a donné la réponse pour la ligne 82 (`print` dans la boucle). L'IA s'était aussi trompée sur le résultat attendu de `decrire((3, 3))` : c'était mon code qui avait raison.
- **Gardé / rejeté** : J'ai gardé la correction de l'IA : `print(texte)` dans la boucle.
- **Vérifié** : J'ai testé le code, et c'est en le testant que j'ai vu que l'IA se trompait sur `decrire((3, 3))`.
- **Appris** : Quand `print` était mal décalé, seule la dernière ligne de la carte s'affichait.

---

## Entrée 4 - 2026-12-14 - combat() et entrer_case() (auteur : A)

- **Objectif** : afficher l'armure du Guerrier pendant le combat
- **Prompt** (copier le prompt exact) :
  ```
  Aide moi pour la classe Guerrier je ne sais pas comment commencer
  ```
- **Résultat** : l'IA m'a donné la trame pour réussir à coder cette classe et m'a aussi expliqué les différentes fonctions de la classe.
- **Gardé / rejeté** : Je n'ai pas gardé le code tel quel : j'y ai apporté des modifications.
- **Vérifié** : J'ai testé le code.
- **Appris** : Sans `return`, on n'a pas le résultat de la fonction.

---

## Entrée 5 - 2026-12-14 - suivre() et le niveau 2 (auteur : B)

- **Objectif** : faire jouer l'agent
- **Prompt** (copier le prompt exact) :
  ```
  reformule j'ai pas compris ce que je devaiss modifier
  ```
- **Résultat** : j'avais inversé le héros et le labyrinthe dans `entrer_case()`, et donné le héros au lieu de la position à `afficher()`. L'IA m'a montré mes erreurs puis j'ai corrigé. L'agent gagne au niveau 1 et meurt au niveau 2 (4 dragons sur le
  plus court chemin).
- **Gardé / rejeté** : Au départ, je n'avais compris ni le sens de la fonction, ni comment m'y prendre.
- **Vérifié** : L'agent a été lancé sur les deux niveaux : il gagne au niveau 1 et meurt au niveau 2.
- **Appris** : Pour faire un bon code, il faut que tout soit dans l'ordre, par exemple les arguments d'une fonction.

---

## Entrée 6 - 2026-12-14 - Chemin sûr : pertes et PV au pire (auteur : B)

- **Objectif** : savoir si un chemin est sûr
- **Prompt** (copier le prompt exact) :
  ```
  aide moi pour pv_au_pire dans agent stp, j'ai du mal avec les pv
  ```
- **Résultat** : J'ai écrit `pv_au_pire` seul, et l'IA l'a vérifié.
- **Gardé / rejeté** : J'ai trouvé bien que l'IA refuse de tout finir à ma place.
- **Vérifié** : J'ai vu dans le terminal G = 2, K = 8 et D = 35.
- **Appris** : Il faut 6 coups pour tuer un dragon de 35 PV avec 6 de force : on arrondit au-dessus.

---

## Entrée 7 - 2026-12-14 - a_eviter et menus 3 et 4 (auteur : A)

- **Objectif** : faire vérifier la fin du jalon 2
- **Prompt** (copier le prompt exact) :
  ```
  aide mloi pour le menu 4
  ```
- **Résultat** : `a_eviter` était déjà fait par moi et fonctionnait. Dans le menu 4, j'avais laissé des trous non
  remplis : l'IA m'a aidé à trouver les réponses pour finir le ccode. Résultat : sur le niveau 2, l'agent « plus court chemin » meurt et l'agent
  « chemin sûr » s'échappe.
- **Gardé / rejeté** : La sortie fait partie du chemin dangereux. Si j'évitais toutes ses cases, j'éviterais aussi la sortie et l'agent ne trouverait plus de chemin.
- **Vérifié** : Menu 3 : l'agent a perdu. Menu 4 : il a gagné, il s'échappe du labyrinthe.
- **Appris** : La valeur par défaut `None` est comme une initialisation : si on ne donne rien, il n'y a rien à éviter.

---

## Entrée 8 - 2026-12-14 - Vérification générale (auteur : A)

- **Objectif** : savoir ce qu'il reste à faire
- **Prompt** (copier le prompt exact) :
  ```
  fais un point sur ce qu'il reste a faire 
  ```
- **Résultat** : l'IA a listé les codes restants. 
- **Gardé / rejeté** : J'ai fait chaque fonction moi-même, mais toujours avec un peu d'aide de l'IA. 
- **Vérifié** : J'ai vérifié avec Claude.
- **Appris** : Les tests marchaient.

---

## Entrée 9 - 2026-12-17 - Commits et push faits par l'IA (auteur : B)

- **Objectif** : enregistrer notre travail sur GitHub, parce que j'avais du mal à faire les commits moi-même
- **Prompt** (copier le prompt exact) :
  ```
  peux tu m'aider à commit car je ne peux je suis bloqué stp
  ```
- **Résultat** : l'IA a fait quelques commits à ma place. C'est pour ça que Claude apparaît comme co-auteur sur ces commits dans GitHub (ligne
  `Co-Authored-By: Claude`). À partir du 17/12, j'ai réussi à faire ça tout seul.
- **Gardé / rejeté** : L'IA m'aide si  je n'arrive pas à faire de commit.
- **Vérifié** : J'ai vérifié que Louis-Arthur avait bien reçu mon code.
- **Appris** : Le code marchait quand même et les commits étaient bien fait.

---

## Entrée N - AAAA-MM-JJ - Codé sans IA pour Yohan: 

- **Ce que j'ai codé moi-même** :archer.py, magicien.py, noeud.py, combat() dans jeu.py, get_case() et vider_case() et decrire() dans labyrinthe.py
- **Difficulté rencontrée et comment je l'ai résolue** : J'ai souvent demandé de l'aide à l'IA pour m'aider à trouver la réponse mais sans copier coller un code.

---

## Entrée N - AAAA-MM-JJ - Codé sans IA pour Louis-Arthur: 

- **Ce que j'ai codé moi-même** : monstre.py , guerrier.py et main.py.
- **Difficulté rencontrée et comment je l'ai résolue** : J'ai eu du mal surtout dans le main.py. La compréhension était bonne mais lorsqu'il faut écrire c'est la ou ça devient compliqué. J'ai donc demander a l'ia de m'aider mais en essayant ne pas juste copié mais faire d'une autre manière et comprendre ce qu'il me disait.

---

## Bilan du jalon 1 (fin du TD13-14)

- Ce que l'IA nous a fait gagner : nous n'avons pas eu besoin de l'ia car nous n'avons pas commencer à coder. Ce que nous avons fait pendant la seance était de se connecter sur les différentes plateformes
- Ce qu'elle a mal fait / ce qu'on a dû corriger :

## Bilan du jalon 2 (fin du TD15-16)

- Ce que l'IA nous a fait gagner : Elle nous a fait gagner du temps en terme d'écriture. Les directions étaient clair mais là où nous avons eu du mal était dans l'écriture du code, elle a joué le role de prof en nous expliquant comment marchait les fonctions et comment construire le code, quelles fonctions étaient reliées entre elles.
- Ce qu'elle a mal fait / ce qu'on a dû corriger :Lorqu'il y avait des erreurs dans le code de temps en temps elle nous disait de faire certaine chose mais qui me fonctionnait pas.
