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


def esf(c, r, m, rot, name):
    """Elipsoide girado."""
    n0 = set(bpy.data.objects)
    sphere(c, r, m, name=name)
    for o in set(bpy.data.objects) - n0:
        o.rotation_euler = rot


def raton():
    """El ratoncito de la canción («¿Y el ratón? ¡Shhh!»): el dedito delante de la boca."""
    import invitados as I
    from rosaura import bolas, fundir, mezcla, piel, smooth
    sc = I.setup()
    o = False
    G_, C_ = (196, 178, 196), (255, 244, 236)
    B = piel("raton", 0.62, 0.012, 34)
    cola = lambda t: (0.1 + 0.62 * t, 0.3 - 0.1 * t, 0.14 + 0.1 * math.sin(5 * t) + 0.25 * t * t)  # noqa: E731
    P = [((0, 0, 0.4), (0.27, 0.25, 0.3), None), ((0, -0.03, 0.88), (0.36, 0.33, 0.31), None), ((0, -0.32, 0.8), (0.15, 0.17, 0.12), None)]
    for s in (-1, 1):
        P += [((s * 0.33, 0.04, 1.2), (0.21, 0.07, 0.22), (0, s * 14, 0))]
    def color(p, n):
        if p.z > 1.0:
            for s in (-1, 1):
                d = math.hypot((p.x - s * 0.335) / 0.145, (p.z - 1.21) / 0.155)
                if d < 1.2:
                    return mezcla(G_, (255, 170, 190), smooth(1.0, 0.82, d) * smooth(-0.5, -0.8, n.y))
        if p.z < 0.62:
            return mezcla(G_, C_, smooth(0.2, 0.15, abs(p.x)) * smooth(0.0, -0.4, n.y))
        return mezcla(G_, C_, smooth(1.0, 0.85, math.hypot(p.x / 0.19, (p.z - 0.77) / 0.12)) * smooth(-0.1, -0.2, p.y))
    fundir(P, color, "body", B, voxel=0.014, suave=8)
    I.chain(cola, lambda t: 0.045 - 0.02 * t, mat("rat_cola", (255, 170, 190), 0.6), n=30, name="tail")
    m = mat("rat_br", G_, 0.62)
    I.chain(I.bez((-0.2, -0.05, 0.55), (-0.36, -0.3, 0.5), (-0.07, -0.5, 0.66)), lambda t: 0.06, m, n=18, name="arm")
    sphere((-0.045, -0.51, 0.68), (0.055, 0.05, 0.055), mat("rat_ma", (255, 190, 200), 0.6), name="arm")
    I.chain(I.bez((-0.035, -0.53, 0.7), (-0.03, -0.54, 0.74), (-0.02, -0.545, 0.785)), lambda t: 0.024, mat("rat_ma", (255, 190, 200), 0.6), n=8, name="arm")
    I.chain(I.bez((0.2, -0.05, 0.55), (0.3, -0.1, 0.48), (0.26, -0.22, 0.42)), lambda t: 0.06, m, n=18, name="arm")
    for s in (-1, 1):
        sphere((s * 0.14, -0.12, 0.07), (0.11, 0.18, 0.07), mat("rat_ma", (255, 190, 200), 0.6), name="foot")
        M.eye(s * 0.16, -0.32, 0.99, 0.105, (70, 50, 60), o, None)
        sphere((s * 0.27, -0.27, 0.82), (0.055, 0.035, 0.04), mat("cheek", (255, 160, 175), 0.6), name="cheek")
    sphere((0, -0.5, 0.86), (0.055, 0.04, 0.042), mat("rat_na", (255, 110, 140), 0.3), name="nose")
    I.frame(sc)
    return sc


def grillo():
    """El grillo violinista («¡Cri, cri, cri!, suena un violín»): de pie, con el violín al hombro y el arco."""
    import invitados as I
    from rosaura import fundir, mezcla, piel, smooth
    sc = I.setup()
    V_, C_ = (120, 200, 84), (232, 248, 176)
    B = piel("grillo", 0.55, 0.008, 30)
    P = [((0, 0, 0.5), (0.22, 0.2, 0.34), None), ((0, -0.02, 1.05), (0.34, 0.3, 0.29), None)]
    def color(p, n):
        if p.z < 0.78:
            return mezcla(V_, C_, smooth(0.17, 0.12, abs(p.x)) * smooth(0.0, -0.4, n.y))
        return mezcla(V_, C_, smooth(1.0, 0.8, math.hypot(p.x / 0.2, (p.z - 0.92) / 0.1)) * smooth(-0.1, -0.2, p.y))
    fundir(P, color, "body", B, voxel=0.014, suave=8)
    m, mo = mat("gri_b", (92, 168, 66), 0.6), mat("gri_o", (60, 110, 62), 0.6)
    for s in (-1, 1):
        I.chain(I.bez((s * 0.1, -0.1, 1.3), (s * 0.16, -0.16, 1.62), (s * 0.4, -0.1, 1.68)), lambda t: 0.022, mo, n=22, name="ant")
        sphere((s * 0.4, -0.1, 1.68), (0.05, 0.05, 0.05), mat("gri_an", (255, 206, 70), 0.4), name="ant")
        M.eye(s * 0.15, -0.265, 1.12, 0.11, (70, 100, 50), False, None)
        sphere((s * 0.25, -0.23, 0.95), (0.055, 0.035, 0.04), mat("cheek", (255, 160, 175), 0.6), name="cheek")
        I.chain(I.bez((s * 0.13, 0.0, 0.3), (s * 0.34, 0.06, 0.46), (s * 0.3, -0.04, 0.08)), lambda t: 0.06 - 0.01 * t, m, n=20, name="leg")
        sphere((s * 0.3, -0.1, 0.06), (0.09, 0.15, 0.06), mo, name="foot")
        esf((s * 0.13, 0.17, 0.62), (0.12, 0.05, 0.4), mat("gri_ala", (168, 224, 140), 0.35), (math.radians(-14), 0, math.radians(s * 20)), "ala")
    M.mouth(0, -0.31, 0.94, 0.17, False, tooth=False)
    vm, vo = mat("violin", (214, 112, 48), 0.3), mat("violin_o", (70, 40, 30), 0.4)
    c = Vector((0.27, -0.33, 0.7)); d = Vector((0.93, -0.12, 0.3)).normalized()  # hombro -> clavijero
    r = (0, -math.atan2(d.z, d.x), 0)
    for k, w in ((0.0, 0.15), (0.17, 0.125)):
        esf(tuple(c + d * k), (0.12, 0.05, w), vm, r, "violin")
    esf(tuple(c + d * 0.09), (0.09, 0.048, 0.09), vm, r, "violin")
    I.chain(lambda t: tuple(c + d * (0.24 + 0.3 * t) + Vector((0, -0.02, 0))), lambda t: 0.022, vo, n=14, name="violin")
    esf(tuple(c + d * 0.56), (0.05, 0.035, 0.035), vo, r, "violin")
    for k in (-0.018, 0.0, 0.018):
        esf(tuple(c + d * 0.25 + Vector((0, -0.055, k))), (0.26, 0.004, 0.004), mat("cuerda", (250, 246, 230), 0.3), r, "violin")
    a0, a1 = c + d * 0.1 + Vector((-0.2, -0.085, -0.3)), c + d * 0.1 + Vector((0.12, -0.075, 0.3))
    q_ = (a1 - a0).to_track_quat("X", "Z").to_euler()
    esf(tuple((a0 + a1) / 2), ((a1 - a0).length / 2, 0.014, 0.014), vo, q_, "arco")
    I.chain(I.bez((-0.17, -0.06, 0.7), (-0.2, -0.36, 0.42), tuple(a0)), lambda t: 0.042, m, n=20, name="arm")
    sphere(tuple(a0), (0.055, 0.05, 0.055), m, name="arm")
    q = c + d * 0.42 + Vector((0, 0.02, -0.03))
    I.chain(I.bez((0.18, -0.02, 0.68), (0.42, -0.1, 0.5), tuple(q)), lambda t: 0.042, m, n=20, name="arm")
    sphere(tuple(q), (0.055, 0.055, 0.055), m, name="arm")
    I.frame(sc)
    return sc


OBJS = {"roca29": roca, "ojos29": ojos, "raton29": raton, "grillo29": grillo}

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
