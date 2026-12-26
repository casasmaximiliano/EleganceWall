"""Objetos de los shorts planificados (tanda 3): siete34 (número 7 dorado con cara, despierto), siete34_z (dormido), zapato34 (zapato
gigante de Toto), zapatito34 (el chiquito) y nube34 (nube del jardín, sin cara). Uso: python3 objetos34.py CARPETA [objeto ...]"""
import math
import os

import bpy

import modelos as M
from modelos import cyl, mat, sphere, torus
from objetos import cam, setup
from objetos4 import fit, link  # noqa: F401

ORO, ROJO, ROJ2, BLA = (255, 196, 58), (232, 66, 62), (190, 40, 46), (255, 250, 240)


def _tubo(pts, r, m, name):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = "3D", r, 10, True
    s = cu.splines.new("POLY")
    s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts):
        p.co = (*q, 1)
    o = bpy.data.objects.new(name, cu)
    bpy.context.scene.collection.objects.link(o)
    cu.materials.append(m)
    return o


def _siete(dormido):
    sc = setup()
    m = mat("oro7", ORO, 0.28, metal=0.25)
    a, b, c = (-0.52, 0, 1.66), (0.52, 0, 1.66), (-0.16, 0, 0.2)
    _tubo([a, b, c], 0.2, m, "siete")
    for p in (a, b, c):
        sphere(p, (0.2,) * 3, m, name="punta")
    for x in (-0.17, 0.2):
        if dormido:
            _tubo([(x + 0.085 * math.cos(t), -0.2, 1.68 + 0.05 * math.sin(t)) for t in [math.pi + k * math.pi / 10 for k in range(11)]], 0.018, mat("ojo", (50, 35, 60), 0.4), "parpado")
        else:
            sphere((x, -0.17, 1.69), (0.085, 0.05, 0.1), mat("ojo", (50, 35, 60), 0.2), name="ojo")
            sphere((x + 0.025, -0.215, 1.73), (0.026,) * 3, mat("brillo", (255, 255, 255), 0.2, emis=0.6), name="brillo")
    bo = [(0.015 + 0.09 * math.cos(t), -0.205, 1.6 + 0.055 * math.sin(t)) for t in [math.pi + k * math.pi / 10 for k in range(11)]]
    if dormido:
        sphere((0.015, -0.2, 1.585), (0.035, 0.02, 0.04), mat("ojo", (50, 35, 60), 0.4), name="boca")
    else:
        _tubo(bo, 0.016, mat("ojo", (50, 35, 60), 0.4), "boca")
    cam(sc, (0, 0, 0.95), 2.3, height=0.7)
    return sc


def _zapato():
    sc = setup()
    r, r2, w = mat("cuero", ROJO, 0.35), mat("cuero2", ROJ2, 0.45), mat("suela", BLA, 0.6)
    s = sphere((0.02, 0, 0.12), (1.06, 0.44, 0.13), w, name="suela")
    s.name = "suela"
    sphere((0.52, 0, 0.36), (0.54, 0.41, 0.34), r, name="punta")
    sphere((-0.5, 0, 0.42), (0.5, 0.39, 0.42), r, name="talon")
    sphere((0.0, 0, 0.44), (0.62, 0.37, 0.34), r, name="empeine")
    cyl((-0.48, 0, 0.72), 0.34, 0.36, r, name="cuello")
    torus((-0.48, 0, 0.9), 0.33, 0.065, w, name="borde")
    cyl((-0.48, 0, 0.905), 0.31, 0.02, mat("adentro", (110, 30, 36), 0.8), name="adentro")
    sphere((0.8, -0.05, 0.34), (0.3, 0.34, 0.25), w, name="puntera")
    for k in range(3):
        x, z = 0.0 + 0.17 * k, 0.8 - 0.075 * k
        _tubo([(x, -0.24, z - 0.1), (x + 0.03, -0.1, z), (x + 0.03, 0.1, z), (x, 0.24, z - 0.1)], 0.035, w, "cordon")
    for sg in (-1, 1):
        torus((0.02 + sg * 0.12, -0.2, 0.84), 0.1, 0.03, w, rot=(math.pi / 2.4, 0, sg * 0.4), name="mono")
    sphere((-0.55, -0.38, 0.45), (0.13, 0.03, 0.13), r2, name="parche")
    cam(sc, (0, 0, 0.5), 2.5, height=1.1)
    return sc


def nube34():
    sc = setup()
    n = mat("nube", (244, 250, 255), 0.8, sss=0.1)
    for (x, y, z, r) in [(0, 0, 0.62, 0.52), (0.5, 0.05, 0.5, 0.4), (-0.5, 0.04, 0.5, 0.42), (0.24, -0.1, 0.86, 0.36), (-0.22, -0.06, 0.88, 0.34), (0.1, -0.22, 0.42, 0.36), (-0.24, -0.2, 0.4, 0.33), (0.85, 0.06, 0.42, 0.24), (-0.86, 0.06, 0.42, 0.25)]:
        sphere((x, y, z), (r,) * 3, n, name="nube")
    cam(sc, (0, 0, 0.62), 2.4, height=0.9)
    return sc


OBJS = dict(siete34=lambda: _siete(False), siete34_z=lambda: _siete(True), zapato34=_zapato, zapatito34=_zapato, nube34=nube34)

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
