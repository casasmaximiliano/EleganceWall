"""Objetos del día 29 («Zumbi oyó un RUIDO en la oscuridad»): roca29 (la piedra redonda con musgo que tapa el tronco) y
ojos29 (los dos ojitos que brillan en la oscuridad). Uso: python3 objetos29.py CARPETA [objeto ...]"""
import math
import os
import random

import bpy
from mathutils import Vector, noise

import modelos as M
from modelos import mat, sphere
from objetos import cam, setup
from objetos4 import fit


def roca():
    sc = setup()
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6, radius=0.62, location=(0, 0, 0.6))
    o = bpy.context.object
    me = o.data
    at = me.color_attributes.new("col", "FLOAT_COLOR", "POINT")
    for i, v in enumerate(me.vertices):
        n = v.co.normalized()
        v.co *= 1 + 0.13 * noise.noise(n * 1.5 + Vector((3, 1, 7))) + 0.035 * noise.noise(n * 4.5)
        v.co.z *= 0.95
        g = 0.5 + 0.5 * noise.noise(n * 3 + Vector((9, 2, 4)))
        c = [a + (b - a) * g for a, b in zip((138, 134, 164), (188, 182, 208))]
        t = max(0.0, min(1.0, (n.z + 0.35 * noise.noise(n * 3.2) - 0.42) / 0.1))
        c = [a + (b - a) * t for a, b in zip(c, (112, 190, 92))]
        at.data[i].color = (*[M.srgb2lin(q) for q in c], 1)
    m = bpy.data.materials.new("roca")
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    a = m.node_tree.nodes.new("ShaderNodeAttribute")
    a.attribute_name = "col"
    m.node_tree.links.new(a.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.85
    me.materials.append(m)
    for p in me.polygons:
        p.use_smooth = True
    r = random.Random(4)
    for k in range(3):  # florcitas en el musgo
        a_ = 4.1 + k * 0.75
        c = Vector((0.3 * math.cos(a_), 0.34 * math.sin(a_), 1.1 - 0.05 * k))
        for j in range(5):
            q = 2 * math.pi * j / 5 + r.random()
            sphere((c.x + 0.045 * math.cos(q), c.y - 0.02, c.z + 0.045 * math.sin(q)), (0.03, 0.018, 0.03), mat("petalo", (255, 255, 255), 0.6), seg=16)
        sphere((c.x, c.y - 0.035, c.z), (0.025, 0.02, 0.025), mat("centro", (255, 206, 70), 0.5), seg=16)
    cam(sc, (0, 0, 0.62), 1.6, height=0.9)
    return sc


def ojos():
    sc = setup()
    for s in (-1, 1):
        sphere((s * 0.24, 0, 0.5), (0.17, 0.1, 0.19), mat("brilla", (255, 240, 150), 0.4, emis=1.1))
        sphere((s * 0.24 + 0.01, -0.08, 0.5), (0.075, 0.05, 0.1), mat("pup", (30, 26, 48), 0.3))
        sphere((s * 0.24 + 0.04, -0.125, 0.55), (0.025, 0.015, 0.03), mat("bri", (255, 255, 255), 0.2, emis=1.5), seg=16)
    cam(sc, (0, 0, 0.5), 1.0, height=0.5)
    return sc


OBJS = {"roca29": roca, "ojos29": ojos}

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
