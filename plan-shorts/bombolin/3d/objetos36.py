"""Helado gigante de Rorro (viernes 1/1: «El bebé T-REX no comparte su HELADO»): cucurucho de barquillo con relieve y bolas con textura de
helado de verdad (rugosas, con la «falda» que hace la cuchara y chorritos).
helado36_5 … helado36_0: la torre con 5, 4, 3, 2, 1 o ninguna bola, siempre con la misma escala y la punta del cucurucho en el mismo lugar.
bola36_X (X = rosa, verde, azul, amarilla, choco): una bola suelta. gorro36_X: la bola aplastada, para llevar en la cabeza.
charco36_X: la bola caída en el piso. cuchara36: cucharita. derretido36_1: la última bola derretida (chorrea por el cucurucho).
Uso: python3 objetos36.py CARPETA [objeto ...]"""
import math
import os
import random

import bpy
from mathutils import Vector, noise

import modelos as M
from modelos import mat, sphere, torus
from objetos import cam, setup
from objetos4 import fit  # noqa: F401

COL = dict(rosa=(255, 120, 165), verde=(140, 225, 140), azul=(95, 180, 255), amarilla=(255, 205, 70), choco=(140, 84, 56))
ORDEN = ("choco", "amarilla", "azul", "verde", "rosa")     # de abajo hacia arriba: la primera que se cae es la rosa
R = 0.40
Z0, PASO = 1.10, 0.52                                      # centro de la primera bola y separación entre bolas


def _malla(vs, fs, m, name, suave=2):
    me = bpy.data.meshes.new(name)
    me.from_pydata(vs, [], fs)
    me.update()
    for f in me.polygons:
        f.use_smooth = True
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    me.materials.append(m)
    if suave:
        s = ob.modifiers.new("s", "SUBSURF")
        s.levels = s.render_levels = suave
    return ob


def _color(c):
    m = mat("helado36" + c, COL[c], 0.38, sss=0.12)
    return m


def _fundida(partes, c, z0, seed, grumo=1.0, voxel=0.014):
    """Une las piezas en una sola masa blanda (remallado + suavizado) y le agrega los grumos finos del helado."""
    bpy.ops.object.select_all(action="DESELECT")
    for o in partes:
        o.select_set(True)
    bpy.context.view_layer.objects.active = partes[0]
    bpy.ops.object.join()
    o = bpy.context.object
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    m = o.modifiers.new("r", "REMESH")
    m.mode, m.voxel_size, m.use_smooth_shade = "VOXEL", voxel, True
    bpy.ops.object.modifier_apply(modifier="r")
    s = o.modifiers.new("s", "SMOOTH")
    s.factor, s.iterations = 0.6, 14
    bpy.ops.object.modifier_apply(modifier="s")
    sd = Vector((seed * 7.3, seed * 3.1, seed * 1.7))
    me = o.data
    ns = [v.normal.copy() for v in me.vertices]
    for v, n in zip(me.vertices, ns):
        p = v.co * 2.6
        k = min(1.0, max(0.12, (v.co.z - z0) / 0.12))          # los chorros quedan lisos; la bola, rugosa
        v.co += n * grumo * k * (0.020 * noise.noise(p + sd) + 0.014 * noise.noise(p * 2.6 + sd) + 0.010 * abs(noise.noise(p * 6 + sd)))
    me.materials.clear()
    me.materials.append(_color(c))
    for f in me.polygons:
        f.use_smooth = True
    return o


def bola(c, z=0.0, x=0.0, y=0.0, r=R, aplasta=1.0, falda=1.0, seed=0, chorro=(), extra=()):
    """Una bola de helado: esfera, falda irregular y redondeada abajo, y chorritos (ángulo, largo) que se afinan y terminan en gota."""
    m = _color(c)
    ps = [sphere((x, y, z), (r, r, r * aplasta), m, seg=48)]
    rnd = random.Random(seed * 31 + 7)
    zf = z - r * aplasta * 0.42
    n = 26
    for k in range(n):                                      # falda: bolitas de distinto tamaño, bien juntas
        a = 2 * math.pi * k / n
        q = r * (0.20 + 0.07 * rnd.random()) * (0.75 + 0.25 * falda)
        d = r * (0.86 + 0.06 * falda + 0.05 * rnd.random())
        ps.append(sphere((x + d * math.cos(a), y + d * math.sin(a), zf + r * 0.05 * rnd.uniform(-1, 1)), (q * 1.25, q * 1.25, q * 0.8), m, seg=16))
    for ang, largo in chorro:
        t = math.radians(ang)
        d = r * (0.93 + 0.06 * falda)
        cx, cy = x + d * math.cos(t), y + d * math.sin(t)
        for k in range(15):
            u = k / 14
            q = 0.066 - 0.022 * math.sin(u * math.pi * 0.8) + (0.020 if k == 14 else 0)
            ps.append(sphere((cx, cy, zf - largo * u), (q, q, q * 1.15), m, seg=16))
    return _fundida(ps + list(extra), c, z - r * aplasta * 0.55, seed)


def cucurucho():
    """Barquillo con rejilla en relieve y la punta abajo, en z = 0."""
    nu, nv = 200, 120
    vs, fs = [], []
    for i in range(nv + 1):
        t = i / nv
        z = 0.98 * t
        r0 = 0.03 + 0.335 * t
        for j in range(nu):
            a = 2 * math.pi * j / nu
            s1, s2 = math.sin(a * 6 + t * 13), math.sin(a * 6 - t * 13)
            surco = max(0.0, 1 - abs(s1) * 3.2) + max(0.0, 1 - abs(s2) * 3.2)
            r = r0 + 0.018 * min(1.0, surco) * min(1.0, t * 6)
            vs.append((r * math.cos(a), r * math.sin(a), z))
    for i in range(nv):
        for j in range(nu):
            p, q = i * nu + j, i * nu + (j + 1) % nu
            fs.append((p, q, q + nu, p + nu))
    w = mat("barquillo36", (232, 172, 92), 0.7)
    _malla(vs, fs, w, "cucurucho", 0)
    torus((0, 0, 0.98), 0.365, 0.035, mat("barquillo36b", (214, 148, 72), 0.7))
    sphere((0, 0, 0.93), (0.33, 0.33, 0.03), mat("barquillo36c", (190, 126, 60), 0.8))
    return w


CHORROS = {0: ((-120, 0.22), (-62, 0.34), (-20, 0.16)), 1: ((-140, 0.10), (-80, 0.16)), 2: ((-100, 0.12), (-35, 0.10)), 3: ((-130, 0.10), (-55, 0.14)), 4: ((-95, 0.12),)}
DX = (0.0, 0.05, -0.05, 0.04, -0.02)                       # la torre va un poco torcida: da risa y parece que se cae


def helado(n, derretido=False):
    sc = setup()
    cucurucho()
    for k in range(n):
        ch = CHORROS[k]
        if derretido:
            ch = ((-150, 0.30), (-115, 0.52), (-85, 0.40), (-55, 0.62), (-20, 0.34))
        bola(ORDEN[k], Z0 + PASO * k, DX[k], 0.0, R * (1 - 0.025 * k), 0.95 if not derretido else 0.72, seed=k + 1, chorro=ch)
    if n == 5:
        sphere((-0.02, -0.03, Z0 + PASO * 4 + 0.46), (0.115, 0.115, 0.115), mat("cereza36", (225, 25, 45), 0.12), seg=48)
        for k in range(12):
            u = k / 11
            sphere((-0.02 + 0.10 * u * u, -0.03, Z0 + PASO * 4 + 0.55 + 0.19 * u), (0.014,) * 3, mat("palito36", (90, 130, 50), 0.6), seg=12)
    cam(sc, (0, 0, 1.85), 4.0, height=1.15)
    return sc


def suelta(c):
    sc = setup()
    bola(c, 0.4, seed=ORDEN.index(c) + 1, chorro=((-100, 0.08),))
    cam(sc, (0, 0, 0.4), 1.2, height=0.9)
    return sc


def gorro(c):
    """La bola que cayó en una cabeza: aplastada, con la falda ancha y chorros largos por los costados."""
    sc = setup()
    bola(c, 0.46, r=0.44, aplasta=0.80, falda=1.8, seed=ORDEN.index(c) + 9, chorro=((-165, 0.20), (-128, 0.12), (-52, 0.14), (-14, 0.26)))
    cam(sc, (0, 0, 0.4), 1.4, height=0.9)
    return sc


def charco(c):
    """La bola caída en el piso: media bola hundida en un charco redondeado, con salpicaduras."""
    sc = setup()
    i = ORDEN.index(c)
    rnd = random.Random(i + 3)
    ex = []
    for k in range(34):
        a = 2 * math.pi * k / 34
        d = 0.50 + 0.10 * math.sin(a * 3 + i) + 0.08 * rnd.random()
        for u in (0.45, 0.75, 1.0):
            q = 0.13 if u < 1 else 0.10 + 0.04 * rnd.random()
            ex.append(sphere((d * u * math.cos(a), d * u * math.sin(a), 0.05), (q, q, 0.055), _color(c), seg=16))
    bola(c, 0.24, r=0.34, aplasta=0.80, seed=i + 5, extra=ex)
    for k in range(5):
        a, d = rnd.uniform(math.pi, 2 * math.pi), rnd.uniform(0.74, 0.9)
        q = rnd.uniform(0.04, 0.07)
        sphere((d * math.cos(a), d * math.sin(a) * 0.9, 0.03), (q * 1.3, q, q * 0.7), _color(c), seg=20)
    cam(sc, (0, 0, 0.25), 1.9, height=1.6)
    return sc


def alreves():
    """El cucurucho boca abajo, con la bola de chocolate aplastada debajo: queda como un cuerno de unicornio en la cabeza."""
    sc = setup()
    cucurucho()
    for o in list(bpy.context.scene.objects):
        if o.type == "MESH":
            o.select_set(True)
            bpy.context.view_layer.objects.active = o
            bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
            for v in o.data.vertices:
                v.co.z = 1.28 - v.co.z
                v.co.y = -v.co.y
            o.data.flip_normals()
    bola("choco", 0.22, r=0.42, aplasta=0.6, falda=1.7, seed=4, chorro=((-150, 0.16), (-40, 0.22), (-95, 0.10)))
    cam(sc, (0, 0, 0.6), 1.7, height=0.9)
    return sc


OBJS = {f"helado36_{n}": (lambda n=n: helado(n)) for n in range(6)}
def roca():
    """Roca redondeada con la parte de arriba plana, para apoyar el helado."""
    sc = setup()
    m = mat("roca36", (150, 140, 165), 0.85)
    vs, fs, nu, nv = [], [], 90, 50
    for i in range(nv + 1):
        fi = math.pi * i / nv
        for j in range(nu):
            a = 2 * math.pi * j / nu
            d = Vector((math.sin(fi) * math.cos(a), math.sin(fi) * math.sin(a), math.cos(fi)))
            g = 1 + 0.16 * noise.noise(d * 1.5 + Vector((3, 1, 2))) + 0.04 * noise.noise(d * 5)
            vs.append((0.8 * g * d.x, 0.62 * g * d.y, min(0.62, 0.35 + 0.5 * g * d.z)))
    for i in range(nv):
        for j in range(nu):
            p, q = i * nu + j, i * nu + (j + 1) % nu
            fs.append((p, p + nu, q + nu, q))
    _malla(vs, fs, m, "roca", 1)
    for x, y, r in ((-0.62, -0.42, 0.13), (0.7, -0.36, 0.1), (0.5, -0.5, 0.07)):
        sphere((x, y, r * 0.5), (r * 1.2, r, r * 0.8), m, seg=24)
    cam(sc, (0, 0, 0.3), 1.9, height=1.2)
    return sc


OBJS["rock36"] = roca
OBJS["helado36_1i"] = alreves
OBJS["derretido36_1"] = lambda: helado(1, True)
for _c in ORDEN:
    OBJS["bola36_" + _c] = lambda c=_c: suelta(c)
    OBJS["gorro36_" + _c] = lambda c=_c: gorro(c)
    OBJS["charco36_" + _c] = lambda c=_c: charco(c)

if __name__ == "__main__":
    for name, fn in OBJS.items():
        if M.ONLY and name not in M.ONLY:
            continue
        p = os.path.join(M.OUT, name + ".png")
        if os.path.exists(p):
            continue
        sc = fn()
        if name == "helado36_1i" or not name.startswith(("helado36", "derretido36")):   # la torre no se reencuadra: todas comparten escala y punta
            fit(sc, 0.02)
        M.render(sc, p)
        print("OK", name, flush=True)
