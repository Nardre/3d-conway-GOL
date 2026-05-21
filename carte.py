from pyray import *
from cellule import *
from constante import *
from random import randint

class Carte:
    def __init__(self, regle=(5, 7, 6, 6)):
        self.cellules = {}
        self.voisins = {}
        self.regle = regle
        self.forbiddens = {}
        
        self.updates_cellules = {}
        self.updates_voisins = {}
    
    def remplissage_aleatoire(self, TAILLE, n):
        TAILLE = TAILLE//2

        for _ in range(n):
            x = randint(-TAILLE, TAILLE)
            y = randint(-TAILLE, TAILLE)
            z = randint(-TAILLE, TAILLE)
            if (x, y, z) in self.cellules: continue
            self.ajoute_cellule(x, y, z)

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
        self.updates_cellules[(x, y, z)] = cell
        if (x, y, z) in self.voisins: self.voisins.pop((x, y, z))
        if (x, y, z) in self.updates_voisins: self.updates_voisins.pop((x, y, z))

        # chaque voisins 
        for (dx, dy, dz) in dxyz:
            # vivante
            if (x+dx, y+dy, z+dz) in self.cellules:
                cell = self.cellules[(x+dx, y+dy, z+dz)]
                cell.voisin += 1
                if not (EL<=cell.voisin<=EU): cell.color = RED
                else: cell.color = RAYWHITE
                self.updates_cellules[(x+dx, y+dy, z+dz)] = cell
            # mort
            elif (x+dx, y+dy, z+dz) in self.voisins:
                cell = self.voisins[(x+dx, y+dy, z+dz)]
                cell.voisin += 1
                if FL<=cell.voisin<=FU: cell.color = GREEN
                else: cell.color = BLACK
                self.updates_voisins[(x+dx, y+dy, z+dz)] = cell
            # ajouter les voisins
            else:
                cell = Cellule(x+dx, y+dy, z+dz, etat=False, voisin=1, color=BLACK)
                self.voisins[(x+dx, y+dy, z+dz)] = cell
                self.updates_voisins[(x+dx, y+dy, z+dz)] = cell

    def supprime_cellule(self, x, y, z):
        EL, EU, FL, FU = self.regle
        # n'existe pas
        if (x, y, z) not in self.cellules: return

        # on retire et ajoute
        total = self.cellules[(x, y, z)].voisin
        if total != 0: 
            cell = Cellule(x, y, z, etat=False, voisin=total, color=BLACK)
            if FL<=cell.voisin<=FU: cell.color = GREEN
            self.voisins[(x, y, z)] = cell
            self.updates_voisins[(x, y, z)] = cell

        self.cellules.pop((x, y, z))
        if (x, y, z) in self.updates_cellules: 
            self.updates_cellules.pop((x, y, z))

        # chaque voisins
        for (dx, dy, dz) in dxyz:
            # vivant
            if (x+dx, y+dy, z+dz) in self.cellules:
                cell = self.cellules[(x+dx, y+dy, z+dz)]
                cell.voisin -= 1
                if not (EL<=cell.voisin<=EU): cell.color = RED
                else: cell.color = RAYWHITE
                self.updates_cellules[(x+dx, y+dy, z+dz)] = cell

            # mort
            elif (x+dx, y+dy, z+dz) in self.voisins:
                cell = self.voisins[(x+dx, y+dy, z+dz)]
                cell.voisin -= 1
                if cell.voisin==0:
                    self.voisins.pop((x+dx, y+dy, z+dz))
                    if (x+dx, y+dy, z+dz) in self.updates_voisins:
                        self.updates_voisins.pop((x+dx, y+dy, z+dz))
                elif FL<=cell.voisin<=FU: cell.color = GREEN
                else: cell.color=BLACK
                if cell.voisin!=0:
                    self.updates_voisins[(x+dx, y+dy, z+dz)] = cell

    def forbidden_cellule(self, x, y, z):
        if (x, y, z) not in self.forbiddens:
            self.forbiddens[(x, y, z)] = Cellule(x, y, z, etat=False, color=BLACK)
        else:
            self.forbiddens.pop((x, y, z))

    def vert_cellule(self, x, y, z):
        if (x, y, z) not in self.vert:
            self.vert[(x, y, z)] = Cellule(x, y, z, etat=False, color=GREEN)
        else:
            self.vert.pop((x, y, z))

    def jaune_cellule(self, x, y, z):
        if (x, y, z) not in self.jaune:
            self.jaune[(x, y, z)] = Cellule(x, y, z, etat=False, color=YELLOW)
        else:
            self.jaune.pop((x, y, z))

    def rouge_cellule(self, x, y, z):
        if (x, y, z) not in self.rouge:
            self.rouge[(x, y, z)] = Cellule(x, y, z, etat=False, color=RED)
        else:
            self.rouge.pop((x, y, z))


