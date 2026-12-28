"""Piezas compartidas por los escenarios nuevos (26/12): torno, telas con pliegues, pared con ventana de verdad, farolito,
tronco, piedras... Todo en 3D y con curvas suaves. `armando(f)` arma un tema con las mallas compartidas (rápido)."""
import math
import random

import bpy

import escenarios as S
import valle as V
from escenarios import mat, torus
from plaza import arbol, caja, malla, mancha, pasto  # noqa: F401
from valle import cone, cyl, rod, sph

BLANCO = (255, 252, 245)


def disco(loc, r, m, depth=0.04, sc=(1, 1, 1), v=48):
    """Círculo plano que mira hacia la cámara (el S.disc viejo pisa la escala de las mallas compartidas)."""
    return cyl(loc, r, depth, m, rot=(math.pi / 2, 0, 0), v=v)


def armando(f):
    def g():
        V._MALLA.clear()
        viejo = S.sph, S.cyl, S.cone, S.disc
        S.sph, S.cyl, S.cone, S.disc = sph, cyl, cone, disco
        try:
            f()
        finally:
            S.sph, S.cyl, S.cone, S.disc = viejo
    return g


def torno(loc, perfil, m, esc=(1, 1), n=64, rot=0.0):
    """Pieza de revolución: perfil = [(radio, z)] de abajo a arriba; esc estira en x e y (bañera, taza, lavatorio)."""
    x, y, z = loc
    vs, fs, c, s = [], [], math.cos(rot), math.sin(rot)
    for (r, h) in perfil:
        for k in range(n):
            a = 2 * math.pi * k / n
            u, v = r * esc[0] * math.cos(a), r * esc[1] * math.sin(a)
            vs.append((x + u * c - v * s, y + u * s + v * c, z + h))
    for i in range(len(perfil) - 1):
        for k in range(n):
            a, b = i * n + k, i * n + (k + 1) % n
            fs.append((a, b, b + n, a + n))
    if perfil[0][0] > 0.01:
        fs.append(tuple(range(n))[::-1])
    if perfil[-1][0] > 0.01:
        fs.append(tuple((len(perfil) - 1) * n + k for k in range(n)))
    o = malla(vs, fs, m)
    mo = o.modifiers.new("n", "EDGE_SPLIT")
    mo.split_angle = math.radians(50)
    return o


def curva(pts, r, m, n=8, v=18):
    """Caño o rama curva que pasa por los puntos (Catmull-Rom)."""
    P = [pts[0]] + list(pts) + [pts[-1]]
    q = []
    for i in range(1, len(P) - 2):
        for k in range(n):
            t = k / n
            q.append(tuple(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
                           for a, b, c, d in zip(P[i - 1], P[i], P[i + 1], P[i + 2])))
    q.append(tuple(pts[-1]))
    R = r if callable(r) else (lambda t: r)
    from mathutils import Vector  # un solo caño continuo (sin anillos en las uniones)
    Q = [Vector(p) for p in q]
    vs, fs, N, u = [], [], len(Q), None
    for k, p in enumerate(Q):
        d = (Q[min(N - 1, k + 1)] - Q[max(0, k - 1)]).normalized()
        u = (d.orthogonal() if u is None else u - d * u.dot(d)).normalized()
        w, rr = d.cross(u), R(k / (N - 1))
        vs += [tuple(p + rr * (math.cos(2 * math.pi * i / v) * u + math.sin(2 * math.pi * i / v) * w)) for i in range(v)]
    for k in range(N - 1):
        fs += [(k * v + i, k * v + (i + 1) % v, (k + 1) * v + (i + 1) % v, (k + 1) * v + i) for i in range(v)]
    malla(vs, fs, m)
    for p, rr in ((q[0], R(0)), (q[-1], R(1))):
        sph(p, (rr,) * 3, m, seg=20)
    return q


def tela(p0, p1, z0, z1, m, amp=0.07, ondas=5, eje="x", recoge=0.0):
    """Tela colgada con pliegues entre p0 y p1 (sobre x o y). recoge 0..1: se junta hacia p0 abajo."""
    n, h = 80, 24
    vs = []
    for j in range(h + 1):
        t = j / h
        z = z1 + (z0 - z1) * t
        for i in range(n + 1):
            u = i / n * (1 - recoge * math.sin(t * math.pi * 0.62))
            q = amp * (0.35 + 0.65 * t) * math.sin(u * ondas * 2 * math.pi)
            a = p0[0] + (p1[0] - p0[0]) * u
            b = p0[1] + (p1[1] - p0[1]) * u
            vs.append((a, b + q, z) if eje == "x" else (a + q, b, z))
    fs = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(h) for i in range(n)]
    return malla(vs, fs, m, 0.03)


def pared_con_hueco(x0, x1, z0, z1, m, marco, y=9.0, zmin=-1, zmax=17, medio=True):
    """Pared del fondo con un hueco de verdad y su marco blanco con travesaños y repisa."""
    for (a, b, c, d) in [(-20, x0, zmin, zmax), (x1, 20, zmin, zmax), (x0, x1, zmin, z0), (x0, x1, z1, zmax)]:
        if d > c:
            caja(((a + b) / 2, y, (c + d) / 2), ((b - a) / 2, 0.2, (d - c) / 2), m, 0.0)
    for (a, b, c, d) in [(x0 - 0.22, x0 + 0.02, z0 - 0.2, z1 + 0.2), (x1 - 0.02, x1 + 0.22, z0 - 0.2, z1 + 0.2),
                         (x0 - 0.2, x1 + 0.2, z0 - 0.2, z0 + 0.02), (x0 - 0.2, x1 + 0.2, z1 - 0.02, z1 + 0.2)]:
        caja(((a + b) / 2, y - 0.25, (c + d) / 2), ((b - a) / 2, 0.2, (d - c) / 2), marco, 0.05)
    if medio:
        caja(((x0 + x1) / 2, y - 0.3, (z0 + z1) / 2), (0.05, 0.05, (z1 - z0) / 2), marco, 0.02)
        caja(((x0 + x1) / 2, y - 0.3, (z0 + z1) / 2), ((x1 - x0) / 2, 0.05, 0.05), marco, 0.02)
    caja(((x0 + x1) / 2, y - 0.5, z0 - 0.24), ((x1 - x0) / 2 + 0.42, 0.34, 0.06), marco, 0.05)


def puerta(x, y, facing, col, w=1.9, h=3.7):
    """Puerta en una pared de costado, con paneles, picaporte y estrellita."""
    f = facing
    M, D = mat("ptamarco", BLANCO, 0.4), tuple(min(255, int(c * 1.12 + 8)) for c in col)
    caja((x, y, h / 2 + 0.1), (0.12, w / 2 + 0.22, h / 2 + 0.2), M, 0.06)
    caja((x + f * 0.08, y, h / 2), (0.1, w / 2, h / 2), mat(f"pta{col}", col, 0.5), 0.06)
    for z in (0.95, 2.45):
        caja((x + f * 0.17, y, z), (0.04, w / 2 - 0.25, 0.55), mat(f"ptap{col}", D, 0.5), 0.08)
    sph((x + f * 0.26, y - (w / 2 - 0.22), 1.72), (0.11,) * 3, mat("laton", (244, 194, 84), 0.25), seg=32)
    e = S.star((0, 0, 0), 0.26, mat("doorstar", (255, 220, 90), 0.4), 0.05)
    e.location, e.rotation_euler = (x + f * 0.16, y, 3.3), (0, 0, math.pi / 2)


def piso_madera(claro=(0.85, 0.62, 0.40), oscuro=(0.66, 0.43, 0.25), ancho=0.72):
    """Piso de tablas: cada tabla con su tono, veta suave y junta fina."""
    r = random.Random(3)
    for k in range(-28, 29):
        y = k * ancho
        x = -20 + r.uniform(0, 4)
        a = -20.0
        while a < 20:
            t = r.randint(0, 3)
            c = [int(255 * (oscuro[i] + (claro[i] - oscuro[i]) * (0.55 + 0.15 * t)) ** (1 / 2.2)) for i in range(3)]
            caja(((a + x) / 2, y, -0.05), ((x - a) / 2 - 0.012, ancho / 2 - 0.012, 0.05), mat(f"tabla{t}", tuple(c), 0.55), 0.012)
            a, x = x, x + r.uniform(3.5, 5.5)
    caja((0, 0, -0.12), (20, 20, 0.03), mat("junta", (150, 100, 66), 0.9), 0.0)


def farolito(x, y, z, s=1.0, col=(255, 206, 110), marco=(214, 96, 76)):
    M, L = mat(f"farm{marco}", marco, 0.35), mat(f"farl{col}", col, 0.3, emis=1.6)
    torno((x, y, z), [(0.10 * s, -0.2 * s), (0.17 * s, -0.12 * s), (0.17 * s, 0.12 * s), (0.10 * s, 0.2 * s)], L, n=28)
    for dz, r in ((-0.21, 0.15), (0.21, 0.15)):
        cyl((x, y, z + dz * s), r * s, 0.05 * s, M, v=28)
    cone((x, y, z + 0.29 * s), 0.17 * s, 0.03 * s, 0.13 * s, M, v=28)
    for k in range(4):
        a = k * math.pi / 2 + 0.785
        rod((x + 0.165 * s * math.cos(a), y + 0.165 * s * math.sin(a), z - 0.2 * s), (x + 0.165 * s * math.cos(a), y + 0.165 * s * math.sin(a), z + 0.2 * s), 0.014 * s, M, v=8)
    torus((x, y, z + 0.4 * s), 0.07 * s, 0.014 * s, M, rot=(math.pi / 2, 0, 0))


def arbusto(x, y, r, col=(95, 195, 80), flores=(255, 255, 255), sd=1):
    te = bpy.data.textures.new("arb", "VORONOI")
    te.noise_scale = 0.24
    for (dx, dy, k, q) in [(0, 0, 1.0, 0), (0.62, -0.1, 0.72, 1), (-0.66, 0.0, 0.68, 1), (0.1, -0.35, 0.7, 0)]:
        o = sph((x + dx * r, y + dy * r, 0.3 * r), (r * k, 0.85 * r * k, 0.78 * r * k), mat(f"arb{col}{q}", tuple(min(255, int(c * (1 + 0.14 * q))) for c in col), 0.85), seg=64)
        d = o.modifiers.new("d", "DISPLACE")
        d.texture, d.strength, d.mid_level = te, -0.09, 0.4
    g = random.Random(sd)
    for _ in range(9 if flores else 0):
        a, h = g.uniform(3.4, 6.0), g.uniform(0.2, 0.85)
        p = (x + 0.98 * r * math.cos(a) * math.sqrt(1 - (h * 0.75) ** 2), y - 0.05 + 0.88 * r * math.sin(a) * math.sqrt(1 - (h * 0.75) ** 2), 0.3 * r + 0.8 * r * h)
        for k in range(5):
            b = k * 1.2566
            sph((p[0] + 0.055 * math.cos(b), p[1] - 0.03, p[2] + 0.055 * math.sin(b)), (0.045, 0.025, 0.045), mat(f"arbf{flores}", flores, 0.5), seg=12)
        sph((p[0], p[1] - 0.055, p[2]), (0.035,) * 3, mat("arbc", (255, 206, 70), 0.5), seg=12)


def hongo(x, y, s, col=(240, 74, 74), luz=0.0):
    torno((x, y, 0), [(0.17 * s, 0), (0.12 * s, 0.18 * s), (0.11 * s, 0.42 * s), (0.15 * s, 0.52 * s)], mat("hpie", (255, 245, 225), 0.6), n=28)
    torno((x, y, 0.46 * s), [(0.12 * s, 0.03 * s), (0.42 * s, 0.0), (0.45 * s, 0.07 * s), (0.38 * s, 0.22 * s), (0.22 * s, 0.35 * s), (0.02 * s, 0.4 * s)], mat(f"hsom{col}", col, 0.35, emis=luz), n=40)
    for (a, h) in [(-1.57, 0.2), (-2.5, 0.14), (-0.6, 0.15), (-1.1, 0.31), (-2.1, 0.32), (0.4, 0.2), (3.4, 0.2)]:
        r = 0.415 * s * math.sqrt(max(0.0, 1 - (h / 0.42) ** 2)) * 1.02
        sph((x + r * math.cos(a), y + r * math.sin(a), 0.46 * s + h * s), (0.06 * s,) * 3, mat("hpunto", BLANCO, 0.5), seg=16)


def piedra(x, y, r, col=(182, 178, 196), z=0.0, sd=0):
    te = bpy.data.textures.new("pi", "CLOUDS")
    te.noise_scale = 0.9 * r
    o = sph((x, y, z + 0.12 * r), (r, 0.82 * r, 0.62 * r), mat(f"pied{col}", col, 0.85), seg=48)
    o.rotation_euler = (0, 0, sd * 1.3)
    d = o.modifiers.new("d", "DISPLACE")
    d.texture, d.strength, d.mid_level, d.texture_coords = te, 0.22 * r, 0.5, "GLOBAL"


def matas(zona, n, libre, sd=4, col=(104, 192, 76)):
    r = random.Random(sd)
    for _ in range(n):
        x, y = r.uniform(*zona[0]), r.uniform(*zona[1])
        if libre(x, y):
            continue
        for k in (-1, 0, 1):
            cone((x + k * 0.06, y, 0.13), 0.028, 0.0, 0.27, mat(f"mata{col}", col, 0.9), rot=(0, k * 0.35, 0))


def flores(x, y, n, sd, sx=0.9, sy=0.45, cols=((255, 110, 150), (255, 206, 70), (255, 255, 255), (190, 130, 255), (255, 150, 90))):
    r = random.Random(sd)
    for _ in range(n):
        S.big_flower(x + r.uniform(-sx, sx), y + r.uniform(-sy, sy), r.uniform(0.3, 0.55), cols[r.randint(0, len(cols) - 1)], lambda c: c, r)


def lomas(tonos=((150, 214, 176), (128, 208, 140), (112, 204, 116))):
    a, b, c = tonos
    for (x, y, sx, sz, k) in [(-26, 52, 22, 7, a), (22, 54, 26, 8, a), (0, 46, 24, 4.5, b), (-20, 34, 13, 3.8, c), (20, 34, 15, 4.2, c),
                              (-46, 14, 16, 8, a), (46, 14, 16, 8, a), (-40, -14, 14, 6, b), (40, -14, 14, 6, b)]:
        sph((x, y, -1), (6, sx, sz) if abs(x) > abs(y) else (sx, 6, sz), mat("hill" + str(k), k, 0.9, emis=0.12), seg=64)


def anochecer(luces=("casav", "luz", "farl", "globol", "guir")):
    """El mismo escenario de noche: todo más oscuro y azulado; lo que se llama como una luz queda prendido. Luna y estrellas."""
    for m in bpy.data.materials:
        b = m.node_tree and m.node_tree.nodes.get("Principled BSDF")
        if not b:
            continue
        prende = m.name.startswith(luces)
        socks = [b.inputs["Base Color"]]
        for n in m.node_tree.nodes:
            if n.type == "VALTORGB" and not prende:
                for e in n.color_ramp.elements:
                    e.color = [e.color[k] * (0.42, 0.50, 0.78)[k] for k in range(3)] + [1]
        if prende:
            c = (1.0, 0.72, 0.28, 1) if m.name.startswith(("casav", "vent")) else tuple(b.inputs["Base Color"].default_value)
            b.inputs["Base Color"].default_value = c
            b.inputs["Emission Color"].default_value = c
            b.inputs["Emission Strength"].default_value = max(1.3, b.inputs["Emission Strength"].default_value)
            continue
        if m.name.startswith(("cloud", "mar")):   # nubes y mar traían luz propia de día (28/12)
            b.inputs["Emission Strength"].default_value *= 0.22 if m.name.startswith("cloud") else 0.45
            if m.name.startswith("cloud"):
                b.inputs["Base Color"].default_value = [b.inputs["Base Color"].default_value[k] * (0.42, 0.46, 0.72)[k] for k in range(3)] + [1]
        for q in socks + [b.inputs["Emission Color"]]:
            q.default_value = [q.default_value[k] * (0.42, 0.50, 0.78)[k] + (0.004, 0.007, 0.02)[k] for k in range(3)] + [1]
    for o in list(bpy.data.objects):
        if o.material_slots and o.material_slots[0].material and o.material_slots[0].material.name == "sunball":
            bpy.data.objects.remove(o, do_unlink=True)
    sph((-12, 40, 14), (2.0,) * 3, mat("moon", (255, 245, 200), 0.5, emis=2.5))


def luna(loc, k):
    """Mueve y agranda la luna que puso `anochecer`."""
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.material_slots and o.material_slots[0].material and o.material_slots[0].material.name.startswith("moon"):
            o.location, o.scale = loc, [v * k for v in o.scale]


def faroles(puntos, col=(1.0, 0.72, 0.4), r=0.4):
    """Luces cálidas sin sombra: puntos = [(x, y, z, fuerza)]."""
    for (x, y, z, e) in puntos:
        L = bpy.data.lights.new("farol", "POINT")
        L.energy, L.color, L.shadow_soft_size, L.use_shadow = e, col, r, False
        o = bpy.data.objects.new("farol", L)
        bpy.context.scene.collection.objects.link(o)
        o.location = (x, y, z)


def relleno(e=0.8, col=(0.86, 0.94, 1.0), rot=(1.15, 0, -0.5)):
    """Luz suave de frente y sin sombra: las caras a contraluz no quedan negras."""
    L = bpy.data.lights.new("relleno", "SUN")
    L.energy, L.color, L.use_shadow = e, col, False
    o = bpy.data.objects.new("relleno", L)
    bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = rot
