# 3D Conway's Game of Life

Simulation interactive du Jeu de la Vie de Conway en **3 dimensions**, avec rendu 3D en temps réel et outils de recherche de structures stables via solveur SAT.

🌐 **[Voir la démonstration interactive](https://nardre.com/Tipe/Conway-Game-of-life-in-3D)**

![Python](https://img.shields.io/badge/Python-3.12-blue) ![Raylib](https://img.shields.io/badge/Raylib-5.5-green)

## Fonctionnement

Le jeu de la vie classique est étendu à la 3D avec un voisinage de 26 cellules (cube 3×3×3 moins le centre). Les règles sont paramétrables sous la forme **(EL, EU, FL, FU)** :

| Paramètre | Signification |
|---|---|
| `EL` / `EU` | Bornes du nombre de voisins pour qu'une cellule **survive** |
| `FL` / `FU` | Bornes du nombre de voisins pour qu'une cellule **naisse** |

La règle par défaut est `(5, 7, 6, 6)`.

### Optimisation
La simulation n'itère que sur les cellules **modifiées** depuis la dernière génération (`updates_cellules`, `updates_voisins`), ce qui permet de simuler des milliers de cellules en temps réel.

## Installation

```bash
# Dépendances
pip install raylib

# Optionnel — pour la recherche de structures avec Z3
pip install z3-solver
```

## Utilisation

```bash
python3 main.py
```

## Contrôles

| Touche | Action |
|---|---|
| `W` `A` `S` `D` | Se déplacer |
| `Espace` / `Ctrl` | Monter / Descendre |
| `Shift` | Sprint |
| `Clic gauche` | Ajouter une cellule |
| `Clic droit` | Supprimer une cellule |
| `B` / `N` | Génération suivante (une / en continu) |
| `R` | Reset |
| `V` | Soupe primordiale aléatoire |
| `C` | Spawner une space barrier |
| `U` | Créer un mur (coordonnées dans le terminal) |
| `Y` | Marquer/démarquer une cellule interdite |
| `I` | Mode développeur (affiche voisins et états) |
| `H` | Sauvegarder dans un fichier preset |
| `K` / `L` | Capturer / libérer le curseur |

## Structure

| Fichier | Rôle |
|---|---|
| `main.py` | Point d'entrée, boucle principale |
| `carte.py` | Grille 3D, ajout/suppression de cellules |
| `conway.py` | Logique d'une génération |
| `cellule.py` | Classe cellule |
| `fonctionnement.py` | Rendu 3D, presets, outils d'édition |
| `joueur.py` | Déplacements caméra |
| `constante.py` | Constantes physiques et caméra |
| `door.py` | Recherche de structures stables via solveur Z3 |
| `calcul.py` | Benchmark des performances de simulation |

## Recherche de structures (Z3)

`door.py` utilise le solveur SAT **Z3** pour trouver automatiquement des configurations stables selon les règles de survie/naissance. Les résultats sont exportés dans des fichiers `.txt` et peuvent être chargés dans la simulation via `Z3_displayer`.
