"""Objetos 3D del día 9 (Navidad): árbol de Navidad decorado, bola de adorno, cono de helado, tijeras y tobogán.
Mismo estilo, luz y lienzo que objetos7.py. Uso: python3 objetos9.py CARPETA_SALIDA [objeto ...]
"""
import math
import os

import bpy  # noqa: F401

from objetos import cam, setup
from objetos4 import fit, R, shine
from modelos import mat, sphere, cyl, cone, torus
import modelos as M


def xmas_tree():
    """Pino de Navidad verde con bolas de colores, guirnalda dorada, estrella amarilla y tronco."""
    sc = setup()
    G = mat("pine9", (40, 150, 70), 0.6)
    cyl((0, 0, 0.2), 0.16, 0.4, mat("trunk9", (120, 75, 40), 0.8))
    for k, (z, r) in enumerate([(0.4, 1.0), (1.0, 0.8), (1.55, 0.58)]):
        cone((0, 0, z + 0.4), r, 0.05, 0.85, G)
    cols = [(240, 50, 60), (255, 200, 40), (60, 130, 255), (255, 255, 255), (200, 80, 230)]
    pts = [(-0.55, 0.65), (0.5, 0.7), (-0.25, 0.95), (0.3, 1.25), (-0.4, 1.3), (0.15, 1.65), (-0.15, 1.9),
           (0.35, 1.95), (0.0, 0.55), (0.65, 0.5), (-0.7, 0.45)]
    for i, (x, z) in enumerate(pts):
        sphere((x, -0.62 + abs(x) * 0.25, z), (0.11, 0.11, 0.11), mat("orn9_%d" % (i % 5), cols[i % 5], 0.15), seg=24)
    sphere((0, 0, 2.55), (0.22, 0.08, 0.22), mat("star9", (255, 215, 40), 0.3, emis=0.6), seg=24)
    cam(sc, (0, 0, 1.25), 3.2, height=1.4)
    return sc


def ornament():
    """Bola roja de Navidad con tapita dorada y gancho."""
    sc = setup()
    sphere((0, 0, 0.6), (0.55, 0.55, 0.55), mat("ornr9", (230, 40, 55), 0.12), seg=64)
    cyl((0, 0, 1.17), 0.12, 0.14, mat("orncap9", (230, 185, 60), 0.3))
    torus((0, 0, 1.32), 0.07, 0.02, mat("ornhook9", (200, 200, 210), 0.3), rot=(R(90), 0, 0))
    shine((-0.2, -0.5, 0.82), 1.0, rot=(0, R(-30), 0))
    cam(sc, (0, 0, 0.7), 1.7, height=1.0)
    return sc


def ice_cream():
    """Cono de helado con dos bochas (fresa y vainilla) y una cereza."""
    sc = setup()
    cone((0, 0, 0.45), 0.02, 0.32, 0.9, mat("cone9", (225, 170, 95), 0.8), rot=(0, 0, 0))
    sphere((0, 0, 1.0), (0.36, 0.36, 0.33), mat("scoop1_9", (255, 160, 190), 0.5), seg=48)
    sphere((0, 0, 1.45), (0.31, 0.31, 0.29), mat("scoop2_9", (255, 245, 215), 0.5), seg=48)
    sphere((0, -0.05, 1.8), (0.09, 0.09, 0.09), mat("cherry9", (220, 30, 45), 0.2), seg=24)
    cam(sc, (0, 0, 0.95), 2.2, height=1.0)
    return sc


def scissors():
    """Tijeras de punta redonda para niños: mangos rojos y hojas plateadas."""
    sc = setup()
    Rm = mat("sciss9", (230, 50, 60), 0.4)
    Bl = mat("blade9", (215, 220, 230), 0.2)
    for s in (-1, 1):
        torus((0.28 * s, 0, 0.35), 0.2, 0.06, Rm, rot=(R(90), 0, 0))
        cyl((0.11 * s, 0, 1.0), 0.06, 1.0, Bl, rot=(0, R(-8 * s), 0))
    sphere((0, -0.05, 0.62), (0.06, 0.06, 0.06), mat("screw9", (120, 120, 130), 0.3), seg=16)
    cam(sc, (0, 0, 0.8), 2.0, height=1.0)
    return sc


def slide():
    """Tobogán infantil: escalera azul, plataforma y rampa amarilla."""
    sc = setup()
    B = mat("slb9", (60, 130, 230), 0.4)
    Y = mat("sly9", (255, 205, 40), 0.35)
    for x in (-0.25, 0.25):
        cyl((x - 0.9, 0, 0.75), 0.05, 1.5, B)
    for z in (0.35, 0.7, 1.05, 1.4):
        cyl((-0.9, 0, z), 0.035, 0.5, B, rot=(0, R(90), 0))
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-0.6, 0, 1.5))
    p = bpy.context.object
    p.scale = (0.7, 0.6, 0.08)
    p.data.materials.append(B)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0.35, 0, 0.8))
    r = bpy.context.object
    r.scale = (1.7, 0.55, 0.07)
    r.rotation_euler = (0, R(40), 0)
    r.data.materials.append(Y)
    cam(sc, (0, 0, 0.8), 2.8, height=1.2)
    return sc


def plate():
    """Plato blanco con borde azul y galletitas encima."""
    sc = setup()
    cyl((0, 0, 0.05), 0.95, 0.08, mat("plate9", (250, 250, 252), 0.3))
    torus((0, 0, 0.1), 0.88, 0.05, mat("platerim9", (70, 140, 235), 0.3))
    C = mat("cookie9", (215, 160, 90), 0.8)
    for (x, y, z, r) in [(-0.3, 0.0, 0.17, 0.32), (0.3, 0.05, 0.17, 0.32), (0.0, -0.1, 0.3, 0.32)]:
        cyl((x, y, z), r, 0.09, C)
        for k in range(4):
            a = k * 1.6
            sphere((x + 0.15 * math.cos(a), y - 0.15 * math.sin(a) - 0.02, z + 0.05), (0.05, 0.05, 0.03),
                   mat("choc9", (90, 50, 30), 0.6), seg=12)
    cam(sc, (0, 0, 0.2), 2.3, height=1.4)
    return sc


def milk():
    """Vaso de leche con bigote de espuma."""
    sc = setup()
    cyl((0, 0, 0.6), 0.36, 1.2, mat("glass9", (225, 240, 255), 0.05))
    cyl((0, 0, 0.55), 0.33, 1.05, mat("milk9", (255, 255, 250), 0.4))
    shine((-0.15, -0.37, 0.8), 1.0, rot=(0, R(-20), 0))
    cam(sc, (0, 0, 0.6), 1.8, height=1.0)
    return sc


OBJS = dict(xmas_tree=xmas_tree, ornament=ornament, ice_cream=ice_cream, scissors=scissors, slide=slide, plate=plate, milk=milk)

if __name__ == "__main__":
    for name, fn in OBJS.items():
        if M.ONLY and name not in M.ONLY:
            continue
        p = os.path.join(M.OUT, name + ".png")
        if os.path.exists(p):
            continue
        sc = fn()
        fit(sc, 0.05)
        M.render(sc, p)
        print("OK", name, flush=True)
