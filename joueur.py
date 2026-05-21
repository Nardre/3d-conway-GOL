from pyray import *
from constante import *

def mouvement(camera):
    if is_key_down(KEY_W):
        update_camera_pro(camera, dx, dv, 0)
    if is_key_down(KEY_S):
        update_camera_pro(camera, dxn, dv, 0)
    if is_key_down(KEY_A):
        update_camera_pro(camera, dyn, dv, 0)
    if is_key_down(KEY_D):
        update_camera_pro(camera, dy, dv, 0)
    if is_key_down(KEY_LEFT_CONTROL):
        update_camera_pro(camera, dzn, dv, 0)
    if is_key_down(32):
        update_camera_pro(camera, dz, dv, 0)

