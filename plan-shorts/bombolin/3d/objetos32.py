"""Objetos del día 30 (tobogán): lolo30 (Lolo con la boca abierta, para ir sobre la cabeza de Toto), globo30 (globo rojo con su hilo) y
pop30 (el globo cuando explota). Uso: python3 objetos32.py CARPETA [objeto ...]"""
import math
import os
import random

import bpy
import modelos as M
from modelos import cyl, mat, sphere
from objetos import cam, setup
from objetos4 import fit, link  # noqa: F401
from objetos25 import tube
from caracol30 import lolo_geo

ROJO, OSC = (242, 66, 84), (200, 40, 62)


def lolo30():
    sc = setup()
    lolo_geo(1)
    cam(sc, (0, 0, 0.75), 2.0, height=0.9)
    return sc


def _hilo(z0, z1):
    tube([(0.05 * math.sin(k * 0.8), 0.03 * math.cos(k), z0 + (z1 - z0) * k / 12) for k in range(13)], 0.011, mat("hilo", (255, 250, 240), 0.6))


def globo30():
    sc = setup()
    m = mat("globor", ROJO, 0.12, sss=0.1)
    for k in range(9):  # forma de gota al revés
        u = k / 8
        sphere((0, 0, 1.55 - 0.42 * u), ((0.46 * (1 - 0.86 * u ** 1.7)),) * 2 + (0.5 * (1 - 0.6 * u),), m, seg=64, name="globo")
    sphere((0, 0, 1.0), (0.07, 0.07, 0.05), mat("nudo", OSC, 0.3), name="nudo")
    sphere((-0.17, -0.37, 1.74), (0.075, 0.03, 0.12), mat("brillo", (255, 220, 224), 0.1, emis=0.4), name="brillo").rotation_euler = (0.4, 0.4, 0)
    _hilo(0.98, 0.0)
    cam(sc, (0, 0, 1.0), 2.3, height=1.0)
    return sc


def pop30():
    sc = setup()
    r = random.Random(3)
    m, c = mat("globor", ROJO, 0.2), mat("chispa", (255, 226, 110), 0.3, emis=0.7)
    for k in range(18):
        a, d = 2 * math.pi * k / 18 + r.uniform(-0.1, 0.1), r.uniform(0.42, 0.8)
        o = sphere((d * math.cos(a), r.uniform(-0.2, 0.2), 1.3 + d * math.sin(a)), (r.uniform(0.07, 0.13), 0.03, r.uniform(0.04, 0.07)), m, name="tira")
        o.rotation_euler = (r.uniform(-0.6, 0.6), -a, r.uniform(-0.8, 0.8))
    for k in range(12):
        a = 2 * math.pi * (k + 0.5) / 12
        cyl((0.3 * math.cos(a), 0, 1.3 + 0.3 * math.sin(a)), 0.022, 0.22, c, rot=(0, math.pi / 2 - a, 0), name="rayo")
    _hilo(0.75, 0.0)
    cam(sc, (0, 0, 1.0), 2.4, height=1.0)
    return sc


def monte30():
    """Montañita de arena: una loma lisa y mate, con surcos suaves, grano fino y una palita clavada."""
    from mathutils import noise, Vector
    sc = setup()
    NR, NA, R = 70, 160, 1.12

    def alto(x, y):
        a, q = math.atan2(y, x), noise.noise(Vector((x * 1.7, y * 1.7, 3.0)))
        r = math.hypot(x, y) / (R * (1 + 0.07 * noise.noise(Vector((math.cos(a) * 1.3, math.sin(a) * 1.3, 7.0)))))
        if r >= 1:
            return 0.0
        h = 0.80 * (0.5 + 0.5 * math.cos(math.pi * r ** 0.86)) ** 0.95
        lomo = min(1.0, r * 3) * (1 - r)
        return h + lomo * (0.10 * q + 0.035 * noise.noise(Vector((x * 6, y * 6, 1.0))) + 0.012 * noise.noise(Vector((x * 22, y * 22, 2.0))))
    vs, fs = [(0, 0, alto(0, 0))], []
    for i in range(1, NR + 1):
        for k in range(NA):
            a, r = 2 * math.pi * k / NA, R * 1.06 * i / NR
            vs.append((r * math.cos(a), r * math.sin(a), alto(r * math.cos(a), r * math.sin(a)) - (0.02 if i == NR else 0)))
    fs += [(0, 1 + k, 1 + (k + 1) % NA) for k in range(NA)]
    for i in range(NR - 1):
        b, c = 1 + i * NA, 1 + (i + 1) * NA
        fs += [(b + k, c + k, c + (k + 1) % NA, b + (k + 1) % NA) for k in range(NA)]
    me = bpy.data.meshes.new("arena")
    me.from_pydata(vs, [], fs)
    me.polygons.foreach_set("use_smooth", [True] * len(fs))
    o = bpy.data.objects.new("arena", me)
    sc.collection.objects.link(o)
    m = bpy.data.materials.new("arena")
    m.use_nodes = True
    nt = m.node_tree
    b = [n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"][0]
    b.inputs["Roughness"].default_value = 1.0
    b.inputs["Specular IOR Level"].default_value = 0.05
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = 90, 6
    ra = nt.nodes.new("ShaderNodeValToRGB")
    lin = lambda c: tuple((v / 255) ** 2.2 for v in c) + (1,)  # noqa: E731
    ra.color_ramp.elements[0].position, ra.color_ramp.elements[0].color = 0.36, lin((214, 166, 98))
    ra.color_ramp.elements[1].position, ra.color_ramp.elements[1].color = 0.62, lin((240, 200, 132))
    bu = nt.nodes.new("ShaderNodeBump")
    bu.inputs["Strength"].default_value, bu.inputs["Distance"].default_value = 0.35, 0.02
    nt.links.new(n.outputs[0], ra.inputs[0]); nt.links.new(ra.outputs[0], b.inputs["Base Color"])
    nt.links.new(n.outputs[0], bu.inputs["Height"]); nt.links.new(bu.outputs[0], b.inputs["Normal"])
    me.materials.append(m)
    # palita azul clavada al costado
    tube([(0.62, -0.42, 0.16), (0.71, -0.45, 0.39), (0.80, -0.48, 0.62)], 0.035, mat("palita", (58, 128, 226), 0.35))
    sphere((0.81, -0.483, 0.65), (0.10, 0.05, 0.05), mat("palita", (58, 128, 226), 0.35), name="mango")
    cam(sc, (0, 0, 0.38), 2.5, height=0.9)
    return sc


OBJS = dict(monte30=monte30, lolo30=lolo30, globo30=globo30, pop30=pop30)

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
