import time
dxyz = [(-1, -1, -1), (-1, -1, 0), (-1, -1, 1), (-1, 0, -1), (-1, 0, 0), (-1, 0, 1), (-1, 1, -1), (-1, 1, 0), (-1, 1, 1), (0, -1, -1), (0, -1, 0), (0, -1, 1), (0, 0, -1), (0, 0, 1), (0, 1, -1), (0, 1, 0), (0, 1, 1), (1, -1, -1), (1, -1, 0), (1, -1, 1), (1, 0, -1), (1, 0, 0), (1, 0, 1), (1, 1, -1), (1, 1, 0), (1, 1, 1)]

def valid(carte, i, j, k):
    i = i%TAILLE
    j = j%TAILLE
    k = k%TAILLE
    return carte[i][j][k] & 1

def rules(carte, i, j, k, total):
    if carte[i][j][k] & 1 and total < 5:
        carte[i][j][k] = 1

    elif carte[i][j][k] & 1 and 5 <= total <= 7:
        carte[i][j][k] = 3

    elif carte[i][j][k] & 1 and total > 7:
        carte[i][j][k] = 1

    elif carte[i][j][k] == 0 and total == 6:
        carte[i][j][k] = 2

def conway(carte):
    # Étape 1 : calcul des nouveaux états
    for i in range(TAILLE):
        for j in range(TAILLE):
            for k in range(TAILLE):
                total = 0
                for (di, dj, dk) in dxyz:
                    total += valid(carte, i+di, j+dj, k+dk)
                rules(carte, i, j, k, total)

    # Étape 2 : mise à jour des états
    for i in range(TAILLE):
        for j in range(TAILLE):
            for k in range(TAILLE):
                carte[i][j][k] >>= 1

def init_carte(carte, number, taille):
    dec = TAILLE // 2 - taille // 2
    for i in range(taille):
        for j in range(taille):
            state = number & (1 << (i * taille + j))
            val = 1 if state != 0 else 0
            carte[i + dec][j + dec][0 + dec] = val
            carte[i + dec][j + dec][1 + dec] = val


if __name__ == "__main__":

    for i in range(0, 65, 5):
        TAILLE = i
        carte = [[[0 for _ in range(TAILLE)] \
                     for _ in range(TAILLE)] for _ in range(TAILLE)]

        init_carte(carte, (TAILLE//2)**3, TAILLE)
        start = time.time()
        for _ in range(1000):
            conway(carte)
        end = time.time()
        print(f"{i}: Temps d'exécution : {end - start:.6f} secondes")


