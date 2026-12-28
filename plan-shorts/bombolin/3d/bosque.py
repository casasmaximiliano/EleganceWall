"""El bosque con la casa del árbol (26/12): plataforma con baranda, casita, escalera de peldaños, goma para hamacarse, arroyo con
puente, tronco hueco, hongos y faroles. Las medidas de la casa salen de CASA y las usa episodios/juegos.py para trepar."""
import math
import random

import bpy

import escenarios as S
import piezas as Z
import valle as V
from escenarios import mat, torus
from piezas import BLANCO, arbol, arbusto, caja, curva, hongo, malla, piedra
from valle import cone, cyl, rod, sph

CASA = dict(x0=-7.4, x1=-2.2, y0=5.9, y1=10.4, z=2.05, esc_x=-2.95, tronco=(-5.0, 9.6))
ARROYO = [(13.5, -4), (9.6, 1.0), (7.4, 5.0), (7.0, 9.0), (8.4, 14.0), (7.2, 24.0)]
PUENTE = (7.1, 7.2)
TABLA = lambda k=0: mat(f"tablab{k}", [(214, 150, 92), (196, 132, 78), (228, 168, 108)][k % 3], 0.7)  # noqa: E731
TRONCO = lambda: mat("troncob", (150, 102, 66), 0.88)  # noqa: E731


def copa(x, y, z, r, col, sd=0, n=9):
    import bpy
    g = random.Random(sd)
    te = bpy.data.textures.new("copab", "VORONOI")
    te.noise_scale = 0.34
    for k in range(n):
        a = k * 2.399
        d = 0.62 * r * math.sqrt(k / n) * 1.3
        q = r * g.uniform(0.52, 0.72) * (1.15 if k == 0 else 1)
        o = sph((x + d * math.cos(a), y + 0.8 * d * math.sin(a), z + g.uniform(-0.22, 0.3) * r), (q, q, q * 0.88),
                mat(f"copab{col}{k % 3}", tuple(min(255, int(c * (0.94 + 0.09 * (k % 3)))) for c in col), 0.85), seg=64)
        m = o.modifiers.new("d", "DISPLACE")
        m.texture, m.strength, m.mid_level = te, -0.18, 0.4


def arbol_alto(x, y, s, col, sd):
    r = random.Random(sd)
    T = TRONCO()
    h = 4.4 * s
    cone((x, y, h / 2), 0.42 * s, 0.24 * s, h, T, v=32)
    for k in range(5):
        a = k * 1.257 + r.uniform(0, 0.5)
        curva([(x + 0.2 * s * math.cos(a), y + 0.2 * s * math.sin(a), 0.5 * s), (x + 0.45 * s * math.cos(a), y + 0.45 * s * math.sin(a), 0.12 * s), (x + 0.75 * s * math.cos(a), y + 0.75 * s * math.sin(a), -0.02)],
              lambda t: 0.16 * s * (1 - 0.6 * t), T, n=4, v=14)
    for a in (0.4, 2.7):
        curva([(x, y, 3.0 * s), (x + 0.6 * s * math.cos(a), y, 3.5 * s), (x + 1.1 * s * math.cos(a), y, 4.3 * s)], 0.1 * s, T, n=4, v=12)
    copa(x, y, h + 0.6 * s, 1.75 * s, col, sd, 8)


def pino(x, y, s, col):
    cyl((x, y, 0.6 * s), 0.2 * s, 1.2 * s, TRONCO(), v=20)
    for k in range(4):
        cone((x, y, (1.5 + k * 0.85) * s), (1.35 - 0.28 * k) * s, 0.06 * s, 1.35 * s, mat(f"pino{col}{k % 2}", tuple(min(255, int(c * (1 + 0.1 * (k % 2)))) for c in col), 0.85), v=36)


def casa_arbol():
    C, z = CASA, CASA["z"]
    tx, ty = C["tronco"]
    T = TRONCO()
    cone((tx, ty, 3.2), 1.35, 0.95, 6.4, T, v=56)
    for k in range(9):
        a = k * 0.698 + 0.2
        curva([(tx + 1.0 * math.cos(a), ty + 1.0 * math.sin(a), 1.3), (tx + 1.4 * math.cos(a), ty + 1.4 * math.sin(a), 0.4), (tx + 2.2 * math.cos(a), ty + 2.2 * math.sin(a), -0.05)], lambda t: 0.36 * (1 - 0.6 * t), T, n=5)
    for (a, b, h) in [(-2.4, -0.4, 7.0), (2.6, -0.2, 6.6), (3.9, -0.8, 5.75), (-0.6, 0.6, 7.4)]:
        curva([(tx, ty, 5.4), (tx + a * 0.55, ty + b * 0.5, h - 0.7), (tx + a, ty + b, h)], lambda t: 0.42 * (1 - 0.55 * t), T, n=6)
    copa(tx - 0.4, ty + 0.4, 8.4, 3.9, (92, 190, 88), 5, 14)
    copa(tx + 3.6, ty + 0.2, 7.5, 1.9, (108, 204, 90), 6, 7), copa(tx - 3.6, ty, 7.6, 1.9, (84, 180, 92), 7, 7)
    # plataforma
    n = 11
    for k in range(n):
        x = C["x0"] + (k + 0.5) * (C["x1"] - C["x0"]) / n
        caja((x, (C["y0"] + C["y1"]) / 2, z - 0.06), ((C["x1"] - C["x0"]) / n / 2 - 0.012, (C["y1"] - C["y0"]) / 2, 0.06), TABLA(k), 0.025)
    for y in (C["y0"] + 0.12, C["y1"] - 0.3):
        rod((C["x0"] - 0.1, y, z - 0.2), (C["x1"] + 0.1, y, z - 0.2), 0.1, T, v=18)
    for x in (C["x0"] + 0.2, C["x1"] - 0.2):
        rod((x, C["y0"] + 0.15, 0), (x, C["y0"] + 0.15, z - 0.12), 0.13, T, v=22)
        rod((x, C["y0"] + 0.15, 1.0), (x + (0.8 if x < -5 else -0.8), C["y0"] + 0.15, z - 0.2), 0.07, T, v=14)
    # baranda de postes y soga (deja libre el lugar de la escalera)
    po = [(C["x0"] + 0.08, C["y1"] - 0.4), (C["x0"] + 0.08, C["y0"] + 1.6), (C["x0"] + 0.08, C["y0"] + 0.1), (C["x0"] + 1.6, C["y0"] + 0.1), (C["x0"] + 3.0, C["y0"] + 0.1), (C["esc_x"] - 0.62, C["y0"] + 0.1)]
    pd = [(C["x1"] - 0.08, C["y0"] + 0.1), (C["x1"] - 0.08, C["y0"] + 2.0), (C["x1"] - 0.08, C["y1"] - 0.4)]
    So = mat("soga", (238, 208, 150), 0.95)
    for L in (po, pd):
        for (x, y) in L:
            cyl((x, y, z + 0.36), 0.065, 0.76, TABLA(1), v=18)
            sph((x, y, z + 0.77), (0.1,) * 3, mat("bolar", (244, 84, 92), 0.35), seg=24)
        for a, b in zip(L, L[1:]):
            for h in (0.32, 0.62):
                curva([(*a, z + h), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z + h - 0.07), (*b, z + h)], 0.03, So, n=5, v=10)
    # escalera: dos largueros y peldaños de colores
    ex = C["esc_x"]
    for s in (-1, 1):
        rod((ex + s * 0.45, C["y0"] - 0.75, 0), (ex + s * 0.45, C["y0"] - 0.06, z + 0.55), 0.06, TABLA(1), v=16)
    for k in range(6):
        t = (k + 0.7) / 6.4
        rod((ex - 0.5, C["y0"] - 0.75 + 0.69 * t * z / (z + 0.55), z * t), (ex + 0.5, C["y0"] - 0.75 + 0.69 * t * z / (z + 0.55), z * t), 0.055, mat(f"peld{k % 3}", [(255, 206, 64), (76, 200, 120), (66, 150, 245)][k % 3], 0.4), v=16)
    # casita sobre la plataforma
    hx, hy = -5.5, 8.35
    for k in range(9):  # paredes de tablas
        caja((hx - 1.36 + k * 0.34, hy - 0.95, z + 0.95), (0.16, 0.06, 0.95), TABLA(k), 0.02)
    for s in (-1, 1):
        caja((hx + s * 1.5, hy, z + 0.95), (0.06, 1.0, 0.95), TABLA(2), 0.02)
    malla([(hx - 1.55, hy - 0.95, z + 1.88), (hx + 1.55, hy - 0.95, z + 1.88), (hx, hy - 0.95, z + 2.85)], [(0, 1, 2)], TABLA(0), 0.08, False)
    an = math.atan2(1.0, 1.55)
    for s in (-1, 1):
        for i in range(5):
            d = (i + 0.5) / 5
            for k in range(6):
                o = caja((hx + s * 1.95 * (1 - d), hy - 1.15 + k * 0.42, z + 3.02 - 1.26 * (1 - d)), (0.27, 0.205, 0.035), mat(f"tejv{(i + k) % 3}", [(244, 84, 92), (226, 66, 78), (252, 112, 104)][(i + k) % 3], 0.6), 0.03, (0, s * (an + 0.12), 0))
    rod((hx, hy - 1.4, z + 3.06), (hx, hy + 1.2, z + 3.06), 0.09, TABLA(1), v=16)
    # puerta redondeada, ventana con luz, cartel de estrella
    caja((hx + 0.62, hy - 1.03, z + 0.72), (0.4, 0.04, 0.72), mat("ptaa", (66, 150, 245), 0.45), 0.1)
    Z.disco((hx + 0.62, hy - 1.04, z + 1.36), 0.4, mat("ptaa", (66, 150, 245), 0.45), 0.08)
    sph((hx + 0.86, hy - 1.12, z + 0.72), (0.055,) * 3, mat("laton", (244, 194, 84), 0.25), seg=20)
    caja((hx - 0.68, hy - 1.04, z + 1.05), (0.46, 0.05, 0.42), mat("casam", BLANCO, 0.4), 0.06)
    caja((hx - 0.68, hy - 1.09, z + 1.05), (0.36, 0.03, 0.32), mat("casav", (255, 232, 160), 0.2, emis=0.5), 0.02)
    for (a, b, c, d) in ((0, 0, 0.022, 0.32), (0, 0, 0.36, 0.022)):
        caja((hx - 0.68, hy - 1.13, z + 1.05), (c, 0.02, d), mat("casam", BLANCO, 0.4), 0.005)
    S.star((hx, hy - 1.06, z + 2.2), 0.24, mat("doorstar", (255, 220, 90), 0.4), 0.06)
    # banderines de la casa a la rama y farolitos
    a, b = (C["x1"] - 0.1, C["y0"] + 0.1, z + 2.2), (hx + 1.6, hy - 1.2, z + 2.3)
    rod((C["x1"] - 0.08, C["y0"] + 0.1, z + 0.7), (C["x1"] - 0.08, C["y0"] + 0.1, z + 2.25), 0.05, TABLA(1), v=14)
    q = curva([a, tuple((a[i] + b[i]) / 2 - (0.35 if i == 2 else 0) for i in range(3)), b], 0.015, So, n=8, v=6)
    for k in range(1, len(q) - 1, 2):
        malla([(q[k][0] - 0.12, q[k][1], q[k][2]), (q[k][0] + 0.12, q[k][1], q[k][2]), (q[k][0], q[k][1], q[k][2] - 0.26)], [(0, 1, 2)], mat(f"bandb{k % 5}", [(244, 84, 92), (255, 206, 64), (66, 150, 245), (76, 200, 120), (164, 116, 236)][k % 5], 0.7), 0.015, False)
    for (x, y, h) in [(C["x1"] - 0.08, C["y0"] - 0.08, z + 1.7), (hx - 1.5, hy - 1.25, z + 1.55)]:
        Z.farolito(x, y, h, 0.9)
    # goma que cuelga de la rama
    gx, gy = tx + 3.9, ty - 0.8
    rod((gx, gy, 1.45), (gx, gy, 5.8), 0.035, So, v=10)
    torus((gx, gy, 0.98), 0.44, 0.17, mat("goma", (66, 70, 88), 0.7), rot=(math.pi / 2, 0, 0.35))


def puente():
    x, y = PUENTE
    f = lambda u: 0.55 * (1 - (u / 1.9) ** 2)  # noqa: E731
    for k in range(11):
        u = -1.8 + k * 0.36
        caja((x + u, y, f(u) + 0.02), (0.165, 0.95, 0.05), TABLA(k), 0.03, (0, math.atan(0.55 * 2 * u / 3.61), 0))
    for s in (-1, 1):
        P = [(x + u, y + s * 0.92, f(u) + 0.72) for u in (-1.8, -0.9, 0, 0.9, 1.8)]
        curva(P, 0.06, mat("bolar", (244, 84, 92), 0.35), n=6)
        curva([(a, b, c - 0.76) for a, b, c in P], 0.09, TRONCO(), n=6)
        for (a, b, c) in P:
            cyl((a, b, c - 0.36), 0.05, 0.72, TABLA(1), v=16)
            sph((a, b, c + 0.03), (0.09,) * 3, mat("bolaa", (255, 206, 64), 0.35), seg=22)


def tronco_hueco(x, y):
    T = TRONCO()
    rz = 0.35
    c, s = math.cos(rz), math.sin(rz)
    n, m, vs, fs = 40, 10, [], []
    for j, (d, R) in enumerate([(-1.25, 0.62), (-1.0, 0.58), (0, 0.56), (1.1, 0.6), (1.25, 0.64)]):
        for k in range(n):
            a = 2 * math.pi * k / n
            q = R * (1 + 0.03 * math.sin(7 * a))
            u, v = d, q * math.cos(a)
            vs.append((x + u * c - v * s, y + u * s + v * c, 0.52 + q * math.sin(a)))
    for j in range(4):
        fs += [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for k in range(n)]
    malla(vs, fs, T, 0.12)
    for l_, col in ((-1.24, (112, 74, 50)), (1.24, (112, 74, 50))):
        px, py = x + l_ * c, y + l_ * s
        torus((px, py, 0.52), 0.56, 0.07, mat("tronc", (232, 190, 132), 0.8), rot=(0, math.pi / 2, rz))
    for k in range(9):  # musgo
        a = -0.9 + k * 0.23
        sph((x + a * c, y + a * s - 0.02, 1.08 + 0.02 * (k % 2)), (0.2, 0.26, 0.06), mat("musgo", (120, 200, 90), 0.95), seg=24)
    hongo(x + 0.55 * c + 0.1, y - 0.5, 0.45, (255, 170, 70)), hongo(x + 0.95, y - 0.35, 0.32, (255, 170, 70))


def bosque_build():
    g = Z.pasto()
    Z.lomas(((158, 214, 186), (136, 204, 150), (116, 194, 124)))
    CA = [(0.0, -8), (0.3, 0), (1.6, 5.2), (4.6, 7.1), (7.1, 7.2), (10.5, 7.8), (16, 10)]
    S.strip_on(g, CA, lambda t: 2.0 - 0.6 * t, mat("caminob", (232, 200, 150), 0.95))
    S.strip_on(g, ARROYO, lambda t: 2.5, mat("orillab", (226, 204, 160), 0.95), lift=0.06)
    S.strip_on(g, ARROYO, lambda t: 1.9, mat("aguar", (92, 194, 240), 0.05), lift=0.10)   # 28/12: con 0,02 de diferencia el agua salía rota
    r = random.Random(6)
    for i in range(len(ARROYO) - 1):
        a, b = ARROYO[i], ARROYO[i + 1]
        L = math.dist(a, b)
        nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
        for k in range(int(L / 0.85)):
            t = k * 0.85 / L
            for s in (-1, 1):
                x, y = a[0] + (b[0] - a[0]) * t + s * 1.2 * nx, a[1] + (b[1] - a[1]) * t + s * 1.2 * ny
                if abs(y - PUENTE[1]) < 1.3 or r.random() < 0.3:
                    continue
                piedra(x, y, r.uniform(0.16, 0.34), [(190, 186, 204), (172, 170, 192), (206, 198, 206)][k % 3], sd=k)
    casa_arbol(), puente(), tronco_hueco(-8.0, 1.4)
    G1, G2, G3 = (84, 186, 92), (106, 200, 86), (124, 206, 104)
    for a in [(3.0, 12.5, 1.15, G2, 1), (10.8, 11.5, 1.35, G1, 2), (-10.8, 11.5, 1.45, G2, 3), (-11.6, 4.0, 1.25, G1, 4), (12.6, 4.4, 1.3, G2, 5), (-14.5, -2.5, 1.3, G2, 6),
              (15.0, -1.5, 1.35, G1, 7), (-17, 8, 1.5, G1, 8), (17.5, 9, 1.5, G2, 9), (-0.4, 18, 1.35, G1, 10), (5.0, 20, 1.45, G3, 11), (-8, 19, 1.5, G3, 12), (12, 20, 1.5, G3, 13), (-15, 18, 1.6, G3, 14)]:
        arbol_alto(*a)
    B1, B2 = (110, 190, 140), (130, 204, 156)
    for k in range(16):
        pino(-24 + k * 3.2 + r.uniform(-0.8, 0.8), 26 + r.uniform(-2, 3), r.uniform(1.3, 1.9), [B1, B2][k % 2])
    for (x, y, s) in [(-3.0, 14.8, 1.05), (8.8, 16.5, 1.1), (-13.5, 14, 1.15), (14.4, 14.5, 1.1), (-8.6, 14.6, 0.95)]:
        pino(x, y, s, (76, 170, 108))
    for (x, y, s, c) in [(-8.8, 4.2, 1.1, (240, 74, 74)), (-9.7, 4.9, 0.75, (240, 74, 74)), (-1.0, 9.6, 0.8, (164, 116, 236)), (10.2, 2.6, 1.0, (255, 150, 60)), (10.9, 3.1, 0.65, (255, 150, 60)), (2.6, 9.4, 0.7, (240, 74, 74)), (-10.5, -1.8, 0.9, (164, 116, 236))]:
        hongo(x, y, s, c)
    for k, (x, y, s) in enumerate([(-9.6, 6.6, 1.2), (-7.9, 5.2, 0.9), (0.6, 11.0, 1.1), (4.4, 10.4, 1.0), (9.4, 9.8, 1.1), (12.0, 1.0, 1.1), (-12.4, 0.8, 1.2), (-6.0, 13.0, 1.1), (5.9, 1.9, 0.8), (-13.0, 6.8, 1.2)]):
        V.helecho(x, y, s, k, ((78, 186, 96), (120, 212, 92)))
    for a in [(-10.6, 8.6, 1.1, (95, 195, 80), (255, 255, 255), 1), (11.8, 6.4, 1.0, (110, 204, 84), (255, 130, 170), 2), (1.4, 14.6, 1.1, (95, 195, 80), (190, 130, 255), 3), (-13.6, -4.0, 1.1, (95, 195, 80), (255, 206, 70), 4)]:
        arbusto(*a)
    for (x, y, n, sd) in [(-5.6, 2.6, 5, 1), (6.8, -1.6, 7, 2), (-0.6, 7.4, 4, 3), (-11.4, -3.6, 7, 5), (11.6, -0.8, 6, 6), (3.4, 5.4, 4, 8)]:
        Z.flores(x, y, n, sd)
    for (x, y) in [(2.9, 4.4), (4.6, 8.6), (9.4, 8.9)]:  # faroles del sendero
        curva([(x, y, 0), (x, y, 1.7), (x + 0.12, y, 2.05), (x + 0.42, y, 2.05)], 0.055, TRONCO(), n=5)
        Z.farolito(x + 0.42, y, 1.6, 0.95)
    Z.matas(((-16, 16), (-5.5, 18)), 420, lambda x, y: abs(x - 0.8) < 1.6 and y < 6 or 5.0 < x < 11.5 or (-7.4 < x < -2 and 5 < y < 11) or (-10 < x < -6 and 0 < y < 3))
    S.clouds()
    Z.relleno()


def _obst():
    C, out = CASA, []
    out.append(dict(c=list(C["tronco"]), r=1.7, nombre="tronco"))
    for x in (C["x0"] + 0.2, C["x1"] - 0.2):
        out.append(dict(c=[x, C["y0"] + 0.15], r=0.25, nombre="poste"))
    out.append(dict(c=[C["esc_x"], C["y0"] - 0.4], r=0.5, nombre="escalera"))
    out += [dict(c=[C["tronco"][0] + 3.9, C["tronco"][1] - 0.8], r=0.55, nombre="goma", alto=1.6), dict(c=[-8.8, 1.1], r=0.65, nombre="tronco hueco", alto=1.1),
            dict(c=[-8.0, 1.4], r=0.7, nombre="tronco hueco", alto=1.1), dict(c=[-7.2, 1.7], r=0.65, nombre="tronco hueco", alto=1.1), dict(c=[2.9, 4.4], r=0.2, nombre="farol"), dict(c=[4.6, 8.6], r=0.2, nombre="farol"),
            dict(c=[-9.0, 4.4], r=0.8, nombre="hongos"), dict(c=[3.0, 12.5], r=0.7, nombre="tronco")]
    for (x, y) in [(9.6, 1.0), (8.5, 3.0), (7.5, 4.8), (7.1, 9.2), (7.5, 11), (8.1, 13)]:
        out.append(dict(c=[x, y], r=1.1, nombre="arroyo", alto=0.1))
    return out


TEMA = dict(
    build=Z.armando(bosque_build), sun="meadow", near=0.1, far=120.0, armar_una_vez=True,
    vistas={
        "general": dict(loc=(0, -10, 2.4), target=(0, 6, 2.0), lens=30),
        "izq": dict(loc=(3.2, -6.8, 2.3), target=(-6.0, 6.8, 2.2), lens=30),
        "der": dict(loc=(-2.6, -7.0, 2.3), target=(7.0, 6.4, 1.2), lens=32),
        "casa": dict(loc=(-1.4, 0.2, 2.6), target=(-4.9, 7.4, 3.0), lens=28),
        "puente": dict(loc=(3.4, 1.2, 1.9), target=(7.4, 8.2, 0.9), lens=30),
        "tronco": dict(loc=(-5.4, -5.8, 1.8), target=(-7.9, 2.0, 1.0), lens=32),
        "cerca": dict(loc=(0.5, -5.8, 1.65), target=(0.2, 4.0, 1.4), lens=32),
        "cerca_izq": dict(loc=(-2.4, -5.6, 1.65), target=(-3.9, 4.0, 1.4), lens=32),
        "boca": dict(loc=(-0.9, -1.0, 1.55), target=(-6.9, 1.75, 0.95), lens=28),
    },
    caminable=[[-11, -6], [10.5, -6], [7.6, 0.6], [6.4, 3.4], [5.9, 6.0], [5.4, 11], [-1.2, 11], [-1.6, 5.2], [-7.6, 5.2], [-10.6, 2.6]],
    obstaculos=_obst(),
    lugares={"centro": (0, 1.0), "frente": (0, -2.4), "izquierda": (-4.5, 0.6), "derecha": (3.6, 0.6), "fondo": (1.6, 9.0), "escalera": (CASA["esc_x"], 4.6),
             "casa_arbol": (-3.1, 6.7), "balcon": (-5.45, 6.6), "escalera_arriba": (-2.97, 6.8), "aire_casa": (-4.2, 6.5), "goma": (0.4, 8.0), "puente": PUENTE, "puente_izq": (6.1, 7.2), "puente_der": (8.0, 7.2), "agua": (7.35, 5.15), "junto_puente": (4.7, 7.1), "tronco": (-7.6, -0.2),
             "detras_tronco": (-7.4, 3.2), "boca": (-6.3, 2.0), "arroyo": (6.0, 2.4), "hongos": (-7.6, 3.6)},
    lugares_z={"casa_arbol": CASA["z"], "balcon": CASA["z"], "escalera_arriba": CASA["z"], "aire_casa": CASA["z"] + 0.25, "puente": 0.57, "puente_izq": 0.42, "puente_der": 0.45, "agua": -0.45},
)


def de_noche():
    """El bosque de noche (día 29): luna entre los árboles y luz cálida de los farolitos sobre el pasto."""
    bosque = Z.armando(bosque_build)
    bosque()
    Z.anochecer()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.material_slots and o.material_slots[0].material and o.material_slots[0].material.name.startswith("moon"):
            o.location, o.scale = (19.5, 60, 17.5), [v * 1.5 for v in o.scale]
    for (x, y, z, e, r) in [(3.32, 4.2, 1.7, 90, 0.3), (5.02, 8.4, 1.7, 90, 0.3), (9.82, 8.7, 1.7, 70, 0.3), (-2.28, 5.4, 3.6, 110, 0.3), (-7.0, 6.6, 3.4, 80, 0.3), (-4.6, 5.6, 2.9, 60, 0.4)]:
        L = bpy.data.lights.new("farol", "POINT")
        L.energy, L.color, L.shadow_soft_size, L.use_shadow = e, (1.0, 0.70, 0.36), r, False
        o = bpy.data.objects.new("farol", L)
        bpy.context.scene.collection.objects.link(o)
        o.location = (x, y, z)


TEMA_NOCHE = dict(TEMA, build=de_noche, sun="night")
