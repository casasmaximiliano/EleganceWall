"""Objetos 3D del día 28 («¡SHHH! No despiertes al T-REX»):
  egg28, egg28_crack, egg28_eyes  el huevo de Rosaura (rojo con lunares crema: Toto lo confunde con la pelota): entero,
                                  rajado y con un agujero por donde se asoman los ojos de Rorro (mismo lienzo)
  shell28    la tapa del cascarón (sale volando)      twig28   ramita seca        twig28_rota  la ramita partida
  leaves28   montón de hojas secas                    bush28   arbustito con dos agujeros (el disfraz de Toto)
Uso: python3 objetos28.py CARPETA_SALIDA [objeto ...]"""
import math
import os
import random

import bpy
from mathutils import Vector, noise

from objetos import cam, setup
from objetos4 import fit, link
from modelos import mat, sphere, eye
import modelos as M
from rosaura import HUEVO, LUNAR, IRIS

R0, H0 = 0.5, 0.66   # radio y medio alto


def forma(t, a):
    """Punto del huevo: t = 0 abajo … 1 arriba; más angosto arriba."""
    ph = math.pi * t
    z = -math.cos(ph)
    r = R0 * math.sin(ph) * (1 - 0.13 * z)
    return Vector((r * math.cos(a), r * math.sin(a), H0 + H0 * z))


def cascara(t0=0.0, t1=1.0, borde=None, hueco=None, n=160, k=90, nombre="egg"):
    vs, fs = [], []
    for i in range(n):
        a = 2 * math.pi * i / n
        d = borde(a) if borde else 0
        lo, hi = (t0, t1 + d) if t0 == 0 else (t0 + d, t1)
        for j in range(k + 1):
            vs.append(forma(lo + (hi - lo) * j / k, a))
    for i in range(n):
        for j in range(k):
            q, w = i * (k + 1) + j, ((i + 1) % n) * (k + 1) + j
            c = (vs[q] + vs[w + 1]) / 2
            if hueco and hueco(c):
                continue
            fs.append((q, w, w + 1, q + 1))
    me = bpy.data.meshes.new(nombre)
    me.from_pydata([tuple(v) for v in vs], [], fs)
    me.update()
    for f in me.polygons:
        f.use_smooth = True
    o = link(bpy.data.objects.new(nombre, me))
    me.materials.append(mat("huevo28", HUEVO, 0.35))
    so = o.modifiers.new("s", "SOLIDIFY")
    so.thickness = 0.02
    return o


LUN = [(0.5, -90, 0.105), (0.68, -55, 0.08), (0.7, -125, 0.085), (0.34, -52, 0.09), (0.32, -126, 0.085), (0.52, -20, 0.09),
       (0.5, -160, 0.09), (0.84, -90, 0.065), (0.2, -88, 0.07), (0.5, 50, 0.1), (0.5, 120, 0.1), (0.7, 20, 0.085), (0.7, 90, 0.09),
       (0.7, 160, 0.085), (0.3, 20, 0.085), (0.3, 90, 0.09), (0.3, 160, 0.085), (0.86, 40, 0.06), (0.86, 160, 0.06)]


def lunares(t0=0.0, t1=1.0):
    m = mat("hlunar28", LUNAR, 0.4)
    for t, a, r in LUN:
        if not t0 + 0.05 < t < t1 - 0.05:
            continue
        a = math.radians(a)
        # disco que sigue la curva del huevo
        c = forma(t, a)
        du, dv = (forma(t, a + 0.01) - c).normalized(), (forma(t + 0.005, a) - c).normalized()
        nn = du.cross(dv).normalized()
        if nn.dot(c - Vector((0, 0, H0))) < 0:
            nn = -nn
        vs, fs = [tuple(c + nn * 0.004)], []
        for q in range(4):
            for i in range(40):
                b = 2 * math.pi * i / 40
                rr = r * (q + 1) / 4
                esc = R0 * max(0.2, math.sin(math.pi * t))
                p = forma(t + rr * math.sin(b) / (math.pi * H0), a + rr * math.cos(b) / esc)
                vs.append(tuple(p + nn * 0.004))
        for i in range(40):
            j = (i + 1) % 40
            fs.append((0, 1 + i, 1 + j))
            for q in range(3):
                fs.append((1 + q * 40 + i, 1 + (q + 1) * 40 + i, 1 + (q + 1) * 40 + j, 1 + q * 40 + j))
        me = bpy.data.meshes.new("lunar")
        me.from_pydata(vs, [], fs)
        me.update()
        for f in me.polygons:
            f.use_smooth = True
        link(bpy.data.objects.new("dot", me)).data.materials.append(m)


def grietas(sem=2):
    """Rajaduras: tiritas oscuras pegadas a la cáscara, en zigzag."""
    I = mat("grieta", (96, 18, 34), 0.8)
    rnd = random.Random(sem)
    for a0, t0, pasos, dd in [(-150, 0.6, 13, 9.5), (-95, 0.62, 5, 3), (-80, 0.58, 5, -3)]:
        a, t, prev = a0, t0, None
        for i in range(pasos):
            p = forma(t, math.radians(a))
            p = p + (p - Vector((0, 0, H0))).normalized() * 0.004
            if prev is not None:
                for s in range(13):
                    q = prev.lerp(p, s / 12)
                    sphere(tuple(q), (0.013,) * 3, I, seg=10, name="crack")
            prev = p
            a += dd
            t += (0.055 if i % 2 else -0.05) if abs(dd) > 5 else (0.05 if a0 == -95 else -0.055)
            if abs(dd) <= 5:
                a += rnd.uniform(-7, 7)


def _camara(sc):
    cam(sc, (0, 0, H0), 1.6, height=1.5)


def egg28():
    sc = setup()
    cascara()
    lunares()
    _camara(sc)
    return sc


def egg28_crack():
    sc = setup()
    cascara()
    lunares()
    grietas()
    _camara(sc)
    return sc


def egg28_eyes():
    sc = setup()

    def hueco(c):
        a = math.degrees(math.atan2(c.y, c.x))
        if c.y > 0:
            return False
        x, z = (a + 90) / 48, (c.z - 0.84) / 0.2
        lim = 1 + 0.16 * (abs((math.degrees(math.atan2(z, x)) % 40) / 20 - 1) * 2 - 1)
        return x * x + z * z < lim * lim
    cascara(hueco=hueco, n=260, k=150)
    lunares(0.0, 0.52)
    sphere((0, 0.02, 0.62), (0.44, 0.42, 0.52), mat("rorro28", (255, 118, 108), 0.5), name="bebe")
    for s in (-1, 1):
        eye(s * 0.155, -0.36, 0.87, 0.125, IRIS, False, None)
    _camara(sc)
    return sc


def shell28():
    sc = setup()
    cascara(0.6, 1.0, borde=lambda a: 0.045 * (abs((math.degrees(a) % 40) / 20 - 1) * 2 - 1))
    lunares(0.64, 1.0)
    cam(sc, (0, 0, 1.1), 1.4, height=1.6)
    return sc


def _rama(p, q, r0, r1, m, seed=0):
    rnd = random.Random(seed)
    pts = [Vector(p).lerp(Vector(q), i / 8) + Vector((0, 0, rnd.uniform(-0.02, 0.02))) for i in range(9)]
    for i in range(8):
        for s in range(8):
            t = (i + s / 8) / 8
            r = r0 + (r1 - r0) * t
            sphere(tuple(pts[i].lerp(pts[i + 1], s / 8)), (r * 1.3, r, r), m, seg=14, name="rama")


def twig28(rota=False):
    sc = setup()
    m, h = mat("rama28", (150, 98, 58), 0.85), mat("ramah28", (122, 200, 84), 0.6)
    if not rota:
        _rama((-0.8, 0, 0.09), (0.8, 0, 0.11), 0.07, 0.045, m, 1)
        _rama((0.1, 0, 0.12), (0.45, -0.1, 0.38), 0.04, 0.022, m, 2)
        _rama((-0.3, 0, 0.12), (-0.55, 0.05, 0.34), 0.035, 0.02, m, 3)
        ps = [(0.5, -0.12, 0.42), (-0.6, 0.05, 0.38)]
    else:
        _rama((-0.95, 0, 0.09), (-0.12, 0, 0.34), 0.07, 0.055, m, 1)
        _rama((0.95, 0, 0.09), (0.12, -0.05, 0.3), 0.045, 0.055, m, 2)
        _rama((0.5, -0.02, 0.2), (0.75, -0.1, 0.42), 0.035, 0.02, m, 3)
        for k in range(5):
            _rama((-0.1, 0, 0.34), (-0.02 + 0.03 * k, -0.02, 0.44 - 0.03 * k), 0.014, 0.004, mat("astilla", (236, 196, 140), 0.8), k)
        ps = [(0.8, -0.12, 0.46)]
    for (x, y, z) in ps:
        o = sphere((x, y, z), (0.13, 0.03, 0.075), h, name="hoja")
        o.rotation_euler = (0, -0.6, 0)
    cam(sc, (0, 0, 0.2), 2.2, height=0.9)
    return sc


def leaves28():
    sc = setup()
    rnd = random.Random(4)
    C = [mat(f"seca{k}", c, 0.8) for k, c in enumerate([(232, 140, 50), (206, 98, 44), (244, 186, 70), (178, 112, 60)])]
    for i in range(95):
        a, q = rnd.uniform(0, 6.283), rnd.random() ** 0.6
        x, y = 0.95 * q * math.cos(a), 0.6 * q * math.sin(a)
        z = 0.34 * (1 - q) * rnd.uniform(0.4, 1.0) + 0.03
        o = sphere((x, y, z), (0.15, 0.085, 0.012), C[i % 4], seg=16, name="hoja")
        o.rotation_euler = (rnd.uniform(-0.7, 0.7), rnd.uniform(-0.7, 0.7), rnd.uniform(0, 6.28))
    cam(sc, (0, 0, 0.15), 2.3, height=1.6)
    return sc


def bush28():
    """Disfraz: arbustito tupido con flores, que se apoya sobre la cabeza de Toto como un gran sombrero."""
    sc = setup()
    rnd = random.Random(9)
    V = [mat(f"arb28{k}", c, 0.8) for k, c in enumerate([(56, 168, 84), (88, 200, 92), (118, 218, 96)])]
    for (x, z, r) in [(0, 0.42, 0.5), (-0.5, 0.3, 0.36), (0.5, 0.3, 0.36), (-0.25, 0.68, 0.34), (0.28, 0.7, 0.33)]:
        sphere((x, 0, z), (r, r * 0.8, r), V[0], name="arb")
        for i in range(int(520 * r)):
            d = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))).normalized()
            o = sphere((x + d.x * r, d.y * r * 0.8, z + d.z * r), (0.1, 0.055, 0.018), V[rnd.randint(0, 2)], seg=14, name="hoja")
            o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    for (x, z, c) in [(-0.45, 0.45, (255, 120, 170)), (0.2, 0.9, (255, 215, 80)), (0.55, 0.42, (255, 255, 255)), (-0.05, 0.4, (190, 130, 255))]:
        for k in range(5):
            a = k * 2 * math.pi / 5
            sphere((x + 0.075 * math.cos(a), -0.47, z + 0.075 * math.sin(a)), (0.06, 0.025, 0.06), mat(f"pet{c}", c, 0.5), seg=18, name="petalo")
        sphere((x, -0.5, z), (0.045, 0.025, 0.045), mat("cen", (255, 180, 50) if c != (255, 215, 80) else (255, 120, 60), 0.5), seg=18, name="petalo")
    cam(sc, (0, 0, 0.5), 2.0, height=0.8)
    return sc


OBJS = dict(egg28=egg28, egg28_crack=egg28_crack, egg28_eyes=egg28_eyes, shell28=shell28, twig28=twig28,
            twig28_rota=lambda: twig28(True), leaves28=leaves28, bush28=bush28)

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
