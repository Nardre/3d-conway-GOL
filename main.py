#!/bin/python3
from raylib import *
from constante import *
from joueur import *
from carte import *
from cellule import *
from fonctionnement import *
from conway import *

# Initialisation
WIDTH, HEIGHT = 1600, 900
init_window(WIDTH, HEIGHT, "Raylib 3D Movement")
set_target_fps(60)
disable_cursor()
dev = False

# carte
carte = Carte(regle=(5, 7, 6, 6))
# list_displayer(carte, "generateur/stable.txt", 5, 3, (-210, -310, -510), 420)
# list_displayer(carte, "generateur/stable1.txt", 5, 5, (-200, -200, -310), 410)
# list_displayer(carte, "generateur/stable2.txt", 5, 5, (-200, -200, -410), 410)
# list_displayer(carte, "generateur/stable3.txt", 5, 5, (-200, -200, -510), 410)
# list_displayer(carte, "generateur/stable4.txt", 5, 5, (-200, -200, -610), 410)
# list_displayer(carte, "generateur/nonstable.txt", 5, 3, (-35, 0 , 75), 70)
# list_displayer(carte, "generateur/nonstable.txt", 5, 3, (10, 10, 50), 50)
# list_displayer(carte, "generateur/ship.txt", 5, 5, (0, 0, 0,), 100)
# carte = Carte(regle=(2, 3, 3, 3))
# carte.remplissage_aleatoire(30, 10000)
# preset(carte, "preset/period15glider.txt")
# preset(carte, "preset/spaceBarrier.txt")
# preset(carte, "preset/sat.txt")
# preset(carte, "preset/sat7.txt")
# preset(carte, "preset/multiGlider2.txt")
# preset(carte, "preset/calculnonstable.txt")
# preset(carte, "preset/nonDoor.txt")
# preset(carte, "preset/andDoor.txt")
# preset(carte, "preset/client.txt")
# preset(carte, "preset/test.txt")
# RLE(carte, "RLE/glider15.txt")

# Z3_displayer(carte, "door/resultat3.txt", 3, 2, (0, 0, 0), 100)
# Z3_displayer(carte, "door/resultat4.txt", 3, 2, (0, 0, 0), 100)
# Z3_displayer(carte, "door/resultat443.txt", 5, 2, (0, 0, 0), 200)
# Z3_displayer(carte, "door/spaceBarrier.txt", 10, 2, (0, 0, 0), 200)
# Z3_displayer(carte, "door/resultat202020.txt", 20, 2, (0, 0, 0), 200)



while not window_should_close():
    update_camera(camera, CAMERA_FREE)
    
    if is_key_down(KEY_LEFT_SHIFT):
        mouvement(camera)

    if is_key_down(KEY_N):
        conway3(carte)
    if is_key_pressed(KEY_B):
        conway3(carte)
    if is_key_pressed(KEY_R):
        reset(carte)
    if is_key_pressed(KEY_K):
        disable_cursor()
    if is_key_pressed(KEY_L):
        enable_cursor()
    if is_key_pressed(KEY_I):
        dev = not dev
    if is_key_pressed(KEY_U):
        world_edit(carte)

    if is_key_pressed(KEY_H):
        enregistre(carte)

    if is_key_pressed(KEY_C):
        border(camera, carte, 1.0, 12, 10)

    if is_key_pressed(KEY_V):
        carte.remplissage_aleatoire(TAILLE, (TAILLE*2//3)**3)


    if is_mouse_button_pressed(0):
        add(camera, carte)
    if is_mouse_button_pressed(1):
        delete(camera, carte)
    if is_key_pressed(KEY_Y):
        forbidden(camera, carte)

    if is_key_pressed(KEY_F):
        vert(camera, carte)
    if is_key_pressed(KEY_G):
        jaune(camera, carte)
    if is_key_pressed(KEY_T):
        rouge(camera, carte)

    display(camera, carte, developeur_mod=dev)
close_window()

