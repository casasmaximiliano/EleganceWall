"""Objetos 3D del día 16 («¡La figurita se voló!»): la última figurita del álbum (una tarjeta con borde blanco y
un trofeo dorado sobre fondo celeste con estrellitas) y el álbum abierto. Mismo estilo y luz que objetos15.py.
Uso: python3 objetos16.py CARPETA_SALIDA [objeto ...]   (no pisa archivos que ya existan)
"""
import math
import os

import bpy  # noqa: F401  (carga mathutils)

from objetos import box, cam, setup
from objetos3 import plane
from objetos4 import fit, R
from modelos import mat, sphere, cyl, cone, torus
import modelos as M


def _estrella(cx, y, cz, r, m, thick=0.012):
    pts = []
    for k in range(10):
        a = math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), y, cz + rr * math.sin(a)))
    plane(pts, m, thick=thick)


def _trofeo(y, s, zc):
    """Trofeo dorado chiquito pegado sobre la tarjeta (de frente, plano y con relieve suave)."""
    G = mat("oro16", (250, 196, 45), 0.25, metal=0.8)
    Gb = mat("oro16b", (210, 150, 30), 0.35, metal=0.6)
    box((0, y, zc - 0.62 * s), (0.62 * s, 0.05, 0.16 * s), Gb, bevel=0.02, name="base")
    box((0, y, zc - 0.46 * s), (0.14 * s, 0.05, 0.22 * s), G, bevel=0.01, name="pie")
    copa = cone((0, y, zc + 0.02 * s), 0.12 * s, 0.38 * s, 0.62 * s, G, name="copa")
    copa.scale = (1, 0.18, 1)
    sphere((0, y, zc - 0.29 * s), (0.10 * s, 0.03, 0.065 * s), G, name="fondo")
    for sg in (-1, 1):
        torus((sg * 0.37 * s, y + 0.01, zc + 0.08 * s), 0.11 * s, 0.045 * s, G, rot=(R(90), 0, 0), name="asa")
    box((0, y - 0.005, zc + 0.30 * s), (0.72 * s, 0.05, 0.06 * s), G, bevel=0.012, name="borde")  # borde de la copa
    _estrella(0, y - 0.07, zc + 0.05 * s, 0.11 * s, mat("estrella16", (255, 255, 255), 0.3))


def figurita():
    """La figurita: tarjeta con borde blanco grueso, fondo celeste con estrellitas de colores y un trofeo dorado."""
    sc = setup()
    Bl = mat("borde16", (255, 255, 255), 0.5)
    Fo = mat("fondo16", (80, 160, 240), 0.5)
    box((0, 0, 1.0), (1.0, 0.05, 1.3), Bl, bevel=0.06, name="tarjeta")
    box((0, -0.03, 1.0), (0.82, 0.02, 1.12), Fo, bevel=0.04, name="panel")
    cols = [(255, 95, 120), (255, 215, 60), (255, 150, 60), (200, 130, 255)]
    for i, (x, z, r) in enumerate(((-0.28, 1.42, 0.07), (0.3, 1.38, 0.06), (-0.3, 0.62, 0.075), (0.29, 0.66, 0.085))):
        _estrella(x, -0.05, z, r, mat(f"est16_{i}", cols[i], 0.4))
    _trofeo(-0.06, 0.70, 1.0)
    cam(sc, (0, 0, 1.0), 1.7, height=1.0)
    return sc


OBJS = dict(figurita=figurita)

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
