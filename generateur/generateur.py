from cellule import *
from constante import *
from fonctionnement import *
from conway import *
from carte import *

def init_carte(identifiant, taille):
    carte = Carte(regle=(5, 7, 6, 6))
    for i in range(taille):
        for j in range(taille):
            state = identifiant&(1<<(i*taille+j))
            if state==0: continue
            carte.ajoute_cellule(i, j, 0)
            carte.ajoute_cellule(i, j, 1)
    return carte

def is_stable(carte):
    for _ in range(20):
        conway2(carte)
    if conway2(carte)[0]==0: return 1
    for _ in range(500):
        conway2(carte)

    if conway2(carte)[1]>=200:
        return 2
    else:
        return 0

if __name__ == "__main__":
    li = []
    with open("identifiant.txt", "r+") as file:
        for line in file: 
            li.append(int(line.strip()))
    file.close()

    taille = 5
    stable = []
    nonstable = []
    ship = []
    for identifiant in li:
        carte = init_carte(identifiant, taille)
        print(identifiant, is_stable(carte))
        res = is_stable(carte)
        if res==1:
            stable.append(identifiant)
        elif res==0:
            nonstable.append(identifiant)
        else:
            ship.append(identifiant)
    print(stable)
    print(nonstable)
    print(ship)


