"""Objetos 3D del día 14 («¡La pelota es MÍA!»): la pelota roja nueva de Bombolín, con una franja blanca y una
estrella amarilla. Mismo estilo, luz y lienzo que objetos13.py.
Uso: python3 objetos14.py CARPETA_SALIDA [objeto ...]   (no pisa archivos que ya existan)
"""
import math
import os

import bpy  # noqa: F401  (carga mathutils)
from mathutils import Euler, Vector

from objetos import cam, setup
from objetos4 import fit, R
from modelos import mat, sphere
import modelos as M


def ball():
    """Pelota roja brillante con lunares blancos grandes (la clásica pelota de plaza)."""
    sc = setup()
    Rj = mat("ball14", (235, 45, 55), 0.3)
    Bl = mat("ball14w", (252, 250, 245), 0.35)
    r = 0.5
    c = Vector((0, 0, r))
    sphere(tuple(c), (r, r, r), Rj, seg=64, name="ball")
    # lunares planos en los 12 vértices de un icosaedro: casquetes de una esfera apenas más grande (0,4 % del
    # radio), recortados con un cilindro; así el contorno queda como un círculo limpio
    ph = (1 + math.sqrt(5)) / 2
    vs = []
    for s1 in (-1, 1):
        for s2 in (-1, 1):
            vs += [(0, s1, s2 * ph), (s1, s2 * ph, 0), (s2 * ph, 0, s1)]
    for v in vs:
        nv = Vector(v).normalized()
        nv.rotate(Euler((R(20), 0, R(15))))
        cap = sphere(tuple(c), (r * 1.004, r * 1.004, r * 1.004), Bl, seg=64, name="dot")
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.13, depth=0.6, location=tuple(c + nv * r))
        cy = bpy.context.object
        cy.rotation_mode = "QUATERNION"
        cy.rotation_quaternion = nv.to_track_quat("Z", "Y")
        bo = cap.modifiers.new("cut", "BOOLEAN")
        bo.operation, bo.object = "INTERSECT", cy
        bpy.context.view_layer.objects.active = cap
        bpy.ops.object.modifier_apply(modifier="cut")
        bpy.data.objects.remove(cy, do_unlink=True)
    # brillo redondo (luz de área en disco, no rectangular)
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.data.type == "AREA":
            o.data.shape = "DISK"
    # (sin «shine» pegado: a 110 px se confundía con un lunar; el brillo lo da la luz en disco)
    cam(sc, (0, 0, r), 1.5, height=1.2)
    return sc


OBJS = dict(ball=ball)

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
