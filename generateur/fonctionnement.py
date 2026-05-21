from constante import *
from pyray import *

def display(camera, carte, developeur_mod=False):
    # Rendu
    begin_drawing()
    clear_background(BLACK)

    begin_mode_3d(camera)  # Activer le mode 3D
    draw_grid(15, 1)  # Dessiner une grille au sol
   
    if not developeur_mod:
        for pos, cell in carte.cellules.items():
            x, y, z = pos
            color = list(map(lambda x: (x+TAILLE*2)%256, pos))
            draw_cube(pos, 1, 1, 1, color)  # Cube au centre
            draw_cube_wires(pos, 1, 1, 1, BLACK);

    else:
        for pos, cell in carte.cellules.items():
            if pos in carte.voisins: print("pb1")
            draw_cube(pos, 1, 1, 1, cell.color)  # Cube au centre
            draw_cube_wires(pos, 1, 1, 1, BLACK);

        for pos, cell in carte.voisins.items():
            if pos in carte.cellules: print("pb2", pos)
            if cell.color != GREEN: continue
            draw_cube(pos, 1, 1, 1, cell.color)  # Cube au centre
            draw_cube_wires(pos, 1, 1, 1, BLACK);

        cursor = list(map(int, (camera.target.x, camera.target.y, camera.target.z)))
        draw_cube(cursor, 1, 1, 1, YELLOW)

    draw_cube_wires(dv, TAILLE, TAILLE, TAILLE, RAYWHITE);
    end_mode_3d()
    x, y, z = list(map(int, (camera.target.x, camera.target.y, camera.target.z)))
    draw_text(f"Position: {x} {y} {z}", 10, 10, 20, RAYWHITE)
    end_drawing()

def reset(carte):
    carte.cellules = {}
    carte.voisins = {}

def add(camera, carte):
    (x, y, z) = list(map(int, (camera.target.x, camera.target.y, camera.target.z)))
    carte.ajoute_cellule(x, y, z)
    # carte.ajoute_cellule(x, y, z-1)

def delete(camera, carte):
    (x, y, z) = list(map(int, (camera.target.x, camera.target.y, camera.target.z)))
    carte.supprime_cellule(x, y, z)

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
