"""Nino, el mapache bebé (día 29: «Zumbi oyó un RUIDO en la oscuridad»). Cuerpo fundido en una sola piel como Rorro (rosaura.py),
con el antifaz, el hocico y la panza pintados por vértice y la cola de anillos. Mira a -Y con los pies en z = 0; 1,5 de alto."""
import math

from mathutils import Vector

import modelos as M
from modelos import eye, mat, sphere
from rosaura import bolas, fundir, mezcla, ojo_cerrado, piel, smooth

GRIS, OSCURO, CLARO = (150, 160, 196), (66, 64, 104), (250, 246, 240)


def nino_geo(o, ojos="abiertos", llora=False):
    B = piel("nino", 0.62, 0.012, 34)
    osc = mat("ninop", OSCURO, 0.6)
    # panza baja, cabeza ancha con cachetes, hocico corto, cola que sube por la izquierda
    cola = lambda t: (0.12 + 0.62 * math.sin(1.5 * t), 0.26 + 0.24 * t, 0.26 + 0.12 * t + 0.62 * t * t)  # noqa: E731
    P = [((0, 0.02, 0.44), (0.31, 0.28, 0.33), None), ((0, 0.0, 1.0), (0.45, 0.38, 0.36), None),
         ((-0.27, -0.08, 0.9), (0.2, 0.2, 0.17), None), ((0.27, -0.08, 0.9), (0.2, 0.2, 0.17), None), ((0, -0.3, 0.88), (0.2, 0.2, 0.14), None)]
    for s in (-1, 1):  # orejas redondeadas, pegadas a la cabeza
        P += [((s * 0.3, 0.02, 1.28), (0.14, 0.09, 0.16), (0, s * 20, 0)), ((s * 0.35, 0.02, 1.39), (0.075, 0.06, 0.08), None)]
    P += bolas(cola, lambda t: 0.09 + 0.11 * math.sin(math.pi * min(1, 0.15 + 0.75 * t)), 18)

    def color(p, n):
        # cola: anillos
        if p.y > 0.24 and p.x > 0.1 or p.x > 0.52 and p.z < 1.0 and p.y > 0.12:
            k = min(range(1, 40), key=lambda k: (Vector(cola(k / 40)) - p).length)
            a, b = Vector(cola((k - 1) / 40)), Vector(cola((k + 1) / 40))  # proyección fina: el borde de los anillos queda parejo
            t = (k - 1 + 2 * max(0.0, min(1.0, (p - a).dot(b - a) / (b - a).length_squared))) / 40
            r = 0.5 + 0.5 * math.sin(2 * math.pi * (t * 3.6 + 0.1))
            c = mezcla(GRIS, OSCURO, smooth(0.42, 0.58, r) * smooth(0.34, 0.38, t))
            return mezcla(c, OSCURO, smooth(0.9, 0.95, t))
        c = GRIS
        if p.z < 0.72:
            return mezcla(c, CLARO, smooth(0.23, 0.18, abs(p.x)) * smooth(0.0, -0.4, n.y))
        if p.z > 1.2 and p.y < 0.05:  # adentro de las orejas
            for s in (-1, 1):
                d = math.hypot((p.x - s * 0.325) / 0.085, (p.z - 1.36) / 0.11)
                c = mezcla(c, (255, 176, 190), smooth(1.0, 0.75, d) * smooth(-0.3, -0.6, n.y))
        if p.y < 0.05:
            f = smooth(0.05, -0.06, p.y)
            for s in (-1, 1):  # antifaz: dos manchas inclinadas que caen hacia los cachetes, con borde claro arriba
                dx, dz = p.x - s * 0.215, p.z - 1.0
                u, v = dx * 0.93 + s * -0.0 + s * dz * -0.36 * -1, dz * 0.93 + abs(dx) * 0.0 + s * dx * 0.36
                d = math.hypot(u / 0.225, v / 0.155)
                c = mezcla(c, CLARO, f * smooth(1.42, 1.3, d))
                c = mezcla(c, OSCURO, f * smooth(1.06, 0.97, d))
            h = math.hypot(p.x / 0.2, (p.z - 0.85) / 0.135)  # hocico claro
            c = mezcla(c, CLARO, f * smooth(1.08, 0.96, h))
        return c
    fundir(P, color, "body", B, voxel=0.014, suave=8)
    I_ = __import__("invitados")
    for s in (-1, 1):
        I_.chain(I_.bez((s * 0.25, -0.04, 0.6), (s * 0.38, -0.12, 0.54), (s * 0.33, -0.27, 0.5)), lambda t: 0.075 - 0.006 * t, mat("ninog", GRIS, 0.62), n=18, name="arm")
        sphere((s * 0.325, -0.29, 0.495), (0.078, 0.07, 0.07), osc, name="arm")
        sphere((s * 0.17, -0.1, 0.085), (0.135, 0.2, 0.088), osc, name="foot")
        if ojos == "cerrados":
            ojo_cerrado((s * 0.19, -0.315, 1.02), 0.115, osc, mat("clarito", CLARO, 0.6))
        else:
            eye(s * 0.19, -0.325, 1.02, 0.128, (120, 78, 44), False, None)
        sphere((s * 0.35, -0.27, 0.84), (0.06, 0.035, 0.042), mat("cheek", (255, 160, 175), 0.6), name="cheek")
        if llora:
            sphere((s * 0.27, -0.42, 0.89), (0.036, 0.028, 0.055), mat("lagrima", (120, 205, 255), 0.1), name="tear")
    sphere((0, -0.5, 0.925), (0.062, 0.045, 0.045), mat("narizn", (40, 34, 58), 0.3), name="nose")
    M.EMO = "triste" if llora else None
    M.mouth(0, -0.485, 0.815, 0.17 if not llora else 0.2, o, tooth=False)
    M.EMO = None


def nino(o, ojos="abiertos", llora=False):
    import invitados as I
    sc = I.setup()
    nino_geo(o, ojos, llora)
    I.frame(sc)
    return sc
