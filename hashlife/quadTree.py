from fonctionnement import *
from random import randint
from hashMechanism import *
from constantes import *

"""
class quadTree:
    def __init__(self, taille, unw, une, usw, use, lnw, lne, lsw, lse):
        self.taille = taille
        self.quadrants = [unw, une, usw, use, lnw, lne, lsw, lse]

    def __str__(self):
        return f"({self.taille}, {self.quadrants})"

    """


def init_quadTree(hashMechanism, taille):
    hashMechanism.add_hash((0, *[0]*8))
    hashMechanism.add_hash((0, *[1]*8))
    vides = [0]
    for i in range(taille):
        qt_id = (i+1, *[vides[-1] for _ in range(8)])
        hashMechanism.add_hash(qt_id)
        qt = hashMechanism.hash[qt_id]
        hashMechanism.resultats[qt] = qt
        vides.append(qt)
    hashMechanism.init2x2x2()
    return vides[-1]

def indice_pos(x, y, z, taille):
    milieu = 2**(taille-1)
    ind = 0
    if x>=milieu:
        ind += 1
        x -= milieu
    if y>=milieu:
        ind += 2
        y -= milieu
    if z>=milieu:
        ind += 4
        z -= milieu
    return (ind, (x, y, z))

def find(hashMechanism, qt, x, y, z):
    qt_id = hashMechanism.hash[qt]
    qt_taille = qt_id[0]
    qt_quadrants = qt_id[1:]
    if qt_taille==0: return qt

    ind, (x, y, z) = indice_pos(x, y, z, qt_taille)
    quadrant = qt_quadrants[ind]
    return find(hashMechanism, quadrant, x, y, z)
 
def replace(hashMechanism, qt, x, y, z, cell):
    qt_id = hashMechanism.hash[qt]
    taille = qt_id[0]
    quadrants = list(qt_id[1:])
    if x>=2**taille or y>=2**taille or z>=2**taille: print("pb")

    if taille==0: return cell
    ind, (x, y, z) = indice_pos(x, y, z, taille)
    quadrants[ind] = replace(hashMechanism, quadrants[ind], x, y, z, cell)

    res_id = (taille, *quadrants)
    hashMechanism.add_hash(res_id)
    res = hashMechanism.hash[res_id]
    return res

def affiche(hashMechanism, qt):
    qt_id = hashMechanism.hash[qt]
    taille = qt_id[0]
    quadrants = list(qt_id[1:])

    mat = [[' ' for _ in range(2**taille)] for _ in range(2**taille)]
    for y in range(2**taille):
        for x in range(2**taille):
            if find(hashMechanism, qt, x, y, 0)==1:
                mat[y][x]='*'
    for li in mat:
        print(','.join(li))


def remplissage_aleatoire(hashMechanism, qt, TAILLE, n):
    for _ in range(n):
        x = randint(0, TAILLE-1)
        y = randint(0, TAILLE-1)
        z = randint(0, TAILLE-1)
        qt = replace(hashMechanism, qt, x, y, z, 1)
    return qt

def list_displayer(hashMechanism, qd, name, taille, espacement, pos, TAILLE):
    li = [] 
    with open(name, "r+") as file:
        for line in file:
            li.append(int(line.strip()))
    file.close()
    x, y, z = pos

    for identifiant in li:
        for i in range(taille):
            for j in range(taille):
                state = identifiant&(1<<(i*taille+j))
                if state==0: continue
                qd = replace(hashMechanism, qd, x+i, y+j, z, 1)
                qd = replace(hashMechanism, qd, x+i, y+j, z+1, 1)
   
        if name=="generateur/ship.txt":
            z += taille

        x += taille*espacement
        if x>=TAILLE+pos[0]:
            x = pos[0]
            y += taille*espacement
    return qd

def preset(hashMechanism, qd, name):
    with open(name, "r") as file0:
        file = list(file0)
        for pos in file[0].strip().split():
            pos = list(map(int, pos[1:-1].split(',')))
            x, y, z = pos
            qd = replace(hashMechanism, qd, x, y, z, 1)
        file0.close()
    return qd

