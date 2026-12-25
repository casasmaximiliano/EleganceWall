"""Vueltas de un objeto que rueda (fase 3 del plan de objetos, 14/12/2026): SP_r00..SP_r15.png.

El objeto gira sobre el eje de la mirada de la cámara (para algo que rueda de costado por el piso, ese es el eje
en que gira) pero la luz queda quieta: el brillo y la sombra no giran con él (como pasa con una pelota de verdad).
vivos.py elige la vuelta según los metros que rodó. Uso: python3 rodar.py CARPETA SP [N=16]
"""
import math
import os
import sys

OUT, SP = sys.argv[1], sys.argv[2]
N = int(sys.argv[3]) if len(sys.argv) > 3 else 16
sys.argv = [sys.argv[0], OUT]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402
import modelos as M  # noqa: E402
from objetos4 import fit  # noqa: E402

MODULOS = ["objetos28", "objetos14", "objetos", "objetos2", "objetos3", "objetos4", "objetos5", "objetos6", "objetos7",
           "objetos8", "objetos9", "objetos11", "objetos13", "objetos15", "objetos16", "objetos17", "objetos19"]


def constructor(sp):
    for m in MODULOS:
        mod = __import__(m)
        if sp in getattr(mod, "OBJS", {}):
            return mod.OBJS[sp]
    raise SystemExit(f"no encuentro «{sp}»")


fn = constructor(SP)
for i in range(N):
    p = os.path.join(OUT, f"{SP}_r{i:02d}.png")
    if os.path.exists(p):
        continue
    sc = fn()
    fit(sc, 0.05)
    obs = [o for o in sc.objects if o.type in ("MESH", "CURVE", "META", "SURFACE", "FONT") and o.parent is None]
    pts = [o.matrix_world @ Vector(c) for o in obs for c in o.bound_box]
    c = sum(pts, Vector()) / len(pts)
    eje = (sc.camera.matrix_world.to_3x3() @ Vector((0, 0, -1))).normalized()
    R = Matrix.Translation(c) @ Matrix.Rotation(-2 * math.pi * i / N, 4, eje) @ Matrix.Translation(-c)
    for o in obs:
        o.matrix_world = R @ o.matrix_world
    M.render(sc, p)
    print("OK", p, flush=True)
