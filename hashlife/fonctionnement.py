from constantes import *
from hashMechanism import *
from constantes import *

def count_voisins(hashMechanism, qt, pos):
    x, y, z = pos
    total = 0
    taille = 2**hashMechanism.hash[qt][0]

    for (dx, dy, dz) in dxyz:
        if x+dx<0 or y+dy<0 or z+dz<0 or \
           x+dx>=taille or y+dy>=taille or z+dz>=taille: continue
        if find(hashMechanism, qt, x+dx, y+dy, z+dz)==1:
            total += 1
    return total

def update(hashMechanism, qt, pos, to_update):
    if pos in to_update: return
    EL, EU, FL, FU = hashMechanism.rules
    cell = find(hashMechanism, qt, *pos)
    total = count_voisins(hashMechanism, qt, pos)

    # mort
    if cell==0:
        if FL<=total<=FU: to_update[pos] = 1
        else: to_update[pos] = 0

    # en vie
    if cell==1:
        if not(EL<=total<=EU): to_update[pos] = 0
        else: to_update[pos] = 1

    

def conway(hashMechanism, qt):
    qt_id = hashMechanism.hash[qt]
    taille = qt_id[0]
    quadrants = list(qt_id[1:])

    if qt in hashMechanism.resultats or taille<2:
        return hashMechanism.resultats[qt]

    cote = 2**taille
    milieu = cote//2

    to_update = {}

    for i in range(milieu-1):
        for j in range(milieu-1):
            # 1 2
            if quadrants[0]>taille or quadrants[1]>taille:
                pos = (milieu-1, i, j)
                update(hashMechanism, qt, pos, to_update)
                pos = (milieu, i, j)
                update(hashMechanism, qt, pos, to_update)

            # 1 3
            if quadrants[0]>taille or quadrants[2]>taille:
                pos = (i, milieu-1, j)
                update(hashMechanism, qt, pos, to_update)
                pos = (i, milieu, j)
                update(hashMechanism, qt, pos, to_update)

            # 1 5
            if quadrants[0]>taille or quadrants[4]>taille:
                pos = (i, j, milieu-1)
                update(hashMechanism, qt, pos, to_update)
                pos = (i, j, milieu)
                update(hashMechanism, qt, pos, to_update)

            # 2 4
            if quadrants[1]>taille or quadrants[3]>taille:
                pos = (milieu+1 +i, milieu-1, j)
                update(hashMechanism, qt, pos, to_update)
                pos = (milieu+1 +i, milieu, j)
                update(hashMechanism, qt, pos, to_update)

            # 2 6
            if quadrants[1]>taille or quadrants[5]>taille:
                pos = (milieu+1 +i, j, milieu-1)
                update(hashMechanism, qt, pos, to_update)
                pos = (milieu+1 +i, j, milieu)
                update(hashMechanism, qt, pos, to_update)

            # 3 4 
            if quadrants[2]>taille or quadrants[3]>taille:
                pos = (milieu-1, milieu+1 +i, j)
                update(hashMechanism, qt, pos, to_update)
                pos = (milieu, milieu+1 +i, j)
                update(hashMechanism, qt, pos, to_update)

            # 3 7
            if quadrants[2]>taille or quadrants[6]>taille:
                pos = (i, milieu+1 +j, milieu-1)
                update(hashMechanism, qt, pos, to_update)
                pos = (i, milieu+1 +j, milieu)
                update(hashMechanism, qt, pos, to_update)

            # 4 8
            if quadrants[3]>taille or quadrants[7]>taille:
                pos = (milieu+1 +i, milieu+1 +j, milieu-1)
                update(hashMechanism, qt, pos, to_update)
                pos = (milieu+1 +i, milieu+1 +j, milieu)
                update(hashMechanism, qt, pos, to_update)

            # 5 6
            if quadrants[4]>taille or quadrants[5]>taille:
                pos = (milieu-1, i, milieu+1 +j)
                update(hashMechanism, qt, pos, to_update)
                pos = (milieu, i, milieu+1 +j)
                update(hashMechanism, qt, pos, to_update)

            # 5 7
            if quadrants[4]>taille or quadrants[6]>taille:
                pos = (i, milieu-1, milieu+1 +j)
                update(hashMechanism, qt, pos, to_update)
                pos = (i, milieu, milieu+1 +j)
                update(hashMechanism, qt, pos, to_update)

            # 6 8
            if quadrants[5]>taille or quadrants[7]>taille:
                pos = (milieu+1 +i, milieu-1, milieu+1 +j)
                update(hashMechanism, qt, pos, to_update)
                pos = (milieu+1 +i, milieu, milieu+1 +j)
                update(hashMechanism, qt, pos, to_update)

            # 7 8
            if quadrants[6]>taille or quadrants[7]>taille:
                pos = (milieu-1, milieu+1 +i, milieu+1 +j)
                update(hashMechanism, qt, pos, to_update)
                pos = (milieu, milieu+1 +i, milieu+1 +j)
                update(hashMechanism, qt, pos, to_update)
    
    for i in range(milieu-1):
        # 1 2 3 4
        pos = (milieu-1, milieu-1, i)
        update(hashMechanism, qt, pos, to_update)
        pos = (milieu, milieu-1, i)
        update(hashMechanism, qt, pos, to_update)
        pos = (milieu-1, milieu, i)
        update(hashMechanism, qt, pos, to_update)
        pos = (milieu, milieu, i)
        update(hashMechanism, qt, pos, to_update)

        # 5 6 7 8
        pos = (milieu-1, milieu-1, milieu+1+i)
        update(hashMechanism, qt, pos, to_update)
        pos = (milieu, milieu-1, milieu+1+i)
        update(hashMechanism, qt, pos, to_update)
        pos = (milieu-1, milieu, milieu+1+i)
        update(hashMechanism, qt, pos, to_update)
        pos = (milieu, milieu, milieu+1+i)
        update(hashMechanism, qt, pos, to_update)

        # 1 3 5 7
        pos = (i, milieu-1, milieu-1)
        update(hashMechanism, qt, pos, to_update)
        pos = (i, milieu-1, milieu)
        update(hashMechanism, qt, pos, to_update)
        pos = (i, milieu, milieu-1)
        update(hashMechanism, qt, pos, to_update)
        pos = (i, milieu, milieu)
        update(hashMechanism, qt, pos, to_update)

        # 2 4 6 8
        pos = (milieu+1+i, milieu-1, milieu-1)
        update(hashMechanism, qt, pos, to_update)
        pos = (milieu+1+i, milieu-1, milieu)
        update(hashMechanism, qt, pos, to_update)
        pos = (milieu+1+i, milieu, milieu-1)
        update(hashMechanism, qt, pos, to_update)
        pos = (milieu+1+i, milieu, milieu)
        update(hashMechanism, qt, pos, to_update)

        # 1 2 5 6
        pos = (milieu-1, i, milieu-1)
        update(hashMechanism, qt, pos, to_update)
        pos = (milieu-1, i, milieu)
        update(hashMechanism, qt, pos, to_update)
        pos = (milieu, i, milieu-1)
        update(hashMechanism, qt, pos, to_update)
        pos = (milieu, i, milieu)
        update(hashMechanism, qt, pos, to_update)

        # 3 4 7 8 
        pos = (milieu-1, milieu+1+i, milieu-1)
        update(hashMechanism, qt, pos, to_update)
        pos = (milieu-1, milieu+1+i, milieu)
        update(hashMechanism, qt, pos, to_update)
        pos = (milieu, milieu+1+i, milieu-1)
        update(hashMechanism, qt, pos, to_update)
        pos = (milieu, milieu+1+i, milieu)
        update(hashMechanism, qt, pos, to_update)
        

    # 1 2 3 4 5 6 7 8
    pos = (milieu-1, milieu-1, milieu-1)
    update(hashMechanism, qt, pos, to_update)
    pos = (milieu-1, milieu-1, milieu)
    update(hashMechanism, qt, pos, to_update)

    pos = (milieu, milieu-1, milieu-1)
    update(hashMechanism, qt, pos, to_update)
    pos = (milieu, milieu-1, milieu)
    update(hashMechanism, qt, pos, to_update)

    pos = (milieu-1, milieu, milieu-1)
    update(hashMechanism, qt, pos, to_update)
    pos = (milieu-1, milieu, milieu)
    update(hashMechanism, qt, pos, to_update)

    pos = (milieu, milieu, milieu-1)
    update(hashMechanism, qt, pos, to_update)
    pos = (milieu, milieu, milieu)
    update(hashMechanism, qt, pos, to_update)

    """
    for i in range(cote):
        for j in range(cote):
            pos = (milieu-1, i, j)
            update(hashMechanism, qt, pos, to_update)
            pos = (milieu, i, j)
            update(hashMechanism, qt, pos, to_update)
            pos = (i, milieu-1, j)
            update(hashMechanism, qt, pos, to_update)
            pos = (i, milieu, j)
            update(hashMechanism, qt, pos, to_update)
            pos = (i, j, milieu-1)
            update(hashMechanism, qt, pos, to_update)
            pos = (i, j, milieu)
            update(hashMechanism, qt, pos, to_update)
    """


    for i in range(8):
        quadrants[i] = conway(hashMechanism, quadrants[i])

    res_id = (taille, *quadrants)
    hashMechanism.add_hash(res_id)
    res = hashMechanism.hash[res_id]

    for (x, y, z), cell in to_update.items():
        res = replace(hashMechanism, res, x, y, z, cell)

    hashMechanism.resultats[qt] = res
    return res

    

def conway(hashMechanism, qt):
    qt_id = hashMechanism.hash[qt]
    taille = qt_id[0]
    quadrants = list(qt_id[1:])

    if qt in hashMechanism.resultats or taille<2:
        return hashMechanism.resultats[qt]

    cote = 2**taille
    milieu = cote//2

    to_update = {}


    for i in range(cote):
        for j in range(cote):
            pos = (milieu-1, i, j)
            update(hashMechanism, qt, pos, to_update)
            pos = (milieu, i, j)
            update(hashMechanism, qt, pos, to_update)
            pos = (i, milieu-1, j)
            update(hashMechanism, qt, pos, to_update)
            pos = (i, milieu, j)
            update(hashMechanism, qt, pos, to_update)
            pos = (i, j, milieu-1)
            update(hashMechanism, qt, pos, to_update)
            pos = (i, j, milieu)
            update(hashMechanism, qt, pos, to_update)

    for i in range(8):
        quadrants[i] = conway(hashMechanism, quadrants[i])

    res_id = (taille, *quadrants)
    hashMechanism.add_hash(res_id)
    res = hashMechanism.hash[res_id]

    for (x, y, z), cell in to_update.items():
        res = replace(hashMechanism, res, x, y, z, cell)

    hashMechanism.resultats[qt] = res
    return res

