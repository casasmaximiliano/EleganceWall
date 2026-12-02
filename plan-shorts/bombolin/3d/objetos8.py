"""Objetos 3D del día 8 (la cueva del eco), mismo estilo, luz y lienzo que objetos7.py:
cristal (piedras brillantes de la cueva) y cuchara.
Uso: python3 objetos8.py CARPETA_SALIDA [objeto ...]   (no pisa archivos que ya existan)
"""
import math
import os

import bpy
from mathutils import Vector  # noqa: F401

from objetos import cam, setup
from objetos4 import fit, R, shine, deform  # noqa: F401
from modelos import mat, sphere
import modelos as M


def _prism(loc, r, h, m, rot):
    """Prisma de 6 lados con punta (un cristal)."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=r, depth=h, location=(0, 0, h / 2))
    o = bpy.context.object
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=r, radius2=0, depth=r * 1.6, location=(0, 0, h + r * 0.8))
    t = bpy.context.object
    for p in (o, t):
        p.data.materials.append(m)
    bpy.ops.object.select_all(action="DESELECT")
    o.select_set(True)
    t.select_set(True)
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.join()
    o.location = (loc[0], loc[1], loc[2] + h / 2)
    o.rotation_euler = rot
    b = o.modifiers.new("bev", "BEVEL")
    b.width, b.segments = 0.02, 2
    return o


def crystal():
    """Racimo de cristales brillantes violeta y celeste sobre una piedra gris."""
    sc = setup()
    V = mat("cryv8", (175, 110, 255), 0.05)
    C = mat("cryc8", (110, 220, 255), 0.05)
    P = mat("cryp8", (255, 140, 220), 0.05)
    sphere((0, 0, 0.12), (0.75, 0.55, 0.22), mat("rock8", (120, 115, 135), 0.8), seg=32)
    for (x, y, r, h, rx, ry, m) in [(0, 0, 0.2, 1.1, 0, 0, V), (-0.3, 0.05, 0.15, 0.75, 0, -25, C),
                                    (0.33, 0.02, 0.15, 0.8, 0, 28, P), (-0.12, -0.18, 0.11, 0.5, 15, -10, C),
                                    (0.16, -0.2, 0.1, 0.45, 15, 15, V)]:
        _prism((x, y, 0.18), r, h, m, (R(rx), R(ry), 0))
    cam(sc, (0, 0, 0.6), 1.9, height=1.0)
    return sc


def spoon():
    """Cuchara plateada (de frente, un poco inclinada)."""
    sc = setup()
    S = mat("spoon8", (215, 220, 230), 0.15)
    b = sphere((0, 0, 1.35), (0.32, 0.12, 0.45), S, seg=48)
    deform(b, lambda v: Vector((v.x, v.y * (0.6 if v.y < 0 else 1.0), v.z)))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.06, depth=1.3, location=(0, 0, 0.3))
    h = bpy.context.object
    h.data.materials.append(S)
    sphere((0, 0, -0.35), (0.1, 0.06, 0.1), S, seg=24)
    cam(sc, (0, 0, 0.5), 2.2, height=1.0)
    return sc


OBJS = dict(crystal=crystal, spoon=spoon)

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
