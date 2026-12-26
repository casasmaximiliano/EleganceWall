"""La playa (26/12): mar con espuma, palmeras, sombrilla y toallas, castillo de arena grande, bote, puesto de helados y un faro lejos."""
import math
import random

import bpy

import escenarios as S
import piezas as Z
import valle as V
from escenarios import mat, torus
from piezas import BLANCO, caja, curva, malla, piedra, torno
from valle import cone, cyl, rod, sph

ORILLA = lambda x: 9.4 + 0.7 * math.sin(x * 0.22 + 0.6) + 0.35 * math.sin(x * 0.61)  # noqa: E731
CASTILLO, BOTE, PUESTO, SOMBRILLA = (5.6, 3.6), (8.6, 7.4), (-9.6, 6.6), (-4.8, 4.6)
ROJO, AMAR, AZUL, VERDE, VIOL, NAR = (240, 74, 88), (255, 206, 64), (66, 150, 245), (76, 200, 120), (164, 116, 236), (255, 146, 60)


def arena():
    A = mat("arena", (250, 224, 164), 0.95)
    nt = A.node_tree
    no, tc, ra = nt.nodes.new("ShaderNodeTexNoise"), nt.nodes.new("ShaderNodeNewGeometry"), nt.nodes.new("ShaderNodeValToRGB")
    no.inputs["Scale"].default_value = 0.7
    nt.links.new(tc.outputs["Position"], no.inputs["Vector"])
    ra.color_ramp.elements[0].position, ra.color_ramp.elements[1].position = 0.36, 0.64
    ra.color_ramp.elements[0].color = (*[S.srgb2lin(v) for v in (240, 206, 142)], 1)
    ra.color_ramp.elements[1].color = (*[S.srgb2lin(v) for v in (255, 234, 182)], 1)
    nt.links.new(no.outputs["Fac"], ra.inputs["Fac"])
    nt.links.new(ra.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    S.ground(A, bumps=0.12)
    cyl((0, -40, -0.35), 90, 0.5, A, v=96)


def franja(d0, d1, z, m, x0=-90, x1=90, n=360, onda=0.0):
    vs = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        w = onda * math.sin(x * 1.3) + 0.5 * onda * math.sin(x * 2.9 + 1)
        vs += [(x, ORILLA(x) + d0 + w, z), (x, ORILLA(x) + d1 + 0.6 * w, z)]
    return malla(vs, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], m, 0.0, False)


def mar():
    franja(-0.55, 0.6, 0.085, mat("arenam", (222, 184, 124), 0.5), onda=0.12)
    franja(0.0, 5, 0.10, mat("mar0", (158, 236, 238), 0.45, emis=0.22), onda=0.16)
    franja(2.6, 14, 0.105, mat("mar1", (98, 214, 238), 0.45, emis=0.25), onda=0.22)
    franja(8.5, 300, 0.11, mat("mar2", (64, 186, 240), 0.5, emis=0.28), x0=-300, x1=300, onda=0.3)
    E = mat("espumam", (255, 255, 255), 0.7, emis=0.12)
    franja(-0.12, 0.3, 0.125, E, onda=0.16), franja(1.6, 1.78, 0.115, E, onda=0.2), franja(3.6, 3.74, 0.12, E, onda=0.24)
    r = random.Random(3)
    for k in range(70):  # olitas
        x, y = r.uniform(-30, 30), r.uniform(15, 48)
        L = r.uniform(0.7, 1.8)
        vs = [(x + L * (t / 6 - 1), y + 0.18 * math.sin(math.pi * t / 12) * (1 if t % 13 == t else 1), 0.13) for t in range(13)]
        vs += [(x + L * (t / 6 - 1), y + 0.18 * math.sin(math.pi * t / 12) + 0.16 * math.sin(math.pi * t / 12) + 0.01, 0.13) for t in range(13)]
        malla(vs, [(t, t + 1, t + 14, t + 13) for t in range(12)], E, 0.0, False)


def sombrilla(x, y):
    inc = 0.16
    top = (x + 2.9 * math.sin(inc), y, 2.9 * math.cos(inc))
    rod((x, y, -0.1), top, 0.05, mat("palo", BLANCO, 0.4), v=18)
    n, g, C = 8, 8, [ROJO, (255, 252, 245)]
    for k in range(n):
        vs, fs = [], []
        for i in range(g + 1):
            p = i / g
            for j in range(g + 1):
                a = 2 * math.pi * (k + j / g) / n
                R = 1.95 * p * (1 - 0.06 * math.sin(math.pi * j / g))
                u, v, h = R * math.cos(a), R * math.sin(a), 0.62 * (1 - p * p) - 0.05
                vs.append((top[0] + u * math.cos(inc) + h * math.sin(inc), top[1] + v, top[2] - 0.45 - u * math.sin(inc) + h * math.cos(inc)))
        for i in range(g):
            for j in range(g):
                b = i * (g + 1) + j
                fs.append((b, b + 1, b + g + 2, b + g + 1))
        malla(vs, fs, mat(f"som{k % 2}", C[k % 2], 0.7), 0.03)
    sph((top[0] + 0.05, y, top[2] + 0.2), (0.09,) * 3, mat("somb", AMAR, 0.3), seg=24)


def toalla(x, y, rz, a, b):
    c, s = math.cos(rz), math.sin(rz)
    for k in range(7):
        d = -1.05 + k * 0.35
        caja((x + d * c, y + d * s, 0.13), (0.176, 0.55, 0.02), mat(f"toap{[a, b][k % 2]}", [a, b][k % 2], 0.96), 0.01, (0, 0, rz))


def castillo(x, y, s=1.0):
    A, B = mat("cast", (242, 202, 128), 0.95), mat("cast2", (226, 180, 106), 0.95)
    cone((x, y, 0.04), 1.95 * s, 1.45 * s, 0.4, B, v=64)
    q = lambda a, b, h: (x + a * s, y + b * s, 0.2 + h * s)  # noqa: E731

    def torre(a, b, r, h, techo):
        cone(q(a, b, h / 2), r * 1.08 * s, r * s, h * s, A, v=40)
        torus(q(a, b, h), r * s, 0.05 * s, B)
        for k in range(8):
            t = k * math.pi / 4
            caja(q(a + r * 0.9 * math.cos(t), b + r * 0.9 * math.sin(t), h + 0.08), (0.075 * s, 0.06 * s, 0.09 * s), A, 0.02, (0, 0, t))
        if techo:
            cone(q(a, b, h + 0.32), r * 0.86 * s, 0.01, 0.62 * s, B, v=40)
            rod(q(a, b, h + 0.6), q(a, b, h + 0.98), 0.013, mat("palo", BLANCO, 0.4), v=8)
            p = q(a, b, h + 0.96)
            malla([p, (p[0] + 0.26 * s, p[1], p[2] - 0.08 * s), (p[0], p[1], p[2] - 0.17 * s)], [(0, 1, 2)], mat(f"bant{techo}", techo, 0.6), 0.015, False)
        caja(q(a, b - r * 1.02, h * 0.62), (0.05 * s, 0.03, 0.1 * s), mat("hueco", (150, 106, 62), 0.95), 0.03)
    torre(-0.85, -0.45, 0.32, 0.8, ROJO), torre(0.85, -0.45, 0.32, 0.8, AZUL), torre(0.0, 0.35, 0.45, 1.25, AMAR), torre(-0.8, 0.6, 0.28, 0.7, None), torre(0.8, 0.6, 0.28, 0.7, None)
    caja(q(0, -0.48, 0.24), (0.72 * s, 0.11 * s, 0.26 * s), A, 0.03)
    for k in range(5):
        caja(q(-0.44 + k * 0.22, -0.48, 0.55), (0.06 * s, 0.11 * s, 0.07 * s), A, 0.02)
    caja(q(0, -0.6, 0.15), (0.14 * s, 0.02, 0.17 * s), mat("hueco", (150, 106, 62), 0.95), 0.03)
    for (a, b, c) in [(-1.2, -1.0, (255, 170, 190)), (0.5, -1.25, (255, 250, 240)), (1.35, -0.85, (190, 150, 240))]:
        caracola(x + a * s, y + b * s, 0.2, c)


def caracola(x, y, z, c):
    for k in range(7):
        a = -0.9 + k * 0.3
        sph((x + 0.1 * math.sin(a), y, z + 0.02 + 0.1 * math.cos(a)), (0.035, 0.04, 0.1), mat(f"carac{c}", c, 0.4), seg=16)


def estrella(x, y, c, rz=0.3):
    for k in range(5):
        a = rz + k * 1.2566
        o = cone((x + 0.13 * math.cos(a), y + 0.13 * math.sin(a), 0.14), 0.085, 0.03, 0.26, mat(f"estm{c}", c, 0.8), v=20)
        o.rotation_euler = (math.pi / 2, 0, a + math.pi / 2)
    sph((x, y, 0.15), (0.1, 0.1, 0.06), mat(f"estm{c}", c, 0.8), seg=24)


def bote(x, y):
    n, m = 40, 8
    rz, vs, fs = 0.35, [], []
    c, s = math.cos(rz), math.sin(rz)
    for i in range(n + 1):
        t = -1 + 2 * i / n
        w, h = 0.78 * (1 - abs(t) ** 2.6), 0.72 + 0.32 * t * t
        for j in range(m + 1):
            a = math.pi * j / m
            u, v, z = 1.9 * t, -w * math.cos(a), 0.12 + h * (1 - math.sin(a) ** 0.8)
            vs.append((x + u * c - v * s, y + u * s + v * c, z))
    for i in range(n):
        fs += [(i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j) for j in range(m)]
    malla(vs, fs, mat("bote", AZUL, 0.4), 0.07)
    for l_ in (0, m):
        curva([vs[i * (m + 1) + l_] for i in range(0, n + 1, 4)], 0.06, mat("boteb", BLANCO, 0.4), n=3)
    for t in (-0.75, 0.55):
        caja((x + t * c, y + t * s, 0.62), (0.16, 0.62, 0.04), mat("botem", (226, 164, 100), 0.6), 0.03, (0, 0, rz))
    for l_ in (-1, 1):
        rod((x - 0.2 * c - l_ * 0.75 * s, y - 0.2 * s + l_ * 0.75 * c, 0.9), (x + 1.2 * c - l_ * 1.5 * s, y + 1.2 * s + l_ * 1.5 * c, 0.25), 0.04, mat("botem", (226, 164, 100), 0.6), v=14)


def puesto(x, y):
    """Puesto de helados con toldo a rayas."""
    caja((x, y, 0.6), (1.35, 0.6, 0.6), mat("pue", (255, 176, 200), 0.5), 0.08)
    caja((x, y - 0.1, 1.24), (1.5, 0.75, 0.06), mat("pueb", BLANCO, 0.4), 0.05)
    for a in (-1.25, 1.25):
        for b in (-0.5, 0.5):
            rod((x + a, y + b, 0), (x + a, y + b, 2.75), 0.05, mat("palo", BLANCO, 0.4), v=16)
    for k in range(9):
        d = -1.6 + k * 0.4
        malla([(x + d + u * 0.4, y + 0.75 - 1.75 * t, 3.05 - 0.75 * t * t) for t in [i / 8 for i in range(9)] for u in (0, 1)],
              [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(8)], mat(f"told{k % 2}", [(66, 190, 214), (255, 252, 245)][k % 2], 0.7), 0.04)
        Z.disco((x + d + 0.2, y - 1.0, 2.28), 0.2, mat(f"told{k % 2}", [(66, 190, 214), (255, 252, 245)][k % 2], 0.7), 0.04)
    for k, c in enumerate([(255, 140, 170), (150, 220, 190), (255, 226, 140)]):  # helados gigantes en el mostrador
        a = x - 0.75 + k * 0.75
        cone((a, y - 0.2, 1.52), 0.04, 0.17, 0.46, mat("barqui", (232, 176, 104), 0.8), v=28)
        sph((a, y - 0.2, 1.86), (0.21,) * 3, mat(f"hel{k}", c, 0.6), seg=36)
        sph((a + 0.03, y - 0.2, 2.08), (0.05,) * 3, mat("cerez", ROJO, 0.2), seg=18)
    q = (x, y - 0.64, 0.62)  # cartel: un helado
    Z.disco(q, 0.42, mat("cart", (255, 246, 214), 0.6), 0.05)
    S.flat([(-0.14, 0.02), (0.14, 0.02), (0, -0.32)], mat("barqui", (232, 176, 104), 0.8), (q[0], q[1] - 0.05, q[2]), 0.04)
    Z.disco((q[0], q[1] - 0.05, q[2] + 0.1), 0.17, mat("hel0", (255, 140, 170), 0.6), 0.05)


def faro(x, y, s):
    sph((x, y, -0.4), (7, 4, 1.7), mat("isla", (150, 206, 130), 0.9), seg=48)
    for k in range(6):
        cone((x, y, 1.2 + s * (0.5 + k)), (0.95 - 0.08 * k) * s * 0.9, (0.87 - 0.08 * k) * s * 0.9, s, mat(f"faro{k % 2}", [(255, 252, 245), ROJO][k % 2], 0.6), v=36)
    cyl((x, y, 1.2 + 6.4 * s), 0.42 * s, 0.75 * s, mat("luzf", (255, 240, 180), 0.3, emis=1.2), v=28)
    cone((x, y, 1.2 + 7.1 * s), 0.62 * s, 0.05, 0.6 * s, mat("faro1", ROJO, 0.6), v=36)


def playa_build():
    arena(), mar(), sombrilla(*SOMBRILLA)
    x, y = SOMBRILLA
    toalla(x - 0.1, y - 0.55, 1.2, (255, 206, 64), (255, 252, 245)), toalla(x + 1.65, y - 0.35, 1.35, (110, 196, 240), (255, 252, 245))
    castillo(*CASTILLO, 1.05), bote(*BOTE), puesto(*PUESTO), faro(20, 78, 1.5)
    for a in [(-12.4, 8.4, 1.35, 0.3, 0.2, 1), (11.8, 9.6, 1.3, 0.3, 2.9, 2), (-7.0, 9.0, 1.05, 0.35, 2.6, 3), (13.6, 3.0, 1.4, 0.3, 3.2, 4), (-14.2, 1.6, 1.45, 0.3, 0.1, 5), (-16, -4, 1.4, 0.25, 0.3, 6), (16, -4, 1.4, 0.25, 3.0, 7), (-18, 9, 1.5, 0.3, 0.4, 8), (18.5, 9, 1.5, 0.3, 2.8, 9)]:
        V.palmera(*a)
    for (x, y, c, rz) in [(-1.6, 0.4, (255, 140, 100), 0.3), (2.6, 7.0, (255, 180, 80), 0.9), (-7.4, 1.2, (240, 110, 140), 0.1), (9.0, 0.6, (255, 140, 100), 0.6)]:
        estrella(x, y, c, rz)
    for (x, y, c) in [(-2.9, 7.2, (255, 170, 190)), (3.4, 0.6, (255, 250, 240)), (-6.0, -1.4, (190, 150, 240)), (7.4, -0.8, (255, 206, 140)), (0.6, 8.0, (255, 250, 240))]:
        caracola(x, y, 0.1, c)
    # pelota a gajos, balde y pala
    bx, by, R = 2.7, 4.5, 0.5
    for k in range(6):
        vs, fs, g = [], [], 10
        for i in range(g + 1):
            for j in range(g + 1):
                a, b = math.pi / 3 * (k + j / g), math.pi * i / g
                p = (R * math.sin(b) * math.cos(a), R * math.sin(b) * math.sin(a), R * math.cos(b))
                vs.append((bx + p[0] * 0.9 + p[2] * 0.44, by + p[1], 0.08 + R - p[0] * 0.44 + p[2] * 0.9))
        for i in range(g):
            fs += [(i * (g + 1) + j, i * (g + 1) + j + 1, (i + 1) * (g + 1) + j + 1, (i + 1) * (g + 1) + j) for j in range(g)]
        malla(vs, fs, mat(f"pelg{k}", [ROJO, (255, 252, 245), AMAR, (255, 252, 245), AZUL, (255, 252, 245)][k], 0.25), 0.0)
    kx, ky = 7.9, 3.0
    torno((kx, ky, 0.08), [(0.2, 0), (0.28, 0.42), (0.3, 0.44), (0.27, 0.44), (0.19, 0.06)], mat("balde", ROJO, 0.3))
    sph((kx, ky, 0.48), (0.25, 0.25, 0.1), mat("cast", (242, 202, 128), 0.95), seg=28)
    curva([(kx - 0.28, ky, 0.5), (kx - 0.2, ky - 0.1, 0.78), (kx + 0.2, ky - 0.1, 0.78), (kx + 0.28, ky, 0.5)], 0.02, mat("baldem", AMAR, 0.3), n=6)
    rod((kx + 0.55, ky - 0.2, 0.12), (kx + 0.95, ky + 0.1, 0.5), 0.035, mat("pala", AZUL, 0.3), v=14)
    caja((kx + 0.48, ky - 0.25, 0.13), (0.13, 0.1, 0.025), mat("pala", AZUL, 0.3), 0.02, (0, 0.5, 0.7))
    for k, c in enumerate([(66, 190, 214), (255, 146, 60)]):  # tablas de surf clavadas en la arena
        o = sph((-7.6 + k * 0.62, 7.9 + 0.1 * k, 1.25), (0.32, 0.06, 1.4), mat(f"surf{k}", c, 0.3), seg=48)
        o.rotation_euler = (0.1, 0.06 - 0.12 * k, 0)
        o = sph((-7.6 + k * 0.62, 7.87 + 0.1 * k, 1.25), (0.09, 0.06, 1.3), mat("surfr", BLANCO, 0.3), seg=40)
        o.rotation_euler = (0.1, 0.06 - 0.12 * k, 0)
    for (x, y, r, sd) in [(-13, 10.5, 0.9, 1), (-12, 11.2, 0.6, 2), (13.4, 11.2, 0.9, 3), (12.4, 11.9, 0.55, 4), (-11.6, 3.8, 0.5, 5)]:
        piedra(x, y, r, (196, 186, 190), sd=sd)
    for (x, y, c) in [(-3, 17, ROJO), (3, 18.5, AMAR), (9, 17.5, ROJO), (-10, 18.5, AMAR)]:  # boyas
        sph((x, y, 0.2), (0.28, 0.28, 0.24), mat(f"boya{c}", c, 0.3), seg=28)
        torus((x, y, 0.13), 0.42, 0.03, mat("espumam", (255, 255, 255), 0.7, emis=0.12))
    vx, vy = -9.5, 44  # velero lejos
    sph((vx, vy, 0.5), (2.2, 0.8, 0.8), mat("vel", BLANCO, 0.5), seg=36)
    rod((vx, vy, 0.6), (vx, vy, 6.4), 0.09, mat("palo", BLANCO, 0.4), v=12)
    malla([(vx + 0.2, vy, 1.5), (vx + 2.5, vy, 1.6), (vx + 0.2, vy, 6.2)], [(0, 1, 2)], mat("velr", ROJO, 0.7), 0.05, False)
    malla([(vx - 0.2, vy, 1.5), (vx - 1.7, vy, 1.6), (vx - 0.2, vy, 5.2)], [(0, 1, 2)], mat("vela", AMAR, 0.7), 0.05, False)
    S.clouds()
    Z.relleno(0.5, (1, 0.96, 0.9))
    sph((14, 40, 14), (2.2, 2.2, 2.2), mat("sunball", (255, 225, 90), 0.5, emis=3))


TEMA = dict(
    build=Z.armando(playa_build), sun="meadow", near=0.1, far=120.0, armar_una_vez=True,
    vistas={
        "general": dict(loc=(0, -10, 2.6), target=(0, 6, 1.4), lens=31),
        "izq": dict(loc=(3.4, -6.8, 2.4), target=(-6.6, 6.4, 1.4), lens=31),
        "der": dict(loc=(-3.2, -6.8, 2.4), target=(7.4, 6.4, 1.2), lens=31),
        "castillo": dict(loc=(3.4, -3.0, 2.0), target=(5.7, 4.0, 0.95), lens=30),
        "orilla": dict(loc=(-1.2, 1.4, 2.0), target=(1.6, 11.0, 0.9), lens=30),
        "helados": dict(loc=(-6.6, -1.0, 2.0), target=(-9.4, 6.6, 1.4), lens=30),
    },
    caminable=[[-12.5, -6], [12.5, -6], [12.5, 8.6], [4, 9.6], [-4, 9.6], [-11.5, 8.8]],
    obstaculos=[dict(c=list(CASTILLO), r=1.7, nombre="castillo", alto=1.5), dict(c=[BOTE[0] - 0.9, BOTE[1] - 0.35], r=0.85, nombre="bote", alto=1.0), dict(c=[BOTE[0] + 0.9, BOTE[1] + 0.35], r=0.85, nombre="bote", alto=1.0),
                dict(rect=[PUESTO[0] - 1.5, PUESTO[1] - 0.9, PUESTO[0] + 1.5, PUESTO[1] + 0.7], nombre="puesto"), dict(c=[SOMBRILLA[0], SOMBRILLA[1]], r=0.12, nombre="sombrilla"),
                dict(c=[2.7, 4.5], r=0.5, nombre="pelota", alto=1.0), dict(c=[7.9, 3.0], r=0.4, nombre="balde", alto=0.6), dict(c=[-7.0, 9.0], r=0.4, nombre="tronco"), dict(c=[-7.3, 7.95], r=0.7, nombre="tablas")],
    lugares={"centro": (0, 1.0), "frente": (0, -2.4), "izquierda": (-4.5, 0.6), "derecha": (4.0, 0.4), "orilla": (0.6, 8.2), "agua": (0.6, 10.6), "sombrilla": (-3.6, 3.0), "toalla": (-3.4, 4.2),
             "castillo": (5.2, 1.3), "junto_castillo": (3.4, 2.4), "bote": (6.4, 6.0), "helados": (-8.6, 4.9), "pelota": (1.7, 4.2)},
)


# ------------------------------------------------------------------ la playa de noche, de fiesta (especial de Año Nuevo, 31/12)
COLF = [(255, 96, 120), (255, 206, 84), (96, 220, 255), (150, 240, 130), (214, 140, 255)]
FAROLES = [(-6.2, 3.4), (-10.4, 0.4), (9.6, 0.6), (10.6, 5.4), (-2.2, 9.0), (3.8, 9.2)]


def _fiesta():
    # guirnaldas de luces entre postes altos, atrás de todos
    madera = mat("poste", (176, 120, 78), 0.7)
    postes = [(-10.8, 8.2, 4.4), (-4.4, 9.3, 4.7), (4.4, 9.4, 4.7), (11.0, 8.4, 4.4)]
    for (x, y, h) in postes:
        cyl((x, y, h / 2), 0.09, h, madera, v=16)
        sph((x, y, h + 0.08), (0.17,) * 3, mat("luzp", (255, 236, 170), 0.3, emis=1.5), seg=24)
    k = 0
    for (a, b) in zip(postes, postes[1:]):
        n = 15
        pts = [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, a[2] + (b[2] - a[2]) * i / n - 1.15 * 4 * (i / n) * (1 - i / n)) for i in range(n + 1)]
        for p, q in zip(pts, pts[1:]):
            rod(p, q, 0.018, mat("cable", (60, 50, 80), 0.7), v=6)
        for p in pts[1:-1]:
            c = COLF[k % 5]
            sph((p[0], p[1], p[2] - 0.12), (0.10, 0.10, 0.125), mat(f"guir{k % 5}", c, 0.3, emis=1.6), seg=18)
            k += 1
    for (x, y) in FAROLES:   # farolitos de papel clavados en la arena
        cyl((x, y, 0.45), 0.045, 0.9, madera, v=12)
        sph((x, y, 1.08), (0.24, 0.24, 0.28), mat("luzfarol", (255, 214, 130), 0.4, emis=1.3), seg=28)
        for z in (0.82, 1.34):
            cyl((x, y, z), 0.11, 0.05, mat("tapaf", (150, 80, 60), 0.6), v=18)
    # la balsa con los cohetes, mar adentro: de ahí salen los fuegos artificiales
    for i in range(7):
        rod((-2.4 + 0.8 * i, 25.2, 0.16), (-2.4 + 0.8 * i, 27.6, 0.16), 0.36, madera, v=16)
    for i in range(6):
        x = -2.0 + 0.8 * i
        cyl((x, 26.2, 1.0), 0.2, 1.15, mat(f"tubo{i % 3}", COLF[i % 5], 0.4), v=20)
        cone((x, 26.2, 1.78), 0.27, 0.0, 0.42, mat("punta", (255, 250, 240), 0.4), v=20)


def playa_noche():
    Z.armando(lambda: (playa_build(), _fiesta()))()
    Z.anochecer()
    for o in list(bpy.data.objects):   # la luna, alta y a la derecha; las nubes de día se van
        n = o.material_slots[0].material.name if o.type == "MESH" and o.material_slots and o.material_slots[0].material else ""
        if n.startswith("moon"):
            o.location = (25, 60, 24)
    for (x, y) in FAROLES:
        luz((x, y - 0.2, 1.5), 55)
    for (x, y, z, e) in [(-7.6, 7.4, 3.3, 150), (0, 7.6, 3.4, 190), (7.7, 7.6, 3.3, 150), (0, -5.0, 5.0, 120)]:
        luz((x, y, z), e, 0.6)


def luz(p, e, r=0.35, c=(1.0, 0.72, 0.4)):
    L = bpy.data.lights.new("farol", "POINT")
    L.energy, L.color, L.shadow_soft_size, L.use_shadow = e, c, r, False
    o = bpy.data.objects.new("farol", L)
    bpy.context.scene.collection.objects.link(o)
    o.location = p


TEMA_NOCHE = dict(TEMA, build=playa_noche, sun="night", vistas=dict(
    TEMA["vistas"], fiesta=dict(loc=(0, -10.5, 2.0), target=(0, 6, 3.6), lens=25)))   # más cielo: para los fuegos artificiales
