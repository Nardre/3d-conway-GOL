from constante import *
from pyray import *
from time import time
from math import sin, pi

def display(camera, carte, developeur_mod=False):
    # Rendu
    begin_drawing()
    clear_background(BLACK)

    begin_mode_3d(camera)  # Activer le mode 3D
    draw_grid(15, 1)  # Dessiner une grille au sol
    draw_cube_wires(dv, TAILLE, TAILLE, TAILLE, RAYWHITE);
    # print(len(carte.cellules), len(carte.voisins))
    # print(len(carte.updates_cellules), len(carte.updates_voisins), '\n')


    if not developeur_mod:
        for pos, cell in carte.cellules.items():
            x, y, z = pos
            r = int((sin(x*0.1) * 0.5 + 0.5) *255)
            g = int((sin(y*0.1 + pi/3) * 0.5 + 0.5) * 255)
            b = int((sin(y*0.1 + pi/3 * 2) * 0.5 + 0.5) * 255)

            draw_cube(pos, 1, 1, 1, (r, g, b, 255))  # Cube au centre
            draw_cube_wires(pos, 1, 1, 1, BLACK);

    else:
        for pos, cell in carte.cellules.items():
            draw_cube(pos, 1, 1, 1, cell.color)  # Cube au centre
            draw_cube(pos, 1, 1, 1, RAYWHITE)  # Cube au centre
            draw_cube_wires(pos, 1, 1, 1, BLACK);

        for pos, cell in carte.voisins.items():
            if cell.color != GREEN: continue
            draw_cube(pos, 1, 1, 1, cell.color)  # Cube au centre
            draw_cube_wires(pos, 1, 1, 1, BLACK);

        for pos, cell in carte.forbiddens.items():
            draw_cube(pos, 1, 1, 1, cell.color)  # Cube au centre
            draw_cube_wires(pos, 1, 1, 1, RAYWHITE);

    cursor = list(map(int, (camera.target.x, camera.target.y, camera.target.z)))
    # draw_cube(cursor, 1, 1, 1, YELLOW)

    end_mode_3d()
    x, y, z = list(map(int, (camera.target.x, camera.target.y, camera.target.z)))
    """
    draw_text(f"Position: {x} {y} {z}", 10, 10, 20, RAYWHITE)
    draw_text("wasd ctrl space - shift to sprint", 10, 40, 20, RAYWHITE)
    draw_text("i for developper mod/placing mod", 10, 60, 20, RAYWHITE)
    draw_text("left/righr click to put/remove cell", 10, 80, 20, RAYWHITE)
    draw_text("y to put/remove forbidden birth", 10, 100, 20, RAYWHITE)
    draw_text("c to spawn space barrier", 10, 120, 20, RAYWHITE)
    draw_text("u to create wall (enter pos in terminal)", 10, 140, 20, RAYWHITE)
    draw_text("r to reset", 10, 160, 20, RAYWHITE)
    draw_text("b or n for next generation", 10, 180, 20, RAYWHITE)
    draw_text("h to save in preset file", 10, 200, 20, RAYWHITE)
    draw_text("k l for mouse", 10, 220, 20, RAYWHITE)
    draw_text("h to save in preset file", 10, 240, 20, RAYWHITE)
    draw_text("mid mouse button to zoom/dezoom", 10, 260, 20, RAYWHITE)
    draw_text("v to spawn primodial soup", 10, 280, 20, RAYWHITE)
    draw_text("try uncommenting RLE or preset in main.py - Nardre", 10, 300, 20, RAYWHITE)
    """
    end_drawing()

def reset(carte):
    carte.cellules = {}
    carte.voisins = {}
    carte.forbidens = {}
    carte.updates_cellules = {}
    carte.updates_voisins = {}

def add(camera, carte):
    x, y, z = list(map(int, (camera.target.x, camera.target.y, camera.target.z)))
    carte.ajoute_cellule(x, y, z)
    # carte.ajoute_cellule(x, y, z-1)

def delete(camera, carte):
    x, y, z = list(map(int, (camera.target.x, camera.target.y, camera.target.z)))
    carte.supprime_cellule(x, y, z)

def forbidden(camera, carte):
    x, y, z = list(map(int, (camera.target.x, camera.target.y, camera.target.z)))
    carte.forbidden_cellule(x, y, z)

def vert(camera, carte):
    x, y, z = list(map(int, (camera.target.x, camera.target.y, camera.target.z)))
    carte.vert_cellule(x, y, z)

def jaune(camera, carte):
    x, y, z = list(map(int, (camera.target.x, camera.target.y, camera.target.z)))
    carte.jaune_cellule(x, y, z)

def rouge(camera, carte):
    x, y, z = list(map(int, (camera.target.x, camera.target.y, camera.target.z)))
    carte.rouge_cellule(x, y, z)

def world_edit(carte):
    try:
        x1, y1, z1, x2, y2, z2 = list(map(int, input("Entrez x y z x y z\n").split()))
        x1, x2 = min(x1, x2), max(x1, x2)
        y1, y2 = min(y1, y2), max(y1, y2)
        z1, z2 = min(z1, z2), max(z1, z2)
        print(x1, x2, y1, y2, z1, z2)
    except:
        print("Mauvais input")
        raise
        return

    for x in range(x1, x2+1):
        for y in range(y1, y2+1):
            for z in range(z1, z2+1):
                carte.ajoute_cellule(x, y, z)
    print("success")

def enregistre(carte):
    name = "preset/" + str(int(time())) + ".txt"
    f = open(name, "w+")
    for cell in carte.cellules.values():
        x, y, z = cell.x, cell.y, cell.z
        f.write(f"({x},{y},{z}) ")
    f.write("\n")
    for cell in carte.forbiddens.values():
        x, y, z = cell.x, cell.y, cell.z
        f.write(f"({x},{y},{z}) ")
    f.close()

def preset(carte, name):
    with open(name, "r") as file0:
        file = list(file0)
        for pos in file[0].strip().split():
            pos = list(map(int, pos[1:-1].split(',')))
            x, y, z = pos
            carte.ajoute_cellule(x, y, z)

        if len(file)==1: return
        for pos in file[1].strip().split():
            pos = list(map(int, pos[1:-1].split(',')))
            x, y, z = pos
            carte.forbidden_cellule(x, y, z)
        file0.close()


def rond(carte, x, y, z):
    for dy in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            carte.ajoute_cellule(x+dx, y+dy, z)
    carte.supprime_cellule(x, y, z)

def bloc(carte, x, y, z):
    for dy in [0, 1]:
        for dx in [0, 1]:
            carte.ajoute_cellule(x+dx, y+dy, z-1)
            carte.ajoute_cellule(x+dx, y+dy, z)

def quarter(carte, x, y, z, mode, direction):
    X = [-1, 1, -1, 1]
    Y = [1, 1, -1, -1]
    D = [1, -1]

    # Quatre ronds
    for i in range(2):
        for j in range(2):
            rond(carte, x + X[mode] + 3 * i * X[mode], y + Y[mode] + 3 * j * Y[mode], z)

    # Deux lignes
    for i in range(2, 7):
        carte.ajoute_cellule(x + 6 * X[mode], y + (6 - i) * Y[mode], z)
        carte.ajoute_cellule(x + 6 * X[mode] - i * X[mode], y + 6 * Y[mode], z)

    # Quatre blocs
    c1 = -1 if mode in [0, 2] else 0
    c2 = -1 if mode in [2, 3] else 0

    bloc(carte, x + 7 * X[mode] + c1, y + 1 * Y[mode] + c2, z + 3)
    bloc(carte, x + 7 * X[mode] + c1, y + 1 * Y[mode] + c2, z - 2)
    bloc(carte, x + 1 * X[mode] + c1, y + 7 * Y[mode] + c2, z + 3)
    bloc(carte, x + 1 * X[mode] + c1, y + 7 * Y[mode] + c2, z - 2)

    # Corner
    for i in range(2):
        carte.ajoute_cellule(x + X[mode] * 5, y + Y[mode] * 6, 
                             z + (-1 - i) * D[direction])
        carte.ajoute_cellule(x + X[mode] * 6, y + Y[mode] * 5, 
                             z + (-1 - i) * D[direction])


    carte.ajoute_cellule(x + X[mode] * 6, y + Y[mode] * 6, z - 3 * D[direction])
    carte.ajoute_cellule(x + X[mode] * 5, y + Y[mode] * 6, z - 3 * D[direction])
    carte.ajoute_cellule(x + X[mode] * 6, y + Y[mode] * 5, z - 3 * D[direction])
    carte.ajoute_cellule(x + X[mode] * 5, y + Y[mode] * 5, z - 3 * D[direction])

def border(camera, carte, zoom, n, m):
    x = int(camera.target.x) 
    y = int(camera.target.y) 
    z = int(camera.target.z)


    # gauche
    quarter(carte, x, y + 1 + (n // 2 - 2) * 3, z, 0, 0)
    quarter(carte, x, y - (n // 2 - 2) * 3, z, 2, 0)

    for i in range(n - 2):
        rond(carte, x - 1, y - 1 + 3 * (n // 2 - 2) - 3 * i, z)
        rond(carte, x - 4, y - 1 + 3 * (n // 2 - 2) - 3 * i, z)

    for i in range((n - 4) * 3):
        carte.ajoute_cellule(x - 6, y - i + 3 * (n // 2 - 2), z)
        carte.ajoute_cellule(x - 6, y - i + 3 * (n // 2 - 2), z + 5)

    for i in range(n - 4):
        bloc(carte, x - 8, y + 3 * (n // 2 - 1) - 1 - i * 4, z - 2)
        bloc(carte, x - 8, y + 3 * (n // 2 - 1) - 1 - i * 4, z + 3)
        bloc(carte, x - 8, y + 3 * (n // 2 - 1) - 1 - i * 4, z + 8)

    # milieu
    for i in range(n):
        for j in range(m):
            rond(carte, x + 2 + 3 * j, y - 1 + 3 * n // 2 - 3 * i, z)

    for i in range(3 * m + 1):
        carte.ajoute_cellule(x + i, y + 1 + 3 * n // 2, z)
        carte.ajoute_cellule(x + i, y - 3 * n // 2, z)

    for i in range(m):
        bloc(carte, x + 2 + i * 3, y + 2 + 3 * n // 2, z + 3)
        bloc(carte, x + 2 + i * 3, y + 2 + 3 * n // 2, z - 2)
        bloc(carte, x + 2 + i * 3, y - 2 - 3 * n // 2, z + 3)
        bloc(carte, x + 2 + i * 3, y - 2 - 3 * n // 2, z - 2)

    # droite
    quarter(carte, x + 1 + m * 3, y + 1 + (n // 2 - 2) * 3, z, 1, 0)
    quarter(carte, x + 1 + m * 3, y - (n // 2 - 2) * 3, z, 3, 0)

    for i in range(n - 2):
        rond(carte, x - 1 + (m + 2) * 3, y - 1 + 3 * (n // 2 - 2) - 3 * i, z)
        rond(carte, x - 4 + (m + 2) * 3, y - 1 + 3 * (n // 2 - 2) - 3 * i, z)

    for i in range((n - 4) * 3):
        carte.ajoute_cellule(x - 2 + (m + 3) * 3, y - i + 3 * (n // 2 - 2), z)
        carte.ajoute_cellule(x - 2 + (m + 3) * 3, y - i + 3 * (n // 2 - 2), z+5)


    for i in range(n - 4):
        bloc(carte, x - 1 + (m + 3) * 3, y + 3 * (n // 2 - 1) - 1 - i * 4, z - 2)
        bloc(carte, x - 1 + (m + 3) * 3, y + 3 * (n // 2 - 1) - 1 - i * 4, z + 3)
        bloc(carte, x - 1 + (m + 3) * 3, y + 3 * (n // 2 - 1) - 1 - i * 4, z + 8)

    # pareil
    quarter(carte, x, y + 1 + (n // 2 - 2) * 3, z + 5, 0, 1)
    quarter(carte, x, y - (n // 2 - 2) * 3, z + 5, 2, 1)

    for i in range(n - 2):
        rond(carte, x - 1, y - 1 + 3 * (n // 2 - 2) - 3 * i, z + 5)
        rond(carte, x - 4, y - 1 + 3 * (n // 2 - 2) - 3 * i, z + 5)

    for i in range(n):
        for j in range(m):
            rond(carte, x + 2 + 3 * j, y - 1 + 3 * n // 2 - 3 * i, z + 5)

    for i in range(3 * m + 1):

        carte.ajoute_cellule(x + i, y + 1 + 3 * n // 2, z + 5)
        carte.ajoute_cellule(x + i, y - 3 * n // 2, z + 5)

    for i in range(m):
        bloc(carte, x + 2 + i * 3, y + 2 + 3 * n // 2, z + 8)
        bloc(carte, x + 2 + i * 3, y - 2 - 3 * n // 2, z + 8)

    quarter(carte, x + 1 + m * 3, y + 1 + (n // 2 - 2) * 3, z + 5, 1, 1)
    quarter(carte, x + 1 + m * 3, y - (n // 2 - 2) * 3, z + 5, 3, 1)

    for i in range(n - 2):
        rond(carte, x - 1 + (m + 2) * 3, y - 1 + 3 * (n // 2 - 2) - 3 * i, z + 5)
        rond(carte, x - 4 + (m + 2) * 3, y - 1 + 3 * (n // 2 - 2) - 3 * i, z + 5)


def RLE(carte, name):
    x0, y0, z0 = (0, 0, 0)
    ch = ""
    with open(name, "r+") as file:
        for line in file:
            ch += line.strip()
    file.close()

    carry = ""
    x, y = 0, 0
    for c in ch:
        if c=='$':
            if carry=="": carry=1
            y -= int(carry)
            x = 0
            carry = ""
        elif c=='b':
            if carry=="": carry=1
            x += int(carry)
            carry = ""
        elif c=='o':
            if carry=="": carry=1
            for _ in range(int(carry)):
                carte.ajoute_cellule(x0+x, y0+y, z0-1)
                carte.ajoute_cellule(x0+x, y0+y, z0)
                x += 1
            carry = ""
        else:
            carry += c

def list_displayer(carte, name, taille, espacement, pos, TAILLE):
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
                carte.ajoute_cellule(x+i, y+j, z) 
                carte.ajoute_cellule(x+i, y+j, z+1) 
        
        if name=="generateur/ship.txt":
            z += taille

        x += taille*espacement
        if x>=TAILLE+pos[0]:
            x = pos[0]
            y += taille*espacement
    
def Z3_displayer(carte, name, taille, espacement, pos0, TAILLE):
    li = []
    with open(name, "r+") as file:
        for line in file:
            li.append(line.strip().split(' '))
    file.close()
    x0, y0, z0 = pos0

    for structure in li[:2000]:
        for pos in structure:
            try:
                x, y, z = list(map(int, pos[1:-1].split(',')))
                carte.ajoute_cellule(x0+x, y0+y, z0+z) 
            except:
                pass
       
        x0 += taille*espacement
        if x0 >= TAILLE+pos0[0]:
            x0 = pos0[0]
            y0 += taille*espacement
