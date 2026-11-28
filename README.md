# Jeu de combat en arbre (Python / Processing)

Petit jeu en Python mode Processing. Le joueur se déplace dans un arbre de lieux (Colline, Vallée, Grotte, Cimetière...) et affronte le monstre de chaque lieu. Le but est de détruire tous les monstres le plus vite possible.

## Ce que j'ai codé

- Un arbre binaire de lieux, avec recherche récursive de la position et du parent d'un noeud
- Des classes `Monstre`, `Joueur`, `Arbre` et `Jeu`
- Un système de combat avec des compétences qui consomment de l'énergie
- Du loot aléatoire à la mort d'un monstre
- Un chronomètre, des barres de vie et d'énergie, un écran de game over

## Commandes

| Touche | Action |
|---|---|
| Flèches gauche / droite / haut | Se déplacer dans l'arbre |
| Espace | Attaque de base |
| S | Soin |
| B | Boost de dégâts |
| L | Lance du Chaos |
| E | Explosion du Chaos |
| Echap | Quitter (après un game over) |

## Lancer le jeu

1. Installer [Processing](https://processing.org/download) et ajouter le mode Python (Modes > Add Mode > Python Mode)
2. Ouvrir le fichier `jeu-arbre-monstres.pyde` avec Processing
3. Cliquer sur Run

Le dossier `images/` (monstres et flèches) doit rester à côté du fichier `.pyde`.
