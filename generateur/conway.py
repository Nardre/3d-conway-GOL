from pyray import *
from cellule import *
from constante import *

def conway(carte):
    to_remove = []
    to_add = []
    to_update = {}
    EL, EU, FL, FU = carte.regle

    # en vie et meurt
    for (x, y, z), cell in carte.cellules.items():
        if not (EL<=cell.voisin<=EU):
            to_remove.append((x, y, z))
            for (dx, dy, dz) in dxyz:
                voisin = (x+dx, y+dy, z+dz)
                if voisin not in to_update: to_update[voisin] = 0
                to_update[voisin] -= 1

    # mort et nait
    for (x, y, z), cell in carte.voisins.items():
        if FL<=cell.voisin<=FU:
            to_add.append((x, y, z))
            for (dx, dy, dz) in dxyz:
                voisin = (x+dx, y+dy, z+dz)
                if voisin not in to_update: to_update[voisin] = 0
                to_update[voisin] += 1

    # retirer les morts
    for (x, y, z) in to_remove:
        total = carte.cellules[(x, y, z)].voisin
        carte.cellules.pop((x, y, z))
        if total != 0:
            cell = Cellule(x, y, z, etat=False, voisin=total, color=BLACK)
            if FL<=cell.voisin<=FU: cell.color = GREEN
            carte.voisins[(x, y, z)] = cell


    # ajouter les naissances
    for pos in to_add:
        x, y, z = pos
        total = carte.voisins[pos].voisin
        # color
        carte.cellules[pos] = Cellule(x, y, z, voisin=total, color=YELLOW)
        carte.voisins.pop(pos)

    for pos in to_add:
        x, y, z = pos
        for (dx, dy, dz) in dxyz:
            voisin = (x+dx, y+dy, z+dz)
            if voisin not in carte.voisins and voisin not in carte.cellules: 
                carte.voisins[voisin] = Cellule(x+dx, y+dy, z+dz, etat=False, \
                                                color=PURPLE)

    # mise a jour des voisins
    for pos, carry in to_update.items():
        if pos in carte.cellules:
            carte.cellules[pos].voisin += carry
            # color

        elif pos in carte.voisins:
            carte.voisins[pos].voisin += carry

    for pos in to_update.keys():
        if pos in carte.voisins and carte.voisins[pos].voisin==0:
            carte.voisins.pop(pos)
    # color

    # mise a jour des couleurs
    carte.maj_color()

def minmax(xyzminmax, pos):
    x, y, z = pos
    xyzminmax[0] = min(xyzminmax[0], x)
    xyzminmax[1] = min(xyzminmax[1], y)
    xyzminmax[2] = min(xyzminmax[2], z)
    xyzminmax[3] = max(xyzminmax[3], x)
    xyzminmax[4] = max(xyzminmax[4], y)
    xyzminmax[5] = max(xyzminmax[5], z)

def conway2(carte):
    to_remove = []
    to_add = []
    EL, EU, FL, FU = carte.regle
    total = [0, 0]
    xyzminmax = [float("inf"), float("inf"), float("inf"), \
                 float("-inf"), float("-inf"), float("-inf")]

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
        carte.ajoute_cellule(*pos)

    for (x, y, z) in carte.cellules.keys():
        total[1] += abs(x) + abs(y) + abs(z)

    return total
