#!/bin/python3
from constante import *
from joueur import *
from carte import *
from cellule import *
from fonctionnement import *
from conway import *
import time


carte = Carte(regle=(5, 7, 6, 6))
for k in range(0, 66, 5):
    carte.remplissage_aleatoire(64, (k)**3)
    # list_displayer(carte, "generateur/nonstable.txt", 5, 3, (0, 0, 0), 70)
    #preset(carte, "preset/calculnonstable.txt")


    # print(len(carte.cellules), len(carte.voisins))
    # print(len(carte.updates_cellules), len(carte.updates_voisins))

    start = time.time()
    for i in range(1000):
        conway3(carte)
    end = time.time()
    
    print(f"{k**3}: Temps écoulé :", end - start, "secondes")


