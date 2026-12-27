"""Objetos del día 30 (tobogán): lolo30 (Lolo con la boca abierta, para ir sobre la cabeza de Toto), globo30 (globo rojo con su hilo) y
pop30 (el globo cuando explota). Uso: python3 objetos32.py CARPETA [objeto ...]"""
import math
import os
import random

import modelos as M
from modelos import cyl, mat, sphere
from objetos import cam, setup
from objetos4 import fit, link  # noqa: F401
from objetos25 import tube
from caracol30 import lolo_geo

ROJO, OSC = (242, 66, 84), (200, 40, 62)


def lolo30():
    sc = setup()
    lolo_geo(1)
    cam(sc, (0, 0, 0.75), 2.0, height=0.9)
    return sc


def _hilo(z0, z1):
    tube([(0.05 * math.sin(k * 0.8), 0.03 * math.cos(k), z0 + (z1 - z0) * k / 12) for k in range(13)], 0.011, mat("hilo", (255, 250, 240), 0.6))


def globo30():
    sc = setup()
    m = mat("globor", ROJO, 0.12, sss=0.1)
    for k in range(9):  # forma de gota al revés
        u = k / 8
        sphere((0, 0, 1.55 - 0.42 * u), ((0.46 * (1 - 0.86 * u ** 1.7)),) * 2 + (0.5 * (1 - 0.6 * u),), m, seg=64, name="globo")
    sphere((0, 0, 1.0), (0.07, 0.07, 0.05), mat("nudo", OSC, 0.3), name="nudo")
    sphere((-0.17, -0.37, 1.74), (0.075, 0.03, 0.12), mat("brillo", (255, 220, 224), 0.1, emis=0.4), name="brillo").rotation_euler = (0.4, 0.4, 0)
    _hilo(0.98, 0.0)
    cam(sc, (0, 0, 1.0), 2.3, height=1.0)
    return sc


def pop30():
    sc = setup()
    r = random.Random(3)
    m, c = mat("globor", ROJO, 0.2), mat("chispa", (255, 226, 110), 0.3, emis=0.7)
    for k in range(18):
        a, d = 2 * math.pi * k / 18 + r.uniform(-0.1, 0.1), r.uniform(0.42, 0.8)
        o = sphere((d * math.cos(a), r.uniform(-0.2, 0.2), 1.3 + d * math.sin(a)), (r.uniform(0.07, 0.13), 0.03, r.uniform(0.04, 0.07)), m, name="tira")
        o.rotation_euler = (r.uniform(-0.6, 0.6), -a, r.uniform(-0.8, 0.8))
    for k in range(12):
        a = 2 * math.pi * (k + 0.5) / 12
        cyl((0.3 * math.cos(a), 0, 1.3 + 0.3 * math.sin(a)), 0.022, 0.22, c, rot=(0, math.pi / 2 - a, 0), name="rayo")
    _hilo(0.75, 0.0)
    cam(sc, (0, 0, 1.0), 2.4, height=1.0)
    return sc


def monte30():
    """Montañita de arena: loma suave con ondas y granitos, una banderita y una palita clavada."""
    from rosaura import fundir, piel
    sc = setup()
    P = [((0, 0, 0.10), (0.95, 0.80, 0.30), None), ((0.02, 0.05, 0.32), (0.66, 0.58, 0.36), None), ((0.0, 0.06, 0.58), (0.36, 0.34, 0.26), None), ((-0.55, -0.1, 0.05), (0.5, 0.5, 0.16), None), ((0.6, 0.0, 0.04), (0.5, 0.5, 0.15), None)]
    A1, A2 = (246, 208, 138), (222, 176, 104)

    def color(p, n):
        k = 0.5 + 0.5 * math.sin(p.z * 34 + 2.2 * math.sin(p.x * 3.1) + p.y * 4)
        return tuple(a * (1 - 0.35 * k) + b * 0.35 * k for a, b in zip(A1, A2))
    fundir(P, color, "arena", piel("arena30", 0.95, 0.006, 60), voxel=0.016, suave=6)
    r = random.Random(5)
    for _ in range(26):
        a, d = r.uniform(math.pi, 2 * math.pi), r.uniform(0.95, 1.2)
        sphere((d * math.cos(a), 0.8 * d * math.sin(a), 0.02), (r.uniform(0.02, 0.045),) * 3, mat("grano", A2, 0.95), name="grano")
    cam(sc, (0, 0, 0.42), 2.4, height=0.9)
    return sc


OBJS = dict(monte30=monte30, lolo30=lolo30, globo30=globo30, pop30=pop30)

if __name__ == "__main__":
    for name, fn in OBJS.items():
        if M.ONLY and name not in M.ONLY:
            continue
        p = os.path.join(M.OUT, name + ".png")
        if os.path.exists(p):
            continue
        sc = fn()
        fit(sc, 0.02)
        M.render(sc, p)
        print("OK", name, flush=True)
