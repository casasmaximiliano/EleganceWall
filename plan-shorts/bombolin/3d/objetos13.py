"""Objetos 3D del día 13 («¡Zumbi no puede esperar!»): la semilla mágica, la tierra donde se planta, el brote, el
capullo, la flor mágica gigante (abierta) y la regadera. Mismo estilo, luz y lienzo que objetos11.py.
Las etapas de la planta (soil → sprout → bud → flower_magic) comparten el mismo montoncito de tierra y la misma base,
para que al cambiar de una a otra en la escena la planta «crezca» en el mismo lugar.
Uso: python3 objetos13.py CARPETA_SALIDA [objeto ...]   (no pisa archivos que ya existan)
"""
import math
import os

import bpy
from mathutils import Vector

from objetos import cam, setup
from objetos4 import fit, R, shine, deform, sparkle, since
from modelos import mat, sphere, cone
import modelos as M

TIERRA = (125, 80, 50)
TIERRA2 = (100, 62, 38)
VERDE = (70, 185, 80)
VERDE2 = (50, 150, 65)


def _cyl(loc, r, h, m, rot=(0, 0, 0), name="cyl", verts=32):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=h, location=loc, rotation=rot)
    o = bpy.context.object
    o.name = name
    bpy.ops.object.shade_smooth()
    o.data.materials.append(m)
    return o


def _mate(m):
    """Tierra mate: sin capa de barniz ni brillo."""
    b = m.node_tree.nodes["Principled BSDF"]
    if "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = 0.0
    if "Specular IOR Level" in b.inputs:
        b.inputs["Specular IOR Level"].default_value = 0.15
    return m


def _mound(K=0.65):
    """(ver _mound0) — montoncito más chico (K) para que la tierra no parezca un pozo enorme."""
    objs = since(_mound0)
    for o in objs:
        o.location.x *= K
        o.location.y *= K
        o.scale = (o.scale[0] * K, o.scale[1] * K, o.scale[2] * (0.5 + 0.5 * K))


def _mound0():
    """Montoncito de tierra recién removida (igual en todas las etapas): base plana, hoyito en el centro,
    terroncitos apoyados en el piso y matitas de pasto en el borde."""
    T = _mate(mat("soil13", TIERRA, 1.0))
    T2 = _mate(mat("soil13b", TIERRA2, 1.0))
    m = sphere((0, 0, 0.0), (0.62, 0.42, 0.2), T, seg=64, name="mound")
    # base plana (no flota) y hundimiento en el centro de arriba
    def f(v):
        z = max(v.z, -0.05)
        r = math.hypot(v.x, v.y)
        if z > 0:
            z -= 0.55 * z * math.exp(-(r / 0.38) ** 2)
        return Vector((v.x, v.y, z))
    deform(m, f)
    sphere((0, 0, 0.115), (0.17, 0.13, 0.03), T2, seg=32, name="hoyito")
    for (x, y, s) in [(-0.62, -0.2, 0.08), (0.58, -0.22, 0.075), (0.66, 0.12, 0.065), (-0.25, -0.43, 0.06),
                      (0.2, -0.44, 0.065), (-0.68, 0.12, 0.06)]:
        sphere((x, y, s * 0.6), (s, s * 0.9, s * 0.7), T2, seg=24, name="clod")
    G = mat("grass13", VERDE2, 0.7)
    for (x, y) in [(-0.5, -0.32), (0.45, -0.34), (0.72, -0.02)]:
        for k in (-1, 0, 1):
            b = cone((x + k * 0.025, y, 0.07), 0.018, 0.0, 0.16 - abs(k) * 0.04, G, rot=(0, R(k * 22), 0), name="pasto")


def _stem(h, r=0.045):
    """Tallo verde que sale del centro de la tierra, de 0.12 a h."""
    G = mat("stem13", VERDE2, 0.6)
    return _cyl((0, 0, 0.12 + h / 2), r, h, G, name="stem")


def _leaf(z, side, size, tilt=35):
    """Hoja redondita a un costado del tallo."""
    G = mat("leaf13", VERDE, 0.55)
    lf = sphere((side * size * 0.95, 0, z), (size, size * 0.22, size * 0.48), G, seg=40, name="leaf")
    lf.rotation_euler = (0, R(-side * tilt), 0)
    deform(lf, lambda v: Vector((v.x, v.y + 0.25 * (v.x ** 2), v.z)))
    return lf


def seed():
    """Semilla mágica: dorada, brillante, con destellos (se ve sola, en la mano)."""
    sc = setup()
    Gd = mat("seed13", (240, 175, 40), 0.25, emis=0.08, metal=0.3)
    St = mat("seedst13", (200, 120, 25), 0.35)
    s = sphere((0, 0, 0.5), (0.3, 0.2, 0.5), Gd, seg=64, name="seed")
    # forma de semilla: redonda abajo y en punta arriba
    deform(s, lambda v: Vector((v.x * (1 - 0.8 * max(0.0, v.z) ** 1.4), v.y * (1 - 0.8 * max(0.0, v.z) ** 1.4), v.z)))
    for k in range(3):  # rayitas pintadas sobre la cara de adelante (no sobresalen)
        x = (k - 1) * 0.11
        st = sphere((x, -0.17, 0.42), (0.022, 0.03, 0.3 - abs(k - 1) * 0.06), St, seg=24, name="stripe")
        st.rotation_euler = (0, -x * 1.2, 0)
    shine((-0.12, -0.25, 0.68), 0.9, rot=(0, R(-25), 0))
    for (x, z, sz) in [(0.45, 0.95, 0.16), (-0.42, 0.25, 0.11), (0.38, 0.12, 0.08)]:
        sparkle((x, -0.3, z), sz)
    cam(sc, (0, 0, 0.5), 1.4, height=1.2)
    return sc


def soil():
    """Tierra recién plantada (la semilla está adentro)."""
    sc = setup()
    _mound()
    cam(sc, (0, 0, 0.1), 1.5, height=1.6)
    return sc


def sprout():
    """Brote chiquito: dos hojitas redondas sobre la tierra."""
    sc = setup()
    _mound()
    _stem(0.38)
    _leaf(0.5, -1, 0.17, 25)
    _leaf(0.52, 1, 0.17, 25)
    sphere((0, 0, 0.52), (0.05, 0.05, 0.05), mat("bud13s", (120, 210, 90), 0.5), seg=24)
    cam(sc, (0, 0, 0.3), 1.5, height=1.4)
    return sc


def bud():
    """Capullo alto y cerrado: tallo con hojas y un capullo verde con la puntita naranja asomando."""
    sc = setup()
    _mound()
    _stem(1.75, 0.06)
    for (z, s, sz) in [(0.55, -1, 0.3), (0.85, 1, 0.28), (1.2, -1, 0.24)]:
        _leaf(z, s, sz)
    G = mat("sepal13", (80, 170, 75), 0.55)
    O = mat("petalin13", (255, 150, 40), 0.5)
    sphere((0, 0, 2.15), (0.24, 0.24, 0.36), O, seg=48, name="tip")
    for k in range(5):  # sépalos que envuelven el capullo
        a = (k + 0.25) / 5 * 2 * math.pi
        sp = sphere((math.cos(a) * 0.12, math.sin(a) * 0.12, 2.04), (0.13, 0.08, 0.32), G, seg=32, name="sepal")
        sp.rotation_euler = (math.sin(a) * R(-14), math.cos(a) * R(14), a)
    sphere((0, 0, 1.86), (0.2, 0.2, 0.12), G, seg=32, name="base")
    shine((-0.08, -0.24, 2.22), 0.4, rot=(0, R(-25), 0))
    cam(sc, (0, 0, 1.15), 2.6, height=1.2)
    return sc


def flower_magic():
    """La flor mágica gigante, abierta: dos coronas de pétalos naranja y amarillo, centro de miel con puntitos,
    hojas grandes y destellos (más alta que Toto en la escena)."""
    sc = setup()
    _mound()
    _stem(2.25, 0.08)
    for (z, s, sz) in [(0.6, -1, 0.38), (0.95, 1, 0.36), (1.4, -1, 0.3), (1.75, 1, 0.26)]:
        _leaf(z, s, sz)
    zc = 2.75
    head = bpy.data.objects.new("head", None)
    bpy.context.scene.collection.objects.link(head)
    P1 = mat("pet1_13", (255, 130, 40), 0.45)
    P2 = mat("pet2_13", (255, 205, 45), 0.45)
    C = mat("center13", (170, 95, 35), 0.6)
    D = mat("dots13", (255, 220, 120), 0.4, emis=0.15)
    parts = []
    K = 1.45  # cabeza grande: la flor mágica gigante
    P0 = mat("pet0_13", (235, 90, 200), 0.45)  # corona de atrás rosa-violeta (lo mágico, y la separa de Toto)
    for ring, (n, L, Wd, m, dy) in enumerate([(16, 0.74, 0.19, P0, 0.1), (14, 0.62, 0.2, P1, 0.06),
                                              (12, 0.48, 0.18, P2, -0.02)]):
        L, Wd = L * K, Wd * K
        for k in range(n):
            a = (k + 0.5 * ring) / n * 2 * math.pi
            p = sphere((math.cos(a) * (L * 0.62), dy, zc + math.sin(a) * (L * 0.62)), (L * 0.55, 0.05, Wd), m,
                       seg=32, name="petal")
            p.rotation_euler = (0, -a, 0)
            parts.append(p)
    C = mat("center13g", (240, 170, 40), 0.35, emis=0.12, metal=0.2)  # centro dorado, no galleta
    c = sphere((0, -0.08, zc), (0.36 * K, 0.12, 0.36 * K), C, seg=48, name="center")
    for k in range(18):  # puntitos de polen en espiral
        r, a = (0.06 + 0.26 * (k / 18) ** 0.5) * K, k * 2.4
        sphere((math.cos(a) * r, -0.2, zc + math.sin(a) * r), (0.04, 0.02, 0.04), D, seg=16, name="dot")
    shine((-0.25, -0.24, zc + 0.25), 1.1, rot=(0, R(-25), 0))
    for (x, z, sz) in [(1.3, zc + 1.0, 0.2), (-1.3, zc + 0.75, 0.15), (1.2, zc - 0.95, 0.12), (-1.0, zc - 1.25, 0.1)]:
        sparkle((x, -0.3, z), sz)
    cam(sc, (0, 0, 1.75), 3.9, height=1.2)
    return sc


def watering_can():
    """Regadera turquesa con una florcita pintada (de costado, el pico hacia la derecha)."""
    sc = setup()
    T = mat("can13", (60, 200, 200), 0.35)
    T2 = mat("can13b", (40, 160, 170), 0.4)
    body = _cyl((0, 0, 0.42), 0.36, 0.78, T, name="body", verts=48)
    b = body.modifiers.new("bev", "BEVEL")
    b.width, b.segments = 0.06, 4
    sphere((0, 0, 0.82), (0.36, 0.36, 0.08), T2, seg=48, name="top")
    sp = _cyl((0.55, 0, 0.62), 0.06, 0.75, T, rot=(0, R(55), 0), name="spout")
    sp.scale = (1, 1, 1)
    sphere((0.86, 0, 0.86), (0.07, 0.13, 0.13), T2, seg=32, name="rose")
    bpy.ops.mesh.primitive_torus_add(major_radius=0.3, minor_radius=0.05, location=(-0.28, 0, 0.72),
                                     rotation=(R(90), 0, 0))
    h = bpy.context.object
    h.data.materials.append(T2)
    bpy.ops.object.shade_smooth()
    # florcita pintada
    for k in range(5):
        a = k / 5 * 2 * math.pi
        sphere((math.cos(a) * 0.08, -0.36, 0.45 + math.sin(a) * 0.08), (0.06, 0.02, 0.06),
               mat("canfl13", (255, 120, 170), 0.5), seg=16, name="pf")
    sphere((0, -0.37, 0.45), (0.045, 0.02, 0.045), mat("canfc13", (255, 220, 60), 0.5), seg=16, name="pc")
    shine((-0.15, -0.35, 0.65), 0.9, rot=(0, R(-25), 0))
    cam(sc, (0.2, 0, 0.5), 1.9, height=1.2)
    return sc


OBJS = dict(seed=seed, soil=soil, sprout=sprout, bud=bud, flower_magic=flower_magic, watering_can=watering_can)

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
