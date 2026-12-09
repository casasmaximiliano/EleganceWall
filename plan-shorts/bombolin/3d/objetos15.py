"""Objetos 3D del día 15 («¡Lula está MUY enojada!»): el cuadro de Lula en su atril (un arcoíris con nubecitas) y
el mismo cuadro manchado de barro después de que Toto pasa corriendo. Mismo estilo, luz y lienzo que objetos14.py.
Uso: python3 objetos15.py CARPETA_SALIDA [objeto ...]   (no pisa archivos que ya existan)
"""
import os

import bpy  # noqa: F401  (carga mathutils)

from objetos import box, cam, setup
from objetos4 import fit, R
from modelos import mat, sphere, cyl, torus
import modelos as M

ARCO = [(235, 60, 60), (250, 150, 40), (250, 215, 50), (80, 190, 80), (60, 140, 235), (150, 90, 210)]


def _atril():
    """Atril de madera de tres patas con el lienzo blanco. Devuelve la y del frente del lienzo y su centro."""
    Md = mat("easel_wood", (196, 132, 74), 0.6)
    Mo = mat("easel_dark", (150, 96, 52), 0.6)
    Lz = mat("canvas", (252, 250, 244), 0.8)
    # patas: dos adelante abiertas y una atrás
    cyl((-0.42, 0.0, 0.78), 0.045, 1.62, Md, rot=(0, R(-12), 0), name="leg")
    cyl((0.42, 0.0, 0.78), 0.045, 1.62, Md, rot=(0, R(12), 0), name="leg")
    cyl((0.0, 0.32, 0.74), 0.04, 1.55, Mo, rot=(R(-22), 0, 0), name="leg")
    box((0, -0.04, 0.46), (1.1, 0.12, 0.07), Mo, bevel=0.02, name="shelf")  # repisa donde apoya el lienzo
    # lienzo con marco
    box((0, -0.06, 1.0), (1.16, 0.08, 0.98), Md, bevel=0.025, name="frame")
    box((0, -0.105, 1.0), (1.04, 0.02, 0.86), Lz, bevel=0.01, name="canvas")
    return -0.118, 1.0


def _arcoiris(yf, zc):
    for i, c in enumerate(ARCO):
        Rr = 0.40 - i * 0.052
        torus((0, yf, zc - 0.22), Rr, 0.026, mat(f"arco{i}", c, 0.4), rot=(R(90), 0, 0), name="arc",
              arc=(0, 0, 1))
    Bl = mat("nube15", (255, 255, 255), 0.5)
    for x in (-0.36, 0.36):
        for dx, dz, s in ((-0.07, 0.0, 0.075), (0.05, 0.02, 0.09), (0.15, -0.01, 0.065)):
            sphere((x + dx * (1 if x > 0 else -1), yf - 0.01, zc - 0.22 + dz), (s, 0.03, s * 0.85), Bl, name="nube")
    # un solcito arriba a la izquierda
    sphere((-0.34, yf, zc + 0.3), (0.07, 0.02, 0.07), mat("sol15", (255, 205, 40), 0.4), name="sol")


def easel_rainbow():
    """El cuadro de Lula: arcoíris con nubecitas y un solcito, en un atril."""
    sc = setup()
    yf, zc = _atril()
    _arcoiris(yf, zc)
    cam(sc, (0, 0, 0.9), 2.2, height=1.1)
    return sc


def _salpicon(x, z, yf, s, m, mo, ang0=0.0):
    """Manchón de barro aplastado (como pintura, no un bulto): centro mojado más oscuro, borde con puntas que salen
    hacia afuera y gotitas sueltas."""
    import math
    sphere((x, yf - 0.034, z), (s, 0.008, s * 0.82), m, name="mancha")
    sphere((x + s * 0.1, yf - 0.037, z + s * 0.05), (s * 0.55, 0.008, s * 0.45), mo, name="centro")
    for k in range(5):
        a = ang0 + k * 2 * math.pi / 5 + (0.35 if k % 2 else -0.2)
        ln = s * (0.45 + 0.25 * (k % 3) / 2)
        # puntas gruesas y cortas (las finitas y largas parecían patas de araña)
        cx, cz = x + math.cos(a) * (s * 0.85), z + math.sin(a) * (s * 0.7)
        sphere((cx, yf - 0.033, cz), (ln, 0.007, s * 0.36), m, name="punta").rotation_euler = (0, -a, 0)
        if k % 2 == 0:
            gx, gz = x + math.cos(a) * (s * 1.75), z + math.sin(a) * (s * 1.5)
            sphere((gx, yf - 0.033, gz), (s * 0.14, 0.007, s * 0.13), m, name="gotita")


def _chorro(x, z0, ln, w, yf, m):
    """Chorreada: ancha arriba y finita abajo, como pintura que cae."""
    from modelos import cone
    cone((x, yf - 0.033, z0 - ln / 2), w * 0.25, w, ln, m, rot=(0, 0, 0), name="chorro").scale = (1, 0.15, 1)
    sphere((x, yf - 0.033, z0 - ln), (w * 0.45, 0.008, w * 0.55), m, name="gota")


def easel_mud():
    """El mismo cuadro con barro: Toto pasó corriendo y ¡pum! Manchones planos y mates color tierra, chorreadas y
    una estela en diagonal (alguien pasó), dejando ver la mitad del arcoíris, las nubes y el sol."""
    sc = setup()
    yf, zc = _atril()
    _arcoiris(yf, zc)
    Ba = mat("barro15", (105, 85, 55), 0.95)
    Bo = mat("barro15b", (70, 55, 35), 0.85)
    import math
    Y = yf - 0.033
    ang = 0.53  # dirección en que pasó Toto (de abajo a la izquierda hacia arriba a la derecha)
    # estela: UNA franja continua (esferas muy pegadas), ancha al principio y afinándose, con el borde desparejo
    for k in range(26):  # se corta antes de la mancha grande (si llega, parece «palo con cabeza»)
        t = k / 25
        x, z = -0.44 + 0.42 * t, zc - 0.36 + 0.22 * t + 0.015 * math.sin(t * 7)
        w = 0.05 * (1 - 0.55 * t) * (1 + 0.18 * math.sin(k * 1.7))
        sphere((x, Y + 0.002, z), (0.04, 0.007, w), Ba, name="estela").rotation_euler = (0, -ang, 0)
    for (x, z, r) in ((-0.3, zc - 0.36, 0.014), (0.02, zc - 0.12, 0.013), (0.07, zc - 0.09, 0.01),
                      (0.1, zc - 0.11, 0.008)):
        sphere((x, Y + 0.002, z), (r, 0.007, r * 0.9), Ba, name="gotita")
    # manchón grande a la derecha: borde irregular (tres lóbulos), barro mojado corrido hacia un lado y puntas
    # desparejas: tres largas hacia donde iba Toto, dos cortitas
    x0, z0 = 0.24, zc - 0.02
    for (dx, dz, sx, sz) in ((0, 0, 0.12, 0.09), (0.06, 0.05, 0.08, 0.07), (-0.07, -0.03, 0.07, 0.06)):
        sphere((x0 + dx, Y, z0 + dz), (sx, 0.008, sz), Ba, name="mancha")
    # (sin zona oscura: el óvalo oscuro parecía un ojo) · salpicaduras cortas, de largos y ángulos distintos
    for (da, ln, wd) in ((-0.6, 0.07, 0.028), (0.15, 0.1, 0.03), (0.95, 0.06, 0.022), (2.4, 0.05, 0.024),
                         (4.2, 0.08, 0.026)):
        a_ = ang + da
        cx, cz = x0 + math.cos(a_) * (0.1 + ln * 0.5), z0 + math.sin(a_) * (0.08 + ln * 0.5)
        sphere((cx, Y, cz), (ln * 0.5, 0.007, wd), Ba, name="punta").rotation_euler = (0, -a_, 0)
    for (dx, dz, r) in ((0.27, 0.16, 0.016), (0.3, 0.07, 0.011), (0.2, 0.22, 0.01)):
        sphere((x0 + dx, Y, z0 + dz), (r, 0.007, r * 0.85), Ba, name="gotita")
    # la de arriba a la izquierda, junto al sol (la que ya estaba bien)
    _salpicon(-0.3, zc + 0.16, yf, 0.08, Ba, Bo, 1.1)
    # la chica de abajo: sin centro oscuro, irregular, con una sola chorreada
    for (dx, dz, sx, sz) in ((0, 0, 0.06, 0.045), (0.04, 0.02, 0.035, 0.03), (-0.035, -0.015, 0.03, 0.025)):
        sphere((0.02 + dx, Y, zc - 0.33 + dz), (sx, 0.008, sz), Ba, name="mancha")
    for (x, z0_, ln, w) in ((0.2, zc - 0.1, 0.27, 0.03), (0.31, zc - 0.11, 0.13, 0.02), (-0.31, zc + 0.08, 0.14, 0.02),
                            (0.05, zc - 0.36, 0.07, 0.018)):
        _chorro(x, z0_, ln, w, yf, Ba)
    cam(sc, (0, 0, 0.9), 2.2, height=1.1)
    return sc


OBJS = dict(easel_rainbow=easel_rainbow, easel_mud=easel_mud)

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
