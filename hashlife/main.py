#!/bin/python3
from fonctionnement import *
from hashMechanism import *
from quadTree import *
import time

if __name__ == "__main__":
    rules = (5, 7, 6, 6)
    hashMechanism = hashMechanism(rules)
    k = 7
    m = 2**(k-1)
    root = init_quadTree(hashMechanism, k)
    root = preset(hashMechanism, root, "../preset/calculnonstable.txt")
    """

    root = replace(hashMechanism, root, 0, 6, 0, 1)
    root = replace(hashMechanism, root, 1, 5, 0, 1)
    root = replace(hashMechanism, root, 2, 5, 0, 1)
    root = replace(hashMechanism, root, 2, 6, 0, 1)
    root = replace(hashMechanism, root, 2, 7, 0, 1)

    root = replace(hashMechanism, root, 0, 6, 1, 1)
    root = replace(hashMechanism, root, 1, 5, 1, 1)
    root = replace(hashMechanism, root, 2, 5, 1, 1)
    root = replace(hashMechanism, root, 2, 6, 1, 1)
    root = replace(hashMechanism, root, 2, 7, 1, 1)
    print(root, hashMechanism.hash[root])
    affiche(hashMechanism, root)
    print()
    for _ in range(20):
        root = conway(hashMechanism, root)
        affiche(hashMechanism, root)
        print()
    # root = preset(hashMechanism, root, "../preset/calculnonstable.txt")

    # root = remplissage_aleatoire(hashMechanism, root, 2**k, (2**(k-1))**3)
    # root = preset(hashMechanism, root, "../preset/calculnonstable.txt")
    """
    print(len(hashMechanism.resultats))
    temps = []
    for i in range(100):
        start = time.time()
        root = conway(hashMechanism, root)
        end = time.time()
        temps.append(end-start)
        print(root, hashMechanism.hash[root])
    end = time.time()
    print(len(hashMechanism.resultats))
    print(temps)


# [12.676810503005981, 10.689345836639404, 7.565414190292358, 7.549804210662842, 7.543519973754883, 7.54859185218811, 7.152557373046875e-06, 1.1920928955078125e-06, 1.6689300537109375e-06, 2.384185791015625e-06, 1.9073486328125e-06, 2.6226043701171875e-06, 1.1920928955078125e-06, 1.9073486328125e-06, 1.6689300537109375e-06, 1.6689300537109375e-06, 1.6689300537109375e-06, 1.6689300537109375e-06, 7.152557373046875e-07, 2.1457672119140625e-06]

"""
262
2855 (7, 2794, 7, 2854, 7, 7, 7, 7, 7)
3351 (7, 3309, 7, 1747, 7, 7, 7, 7, 7)
3356 (7, 3355, 7, 2854, 7, 7, 7, 7, 7)
3359 (7, 3358, 7, 1747, 7, 7, 7, 7, 7)
3362 (7, 3361, 7, 2854, 7, 7, 7, 7, 7)
2110 (7, 2109, 7, 1747, 7, 7, 7, 7, 7)
2855 (7, 2794, 7, 2854, 7, 7, 7, 7, 7)
3351 (7, 3309, 7, 1747, 7, 7, 7, 7, 7)
3356 (7, 3355, 7, 2854, 7, 7, 7, 7, 7)
3359 (7, 3358, 7, 1747, 7, 7, 7, 7, 7)
3362 (7, 3361, 7, 2854, 7, 7, 7, 7, 7)
2110 (7, 2109, 7, 1747, 7, 7, 7, 7, 7)
2855 (7, 2794, 7, 2854, 7, 7, 7, 7, 7)
3351 (7, 3309, 7, 1747, 7, 7, 7, 7, 7)
3356 (7, 3355, 7, 2854, 7, 7, 7, 7, 7)
3359 (7, 3358, 7, 1747, 7, 7, 7, 7, 7)
3362 (7, 3361, 7, 2854, 7, 7, 7, 7, 7)
2110 (7, 2109, 7, 1747, 7, 7, 7, 7, 7)
2855 (7, 2794, 7, 2854, 7, 7, 7, 7, 7)
3351 (7, 3309, 7, 1747, 7, 7, 7, 7, 7)
492
"""
