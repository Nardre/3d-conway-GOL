from pyray import *
from cellule import *
from constante import *

def conway2(carte):
    to_remove = []
    to_add = []
    EL, EU, FL, FU = carte.regle
    total = [0, 0]

    for pos, cell in carte.cellules.items():
        if not (EL<=cell.voisin<=EU):
            to_remove.append(pos)
            total[0] += 1

    for pos, cell in carte.voisins.items():
        if FL<=cell.voisin<=FU:
            to_add.append(pos)
            total[0] += 1

    for pos in to_remove:
        carte.supprime_cellule(*pos)

    for pos in to_add:
        if pos in carte.forbiddens: continue
        carte.ajoute_cellule(*pos)

    return total

def conway3(carte):
    to_remove = []
    to_add = []
    EL, EU, FL, FU = carte.regle

    updates_cellules = carte.updates_cellules.copy()
    updates_voisins = carte.updates_voisins.copy()
    carte.updates_cellules = {}
    carte.updates_voisins = {}

    for pos, cell in updates_cellules.items():
        if not (EL<=cell.voisin<=EU):
            to_remove.append(pos)

    for pos, cell in updates_voisins.items():
        if FL<=cell.voisin<=FU:
            to_add.append(pos)

    for pos in to_remove:
        carte.supprime_cellule(*pos)

    for pos in to_add:
        if pos in carte.forbiddens: continue
        carte.ajoute_cellule(*pos)
