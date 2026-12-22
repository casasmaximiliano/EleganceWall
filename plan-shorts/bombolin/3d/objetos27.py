"""Objetos 3D de la recopilación de Nochebuena (canción «¡Navidad, Navidad!»):
  drum27     tambor de juguete rojo con soga dorada en zigzag y dos palillos encima
  trumpet27  trompeta dorada con moño rojo, de perfil (la campana a la derecha)
Uso: python3 objetos27.py CARPETA_SALIDA [objeto ...]   (no pisa archivos que ya existan)
"""
import math
import os

import bpy

from objetos import cam, setup
from objetos4 import fit, R, tube
from modelos import mat, sphere, cyl, torus
import modelos as M

DORADO = (250, 190, 40)


def _torno(prof, m, nombre, n=64):
    """Pieza torneada: perfil [(radio, x)] girado sobre el eje X."""
    k, vs, fs = len(prof), [], []
    for i in range(n):
        a = 2 * math.pi * i / n
        vs += [(x, r * math.cos(a), r * math.sin(a)) for r, x in prof]
    for i in range(n):
        j = (i + 1) % n
        fs += [(i * k + q, j * k + q, j * k + q + 1, i * k + q + 1) for q in range(k - 1)]
    me = bpy.data.meshes.new(nombre)
    me.from_pydata(vs, [], fs)
    me.update()
    for f in me.polygons:
        f.use_smooth = True
    ob = bpy.data.objects.new(nombre, me)
    bpy.context.scene.collection.objects.link(ob)
    ob.data.materials.append(m)
    s = ob.modifiers.new("sol", "SOLIDIFY")
    s.thickness = 0.025
    return ob


def drum27():
    sc = setup()
    Ro, Do = mat("drumr27", (225, 40, 50), 0.4), mat("drumg27", DORADO, 0.3)
    Bl, Ma = mat("drumw27", (255, 248, 232), 0.6), mat("drumst27", (190, 120, 60), 0.5)
    cyl((0, 0, 0.45), 0.62, 0.72, Ro)
    cyl((0, 0, 0.83), 0.6, 0.06, Bl)
    for z in (0.1, 0.82):
        torus((0, 0, z), 0.63, 0.055, Do)
    n = 7
    for i in range(n * 2):  # la soga en zigzag
        a, b = math.pi * i / n, math.pi * (i + 1) / n
        z0, z1 = (0.16, 0.76) if i % 2 else (0.76, 0.16)
        r = 0.655
        tube([(r * math.cos(a), r * math.sin(a), z0), (r * math.cos((a + b) / 2) * 1.02, r * math.sin((a + b) / 2) * 1.02,
             (z0 + z1) / 2), (r * math.cos(b), r * math.sin(b), z1)], 0.022, Bl)
    for sx in (-1, 1):  # palillos cruzados sobre el parche
        tube([(sx * 0.62, -0.28, 1.12), (0, -0.1, 0.98), (-sx * 0.2, 0.0, 0.93)], 0.036, Ma)
        sphere((-sx * 0.22, 0.0, 0.94), (0.075, 0.075, 0.075), Bl)
    cam(sc, (0, 0, 0.6), 1.9, height=2.4)
    return sc


def trumpet27():
    sc = setup()
    Go = mat("trump27", DORADO, 0.28)
    Os = mat("trumpd27", (215, 140, 20), 0.35)
    Rd = mat("trumpb27", (225, 35, 45), 0.45)
    _torno([(0.05, 0.25), (0.06, 0.5), (0.09, 0.7), (0.16, 0.86), (0.28, 0.98), (0.4, 1.04), (0.42, 1.05)], Go, "campana27")
    tube([(-1.05, 0, 0), (-0.4, 0, 0), (0.28, 0, 0)], 0.055, Go)
    _torno([(0.05, -1.0), (0.06, -1.08), (0.12, -1.16), (0.13, -1.2)], Os, "boquilla27")
    tube([(-0.62, 0, 0.0), (-0.72, 0, -0.08), (-0.74, 0, -0.2), (-0.66, 0, -0.32), (-0.5, 0, -0.36), (0.3, 0, -0.36),
          (0.45, 0, -0.32), (0.53, 0, -0.2), (0.5, 0, -0.08), (0.42, 0, 0)], 0.05, Go)
    for i, x in enumerate((-0.3, -0.08, 0.14)):  # los tres pistones
        cyl((x, 0, -0.17), 0.085, 0.5, Go)
        cyl((x, 0, 0.16), 0.03, 0.18, Os)
        sphere((x, 0, 0.27), (0.075, 0.075, 0.045), Os)
    for s in (-1, 1):  # moño
        b = sphere((-0.1 + s * 0.17, -0.12, -0.42), (0.17, 0.07, 0.1), Rd)
        b.rotation_euler = (0, s * R(-18), 0)
        t = sphere((-0.1 + s * 0.1, -0.12, -0.6), (0.05, 0.035, 0.17), Rd)
        t.rotation_euler = (0, s * R(-20), 0)
    sphere((-0.1, -0.15, -0.43), (0.075, 0.07, 0.08), Rd)
    cam(sc, (0, 0, -0.1), 2.6, height=0.7)
    return sc


OBJS = dict(drum27=drum27, trumpet27=trumpet27)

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
