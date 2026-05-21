from pyray import *

class Cellule:
    def __init__(self, x, y, z, etat=True, voisin=0, color=RAYWHITE):
        self.etat = etat
        self.voisin = voisin
        self.color = color
        self.x = x
        self.y = y
        self.z = z

