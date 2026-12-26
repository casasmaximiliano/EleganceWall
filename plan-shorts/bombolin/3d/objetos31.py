"""Lo que se mueve en la plaza (episodios/juegos.py): columpio31 (cuerdas y asiento, 1 unidad = 1 unidad del mundo) y tabla31
(la tabla del subibaja con asientos y manijas). Se renderizan en varias vueltas: girar.py CARPETA columpio31,tabla31 16"""
import math
import os
import sys

import modelos as M
from modelos import cyl, mat, sphere, torus
from objetos import box, cam, setup
from objetos4 import fit, link  # noqa: F401

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "episodios"))
import juegos as J  # noqa: E402

ROJO, AMAR, AZUL, VIOL = (240, 74, 88), (255, 206, 64), (66, 150, 245), (164, 116, 236)


def columpio31():
    sc = setup()
    L = J.HAM_L
    for s in (-0.62, 0.62):
        cyl((s, 0, L / 2), 0.032, L, mat("cuerda", (250, 236, 205), 0.7), name="cuerda")
        for k in range(26):  # trenzado
            torus((s, 0, 0.12 + k * (L - 0.2) / 26), 0.034, 0.013, mat("cuerda2", (226, 200, 156), 0.7), rot=(0.5, 0, 0))
        sphere((s, 0, 0.0), (0.08, 0.08, 0.08), mat("azul", AZUL, 0.3))
        cyl((s, 0, 0.75), 0.05, 0.34, mat("rojo", ROJO, 0.35), name="puño")
    box((0, 0, -0.03), (1.36, 0.46, 0.1), mat("rojo", ROJO, 0.3), 0.045)
    cam(sc, (0, 0, L / 2), 2.8, height=1.3)
    return sc


def tabla31():
    sc = setup()
    L = J.SUB_L
    box((0, 0, 0), (2 * L + 0.9, 0.36, 0.12), mat("viol", VIOL, 0.3), 0.055)
    for s in (-1, 1):
        box((s * L, 0, 0.08), (0.72, 0.56, 0.08), mat("amar", AMAR, 0.35), 0.035)
        for y in (-0.16, 0.16):
            cyl((s * (L - 0.62), y, 0.28), 0.03, 0.46, mat("azul", AZUL, 0.3), name="manija")
        cyl((s * (L - 0.62), 0, 0.52), 0.04, 0.5, mat("rojo", ROJO, 0.3), rot=(math.pi / 2, 0, 0), name="manija")
        sphere((s * (L + 0.45), 0, 0), (0.1, 0.19, 0.1), mat("rojo", ROJO, 0.3))
    cam(sc, (0, 0, 0.1), 4.8, height=0.9)
    return sc


OBJS = dict(columpio31=columpio31, tabla31=tabla31)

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
