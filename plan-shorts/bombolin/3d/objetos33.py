"""Objetos del especial de Año Nuevo (31/12): puerta33 (la puertita del reloj grande, abierta y con luz mágica adentro), flor33 (un
fuego artificial chiquitito, para mirar de cerca) y orejeras33 (dos pedacitos de nube). Uso: python3 objetos33.py CARPETA [objeto ...]"""
import math
import os

import modelos as M
from modelos import cyl, mat, sphere, torus
from objetos import cam, setup
from objetos4 import fit, link  # noqa: F401

ORO, MAD, OSC = (255, 196, 58), (190, 118, 66), (60, 38, 74)


def _arco(w, z0, z1, y, e, m, name):
    """Placa con la punta redonda: rectángulo + disco."""
    import bpy
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, y, (z0 + z1) / 2))
    o = bpy.context.object
    o.scale, o.name = (2 * w, e, z1 - z0), name
    o.data.materials.append(m)
    d = cyl((0, y, z1), w, e, m, rot=(math.pi / 2, 0, 0), name=name)
    return [o, d]


def puerta33():
    sc = setup()
    _arco(0.50, 0.0, 0.92, 0.10, 0.08, mat("marco", ORO, 0.25), "marco")
    _arco(0.41, 0.05, 0.92, 0.055, 0.06, mat("adentro", OSC, 0.8), "adentro")
    sphere((0, 0.02, 0.62), (0.30, 0.03, 0.42), mat("luzm", (255, 224, 130), 0.4, emis=0.9), name="luz")
    for k in range(9):
        a = 2.4 * k
        sphere((0.27 * math.cos(a) * (0.5 + k / 18), -0.02, 0.62 + 0.42 * math.sin(a) * (0.5 + k / 18)), (0.022,) * 3, mat("chis", (255, 252, 226), 0.3, emis=1.2), seg=14, name="chispa")
    # la hoja, abierta hacia afuera a la izquierda
    import bpy
    P = bpy.data.objects.new("bisagra", None)
    sc.collection.objects.link(P)
    hoja = _arco(0.40, 0.05, 0.92, 0.0, 0.06, mat("hoja", MAD, 0.45), "hoja")
    hoja.append(sphere((0.28, -0.06, 0.55), (0.045,) * 3, mat("perilla", ORO, 0.2), seg=24, name="perilla"))
    hoja.append(torus((0, -0.035, 0.92), 0.2, 0.022, mat("perilla", ORO, 0.2), rot=(math.pi / 2, 0, 0), name="adorno"))
    for o in hoja:
        o.location.x += 0.40
        o.parent = P
    P.location, P.rotation_euler = (-0.44, 0.0, 0), (0, 0, -math.radians(112))
    cam(sc, (-0.12, 0, 0.68), 1.75, height=0.9)
    return sc


def _nube(x, z, esc=1.0):
    N = mat("nube", (206, 234, 255), 0.75, sss=0.1)
    for (dx, dy, dz, r) in [(0, 0, 0, 0.25), (0.2, 0.03, -0.03, 0.19), (-0.2, 0.02, -0.02, 0.2), (0.08, -0.06, 0.15, 0.18), (-0.09, -0.03, 0.13, 0.16), (0.03, -0.12, -0.05, 0.18)]:
        sphere((x + dx * esc, dy, z + dz * esc), (r * esc,) * 3, N, seg=40, name="nube")


def orejeras33():
    sc = setup()
    _nube(-0.38, 0.5)
    _nube(0.38, 0.5)
    cam(sc, (0, 0, 0.5), 1.6, height=0.6)
    return sc


def sandia33():
    """Sandía redonda con rayas onduladas y rabito (Toto la trae creyendo que es el reloj grande)."""
    sc = setup()
    sphere((0, 0, 0.6), (0.62, 0.6, 0.58), mat("sandia", (72, 178, 84), 0.3), seg=96, name="sandia")
    raya = mat("sandia2", (28, 112, 58), 0.32)
    for k in range(10):
        a = 2 * math.pi * k / 10 + 0.2
        for i in range(26):
            u = math.pi * (0.07 + 0.86 * i / 25)
            b = a + 0.09 * math.sin(i * 1.5 + k)
            r = 0.052 * math.sin(u) + 0.012
            sphere((0.60 * math.sin(u) * math.cos(b), 0.58 * math.sin(u) * math.sin(b), 0.6 + 0.56 * math.cos(u)), (r * 1.25,) * 3, raya, seg=18, name="raya")
    torus((0.07, 0, 1.2), 0.075, 0.03, mat("rabito", (116, 92, 48), 0.7), rot=(math.pi / 2, 0, 0), name="rabito")
    cam(sc, (0, 0, 0.62), 1.6, height=0.75)
    return sc


OBJS = dict(puerta33=puerta33, orejeras33=orejeras33, sandia33=sandia33)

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
