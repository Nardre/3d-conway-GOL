#!/bin/python3
from fonctionnement import *
from hashMechanism import *
from quadTree import *
import time

if __name__ == "__main__":
    rules = (5, 7, 6, 6)
    hashMechanism = hashMechanism(rules)
    TAILLE = 7
    k = 72
    
    root = init_quadTree(hashMechanism, TAILLE)
    # root = remplissage_aleatoire(hashMechanism, root, 2**TAILLE, (k//2)**3)
    root = remplissage_aleatoire(hashMechanism, root, 2**TAILLE, (2**(TAILLE-1))**3)

    start = time.time()
    for i in range(1000):
        root = conway(hashMechanism, root)
    end = time.time()
    print(f"{2**TAILLE}: Temps écoulé :", end - start, "secondes")



