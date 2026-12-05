"""Objetos 3D del día 11 («Bombolín no tiene sueño», canción «¡A dormir, a dormir!»): pijama y pantuflas.
Mismo estilo, luz y lienzo que objetos9.py. Uso: python3 objetos11.py CARPETA_SALIDA [objeto ...]
"""
import math
import os

import bpy  # noqa: F401

from objetos import cam, setup
from objetos4 import fit, R, shine, shape, rounded, star_pts
from modelos import mat, sphere
import modelos as M

AZUL = (140, 190, 255)
BLANCO = (255, 255, 255)
AMARILLO = (255, 205, 50)


def pajamas():
    """Pijama celeste de estrellitas amarillas (camisa con cuello y botones blancos, y pantalón con puños)."""
    sc = setup()
    A = mat("pij11", AZUL, 0.75)
    W = mat("pijw11", BLANCO, 0.7)
    Y = mat("pijy11", AMARILLO, 0.4, emis=0.1)
    # pantalón (un poco atrás: la camisa le tapa la cintura)
    pant = [(-0.36, 0.0), (-0.05, 0.0), (0.0, 0.48), (0.05, 0.0), (0.36, 0.0), (0.33, 0.92), (-0.33, 0.92)]
    shape(rounded(pant, 0.06, rs={2: 0.02}), A, depth=0.06, bevel=0.05, loc=(0, 0.06, 0.0))
    for x in (-0.2, 0.2):  # puños blancos
        shape(rounded([(x - 0.16, 0.0), (x + 0.16, 0.0), (x + 0.16, 0.1), (x - 0.16, 0.1)], 0.03), W, depth=0.07,
              bevel=0.05, loc=(0, 0.04, -0.02))
    # camisa en forma de T
    z0 = 0.82
    shirt = [(-0.36, 0.0), (0.36, 0.0), (0.36, 0.55), (0.6, 0.36), (0.8, 0.62), (0.42, 0.96), (0.15, 1.0), (0.0, 0.88),
             (-0.15, 1.0), (-0.42, 0.96), (-0.8, 0.62), (-0.6, 0.36), (-0.36, 0.55)]
    shape(rounded([(x, z + z0) for x, z in shirt], 0.07, rs={7: 0.02, 2: 0.03, 12: 0.03}), A, depth=0.07, bevel=0.05)
    yf = -0.13  # cara de adelante de la camisa
    for s in (-1, 1):  # cuello: dos solapas blancas
        sx = [(0.0, 0.88), (s * 0.15, 1.0), (s * 0.26, 0.86), (s * 0.08, 0.76)]
        shape(rounded([(x, z + z0) for x, z in (sx if s > 0 else sx[::-1])], 0.03), W, depth=0.02, bevel=0.025,
              loc=(0, yf, 0))
    for z in (0.62, 0.42, 0.22):  # botones
        sphere((0.0, yf - 0.01, z + z0), (0.045, 0.025, 0.045), W, seg=24)
    for (x, z, s_) in [(-0.22, 0.32, 1.0), (0.22, 0.5, 0.9), (-0.6, 0.62, 0.75), (0.62, 0.62, 0.75), (0.2, 0.15, 0.8)]:
        shape(rounded(star_pts(5, 0.085 * s_, 0.038 * s_), 0.012), Y, depth=0.01, bevel=0.015, loc=(x, yf, z + z0))
    for (x, z) in [(-0.18, 0.62), (0.18, 0.3), (-0.15, 0.06)]:  # y en el pantalón
        shape(rounded(star_pts(5, 0.07, 0.032), 0.01), Y, depth=0.01, bevel=0.015, loc=(x, -0.06, z + 0.18))
    shine((-0.25, yf - 0.02, 1.5), 0.9, rot=(0, R(-30), 0))
    cam(sc, (0, 0, 0.9), 2.2, height=1.1)
    return sc


def slippers():
    """Pantuflas rosadas y peluditas con pompón blanco (un par, un poco abiertas)."""
    sc = setup()
    P = mat("slip11", (255, 140, 185), 0.9)
    S = mat("slipsole11", (250, 235, 240), 0.6)
    W = mat("slippom11", BLANCO, 0.95)
    In = mat("slipin11", (200, 90, 140), 0.9)
    for s in (-1, 1):
        x, a = s * 0.36, s * R(10)
        dx, dy = -math.sin(a), -math.cos(a)  # hacia adelante (−Y), abierta un poquito hacia afuera
        so = sphere((x, 0, 0.06), (0.25, 0.5, 0.07), S, name="sole")
        so.rotation_euler = (0, 0, a)
        body = sphere((x, 0, 0.13), (0.24, 0.48, 0.1), P, name="body")
        body.rotation_euler = (0, 0, a)
        up = sphere((x + dx * 0.2, dy * 0.2, 0.2), (0.25, 0.28, 0.19), P, name="upper")
        up.rotation_euler = (0, 0, a)
        hole = sphere((x - dx * 0.12, -dy * 0.12, 0.2), (0.17, 0.24, 0.05), In, name="hole")
        hole.rotation_euler = (0, 0, a)
        sphere((x + dx * 0.32, dy * 0.32, 0.38), (0.11, 0.11, 0.1), W, seg=32, name="pompom")
    shine((-0.42, -0.4, 0.33), 0.7, rot=(0, R(-30), 0))
    cam(sc, (0, 0, 0.2), 1.9, height=1.6)
    return sc


OBJS = dict(pajamas=pajamas, slippers=slippers)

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
