from pyray import *
from cellule import *
from constante import *
from random import randint

class Carte:
    def __init__(self, regle=(5, 7, 6, 6)):
        self.cellules = {}
        self.voisins = {}
        self.regle = regle
    
    def remplissage_aleatoire(self, TAILLE, n):
        TAILLE = TAILLE//2

        for _ in range(n):
            x = randint(-TAILLE, TAILLE)
            y = randint(-TAILLE, TAILLE)
            z = randint(-TAILLE, TAILLE)
            if (x, y, z) in self.cellules: continue
            self.cellules[(x, y, z)] = Cellule(x, y, z)

        self.maj_voisins()
        self.maj_voisin()
        self.maj_color()

       
    def maj_voisins(self):
        for (x, y, z), cell in self.cellules.items():
            # chaque voisins
            for (dx, dy, dz) in dxyz:
                voisin = (x+dx, y+dy, z+dz)
                if voisin in self.cellules: continue
                if voisin in self.voisins: continue
                self.voisins[voisin] = \
                        Cellule(x+dx, y+dy, z+dz, etat=False, color=BLACK)

    def maj_voisin(self):
        for (x, y, z), cell in self.cellules.items():
            for (dx, dy, dz) in dxyz:
                voisin = (x+dx, y+dy, z+dz)
                if voisin in self.cellules:
                    cell.voisin += 1

        for (x, y, z), cell in self.voisins.items():
            for (dx, dy, dz) in dxyz:
                voisin = (x+dx, y+dy, z+dz)
                if voisin in self.cellules:
                    cell.voisin += 1

    def maj_color(self):
        EL, EU, FL, FU = self.regle
        for (x, y, z), cell in self.cellules.items():
            if not (EL<=cell.voisin<=EU): cell.color = RED
            else: cell.color=RAYWHITE

        for (x, y, z), cell in self.voisins.items():
            if FL<=cell.voisin<=FU: cell.color = GREEN
            else: cell.color=BLACK

    def ajoute_cellule(self, x, y, z):
        EL, EU, FL, FU = self.regle
        # la cellule existe deja
        if (x, y, z) in self.cellules: return
        
        cell = Cellule(x, y, z)
        # on compte les voisins et change la couleure
        for (dx, dy, dz) in dxyz:
            if (x+dx, y+dy, z+dz) in self.cellules: cell.voisin += 1
        if not (EL<=cell.voisin<=EU): cell.color = RED

        # on ajoute la cellule et retire
        self.cellules[(x, y, z)] = cell
        if (x, y, z) in self.voisins: self.voisins.pop((x, y, z))

        # chaque voisins 
        for (dx, dy, dz) in dxyz:
            # vivante
            if (x+dx, y+dy, z+dz) in self.cellules:
                cell = self.cellules[(x+dx, y+dy, z+dz)]
                cell.voisin += 1
                if not (EL<=cell.voisin<=EU): cell.color = RED
                else: cell.color = RAYWHITE
            # mort
            elif (x+dx, y+dy, z+dz) in self.voisins:
                cell = self.voisins[(x+dx, y+dy, z+dz)]
                cell.voisin += 1
                if FL<=cell.voisin<=FU: cell.color = GREEN
                else: cell.color = BLACK
            # ajouter les voisins
            else:
                self.voisins[(x+dx, y+dy, z+dz)] = Cellule(x+dx, y+dy, z+dz, \
                                                    etat=False, voisin=1, color=BLACK)

    def supprime_cellule(self, x, y, z):
        EL, EU, FL, FU = self.regle
        # n'existe pas
        if (x, y, z) not in self.cellules: return
        # on retire et ajoute
        self.cellules.pop((x, y, z))
        total = 0
        for (dx, dy, dz) in dxyz:
            if (x+dx, y+dy, z+dz) in self.cellules: total += 1
        if total != 0: 
            cell = Cellule(x, y, z, etat=False, voisin=total, color=BLACK)
            if FL<=cell.voisin<=FU: cell.color = GREEN
            self.voisins[(x, y, z)] = cell

        # chaque voisins
        for (dx, dy, dz) in dxyz:
            # vivant
            if (x+dx, y+dy, z+dz) in self.cellules:
                cell = self.cellules[(x+dx, y+dy, z+dz)]
                cell.voisin -= 1
                if not (EL<=cell.voisin<=EU): cell.color = RED
                else: cell.color = RAYWHITE

            # mort
            elif (x+dx, y+dy, z+dz) in self.voisins:
                cell = self.voisins[(x+dx, y+dy, z+dz)]
                cell.voisin -= 1
                if cell.voisin==0:
                    self.voisins.pop((x+dx, y+dy, z+dz))
                elif FL<=cell.voisin<=FU: cell.color = GREEN
                else: cell.color = BLACK

    def reset(self):
        self.cellules = {} 
        self.voisins = {} 

