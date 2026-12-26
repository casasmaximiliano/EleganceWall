"""La casa de Abu Tortu (26/12): living redondito y calentito. Chimenea, sillón con manta tejida, canasto de lanas, biblioteca,
reloj de pie, mesa de té baja, ventana con jardín y dibujos de sus amigos. Paredes durazno para que Abu (verde) resalte."""
import math
import random

import escenarios as S
import piezas as Z
from escenarios import mat, torus
from piezas import BLANCO, caja, curva, malla, tela, torno
from valle import cone, cyl, rod, sph

CHIM = 5.2                       # chimenea (x)
SILLON = (-3.7, 5.4)
VEN = (-1.25, 1.85, 2.35, 5.0)   # ventana
MESA = (-6.6, 1.6)
RELOJ = (8.6, 8.35)
OSC, MAD, MIEL = (150, 96, 62), (196, 132, 82), (232, 176, 112)
LATON = lambda: mat("laton", (244, 194, 84), 0.25)  # noqa: E731


def chimenea():
    x = CHIM
    r = random.Random(5)
    caja((x, 8.45, 1.55), (1.75, 0.5, 1.55), mat("chimb", (222, 200, 190), 0.9), 0.06)
    P = [(224, 150, 124), (238, 170, 140), (212, 134, 112), (244, 188, 158)]
    for f in range(8):  # ladrillos redondeados, con el hueco del fuego
        for k in range(8):
            a, z = x - 1.75 + (k + (0.5 if f % 2 else 0.0)) * 0.46, 0.2 + f * 0.385
            if a > x + 1.72 or (abs(a - x) < 1.02 and z < 1.75):
                continue
            c = r.randint(0, 3)
            caja((a, 7.93, z), (0.215, 0.09, 0.175), mat(f"ladr{c}", P[c], 0.85), 0.05)
    caja((x, 8.02, 0.82), (0.88, 0.1, 0.82), mat("hollin", (62, 40, 44), 0.95), 0.02)
    curva([(x - 0.92, 7.86, 0.05), (x - 0.92, 7.86, 1.15), (x - 0.55, 7.86, 1.62), (x, 7.86, 1.76), (x + 0.55, 7.86, 1.62), (x + 0.92, 7.86, 1.15), (x + 0.92, 7.86, 0.05)], 0.1, mat("arco", (250, 226, 204), 0.7))
    for k, (a, b) in enumerate([(-0.45, 0.3), (0.0, -0.3), (0.4, 0.25)]):  # leños
        rod((x + a - 0.32, 7.84, 0.17 + 0.1 * (k == 1)), (x + a + 0.32, 7.78, 0.2 + b * 0.2 + 0.1 * (k == 1)), 0.1, mat("lenio", OSC, 0.9), v=20)
    for k in range(9):  # llamas
        a = -0.42 + 0.105 * k
        h = 0.85 * (1 - (a / 0.62) ** 2) * r.uniform(0.75, 1.1)
        torno((x + a, 7.82 + 0.05 * (k % 2), 0.25), [(0.03, 0), (0.12, 0.2 * h), (0.1, 0.5 * h), (0.0, h)], mat(f"fuego{k % 3}", [(255, 120, 40), (255, 170, 50), (255, 224, 110)][k % 3], 0.4, emis=1.8), n=20)
    caja((x, 8.2, 3.2), (2.05, 0.78, 0.12), mat("repch", MAD, 0.45), 0.07)
    caja((x, 7.75, 0.05), (2.1, 0.9, 0.06), mat("piech", (206, 190, 196), 0.85), 0.05)
    caja((x, 8.7, 6.2), (1.15, 0.24, 3.0), mat("chimt", (255, 226, 204), 0.9), 0.05)
    # sobre la repisa: velas, tetera y portarretrato con un corazón
    torno((x - 1.45, 8.0, 3.32), [(0.2, 0), (0.26, 0.12), (0.2, 0.3), (0.12, 0.36), (0.05, 0.42)], mat("jarr", (110, 196, 240), 0.25))
    for k in range(5):
        a = -0.5 + k * 0.25
        curva([(x - 1.45, 8.0, 3.7), (x - 1.45 + a * 0.5, 8.0, 4.1), (x - 1.45 + a, 7.95, 4.4)], 0.02, mat("tallo", (92, 184, 90), 0.8), n=4, v=8)
        sph((x - 1.45 + a, 7.95, 4.44), (0.13, 0.1, 0.13), mat(f"florj{k % 2}", [(255, 120, 160), (255, 214, 96)][k % 2], 0.6), seg=24)
    for a in (0.95, 1.45):
        cyl((x + a, 8.0, 3.32 + 0.22 + (0.1 if a < 1 else 0)), 0.1, 0.42 + (0.2 if a < 1 else 0), mat("vela", (255, 246, 226), 0.6), v=24)
        sph((x + a, 8.0, 3.86 + (0.2 if a < 1 else 0)), (0.05, 0.05, 0.1), mat("luzv", (255, 206, 110), 0.3, emis=2), seg=16)
    corazon((x, 8.38, 4.55), 0.62)


def cuadro(x, z, w, h, col, y=8.76):
    caja((x, y, z), (w + 0.1, 0.05, h + 0.1), mat("marcoc", MAD, 0.45), 0.05)
    caja((x, y - 0.05, z), (w, 0.02, h), mat(f"cua{col}", col, 0.8), 0.01)


def corazon(p, s):
    cuadro(p[0], p[2], 0.78 * s / 0.62, 0.62 * s / 0.62, (255, 246, 222), p[1])
    v = []
    for k in range(40):
        t = 2 * math.pi * k / 40
        v.append((0.42 * s * math.sin(t) ** 3 * 1.1, s * 0.42 * (0.81 * math.cos(t) - 0.31 * math.cos(2 * t) - 0.12 * math.cos(3 * t) - 0.06 * math.cos(4 * t))))
    S.flat(v, mat("cor", (244, 84, 110), 0.5), (p[0], p[1] - 0.1, p[2]), 0.05)


def sillon():
    x, y = SILLON
    T, T2 = mat("sill", (92, 150, 226), 0.9), mat("sill2", (122, 178, 244), 0.92)
    caja((x, y, 0.42), (1.05, 0.85, 0.24), T, 0.12)
    caja((x, y - 0.05, 0.74), (0.78, 0.76, 0.15), T2, 0.12)
    o = caja((x, y + 0.72, 1.45), (0.98, 0.2, 0.95), T, 0.18, (-0.12, 0, 0))
    for s in (-1, 1):
        caja((x + s * 0.95, y - 0.02, 0.8), (0.17, 0.8, 0.32), T, 0.15)
        cyl((x + s * 0.95, y - 0.02, 1.12), 0.21, 1.6, T, rot=(math.pi / 2, 0, 0), v=32)
        caja((x + s * 0.82, y + 0.52, 1.75), (0.13, 0.3, 0.5), T, 0.12)
        for b in (-0.7, 0.7):
            cone((x + s * 0.85, y + b, 0.1), 0.05, 0.09, 0.2, mat("patas", OSC, 0.5), v=20)
    for a in (-0.42, 0, 0.42):
        for h in (1.3, 1.8):
            sph((x + a, y + 0.46 + 0.02 * (h > 1.5), h), (0.05,) * 3, mat("boton", (255, 214, 96), 0.4), seg=16)
    # manta de cuadraditos tejidos sobre el brazo derecho
    C = [(255, 140, 120), (255, 214, 96), (126, 214, 150), (190, 150, 240), (255, 246, 226)]
    for i in range(4):
        for j in range(5):
            a = 0.98 + 0.16 * math.cos(math.pi * j / 4)
            h = [1.0, 1.24, 1.34, 1.24, 0.98][j]
            o = caja((x + 0.95 + [0.24, 0.17, 0.0, -0.17, -0.24][j], y - 0.62 + i * 0.27, h), (0.12, 0.125, 0.02), mat(f"man{(i * 2 + j) % 5}", C[(i * 2 + j) % 5], 0.98), 0.02, (0, [1.45, 0.75, 0, -0.75, -1.45][j], 0))
    sph((x - 0.35, y + 0.28, 1.08), (0.34, 0.16, 0.3), mat("almo", (255, 214, 96), 0.95), seg=40)
    # canasto con lanas y agujas, y un ovillo que rodó
    cx, cy = x + 1.85, y - 0.5
    M = mat("mimbre", (238, 194, 132), 0.85)
    torno((cx, cy, 0), [(0.32, 0), (0.42, 0.1), (0.46, 0.42), (0.4, 0.42), (0.34, 0.1)], M)
    for k in range(4):
        torus((cx, cy, 0.08 + k * 0.11), 0.38 + 0.022 * k, 0.04, mat(f"mim{k % 2}", [(244, 204, 146), (222, 172, 108)][k % 2], 0.85))
    for k, (a, b, h, c) in enumerate([(-0.16, -0.08, 0.5, (255, 120, 150)), (0.17, -0.02, 0.5, (255, 206, 80)), (0.0, 0.18, 0.55, (110, 196, 240)), (1.05, -0.95, 0.2, (164, 116, 236))]):
        q = 0.21
        sph((cx + a, cy + b, h), (q,) * 3, mat(f"lana{k}", c, 0.98), seg=40)
        for j in range(5):
            torus((cx + a, cy + b, h), q * 0.985, 0.018, mat(f"lanb{k}", tuple(int(v * 0.88) for v in c), 0.98), rot=(j * 0.6, j * 0.9 + 0.4, 0))
    curva([(cx + 1.05, cy - 0.95, 0.02), (cx + 0.75, cy - 1.0, 0.02), (cx + 0.6, cy - 0.65, 0.02), (cx + 0.42, cy - 0.4, 0.04)], 0.014, mat("lana3", (164, 116, 236), 0.98), n=8, v=8)
    for s in (-1, 1):
        rod((cx + s * 0.05, cy, 0.5), (cx + s * 0.32, cy - 0.05, 1.12), 0.018, mat("aguja", (250, 236, 214), 0.4), v=10)
        sph((cx + s * 0.33, cy - 0.05, 1.14), (0.045,) * 3, mat("bolar", (244, 84, 92), 0.35), seg=16)
    # lámpara de pie al lado
    lx, ly = x - 1.75, y + 0.9
    cyl((lx, ly, 0.05), 0.36, 0.08, LATON(), v=40)
    rod((lx, ly, 0.05), (lx, ly, 2.7), 0.045, LATON(), v=16)
    torno((lx, ly, 2.55), [(0.62, 0), (0.58, 0.05), (0.3, 0.7), (0.26, 0.7)], mat("luzp", (255, 224, 160), 0.6, emis=0.9), n=48)


def biblioteca():
    x, y = -8.3, 8.4
    M = mat("bibm", MAD, 0.5)
    for a in (-1.55, 1.55):
        caja((x + a, y, 2.1), (0.08, 0.36, 2.1), M, 0.04)
    caja((x, y + 0.32, 2.1), (1.55, 0.03, 2.1), mat("bibf", OSC, 0.7), 0.0)
    r = random.Random(9)
    C = [(244, 84, 92), (255, 206, 64), (66, 150, 245), (76, 200, 120), (164, 116, 236), (255, 146, 60), (255, 150, 190), (90, 200, 210)]
    for k, z in enumerate((0.1, 1.12, 2.14, 3.16, 4.18)):
        caja((x, y, z), (1.62, 0.38, 0.06), M, 0.04)
        if k == 4:
            continue
        a = x - 1.4
        while a < x + 1.3:
            w, h = r.uniform(0.08, 0.14), r.uniform(0.55, 0.82)
            if r.random() < 0.13:
                a += 0.32
                continue
            c = r.randint(0, 7)
            caja((a + w, y - 0.04, z + 0.06 + h / 2), (w * 0.93, 0.27, h / 2), mat(f"lib{c}", C[c], 0.6), 0.025)
            for d in (0.2, 0.8):
                caja((a + w, y - 0.315, z + 0.06 + h * d), (w * 0.93, 0.006, 0.02), mat("libo", (255, 236, 190), 0.5), 0.004)
            a += 2 * w + 0.008
    S.potted_plant(x - 0.8, y, 4.24, 0.45, pot=(255, 150, 120), leaf=(88, 196, 104), seed=3)
    torno((x + 0.6, y, 4.24), [(0.24, 0), (0.3, 0.05), (0.33, 0.5), (0.26, 0.6), (0.27, 0.68)], mat("tarro", (126, 214, 200), 0.25))


def reloj_pie():
    x, y = RELOJ
    M = mat("relm", MAD, 0.45)
    caja((x, y, 0.28), (0.62, 0.38, 0.28), M, 0.07)
    caja((x, y, 1.75), (0.46, 0.3, 1.25), M, 0.06)
    caja((x, y - 0.28, 1.75), (0.32, 0.03, 1.05), mat("relv", (92, 58, 44), 0.4), 0.03)
    caja((x, y, 3.55), (0.64, 0.38, 0.62), M, 0.1)
    for s in (-1, 1):
        sph((x + s * 0.52, y - 0.1, 4.28), (0.11,) * 3, LATON(), seg=24)
    torno((x, y, 4.14), [(0.6, 0), (0.42, 0.16), (0.12, 0.3), (0.0, 0.42)], M, esc=(1.0, 0.6))
    Z.disco((x, y - 0.4, 3.55), 0.5, mat("esfera", (255, 250, 236), 0.5), 0.05)
    torus((x, y - 0.41, 3.55), 0.5, 0.05, LATON(), rot=(math.pi / 2, 0, 0))
    for k in range(12):
        a = k * math.pi / 6
        sph((x + 0.39 * math.sin(a), y - 0.44, 3.55 + 0.39 * math.cos(a)), (0.045 if k % 3 == 0 else 0.022,) * 3, mat(f"rp{k % 3 == 0}", (244, 84, 100) if k % 3 == 0 else (140, 120, 120), 0.4), seg=12)


def mesa_te():
    x, y = MESA
    torno((x, y, 0), [(0.42, 0), (0.36, 0.06), (0.1, 0.16), (0.1, 0.56), (0.3, 0.64)], mat("mesap", MAD, 0.45))
    torno((x, y, 0.62), [(1.0, 0), (1.05, 0.04), (1.0, 0.09), (0.0, 0.09)], mat("mesat", MIEL, 0.35), n=80)
    torno((x, y, 0.712), [(0.62, 0), (0.62, 0.008), (0.0, 0.01)], mat("tapete", (255, 252, 246), 0.95), n=64)
    for k in range(18):
        a = k * math.pi / 9
        sph((x + 0.64 * math.cos(a), y + 0.64 * math.sin(a), 0.715), (0.075, 0.075, 0.008), mat("tapete", (255, 252, 246), 0.95), seg=16)
    T = mat("tete", (255, 150, 176), 0.2)
    torno((x - 0.12, y + 0.15, 0.72), [(0.16, 0), (0.27, 0.12), (0.28, 0.24), (0.18, 0.38), (0.13, 0.4)], T)
    torno((x - 0.12, y + 0.15, 1.12), [(0.14, 0), (0.09, 0.06), (0.02, 0.08)], T)
    sph((x - 0.12, y + 0.15, 1.23), (0.045,) * 3, LATON(), seg=18)
    curva([(x + 0.1, y + 0.13, 0.86), (x + 0.28, y + 0.1, 0.94), (x + 0.36, y + 0.09, 1.14)], lambda t: 0.055 - 0.02 * t, T, n=6)
    curva([(x - 0.34, y + 0.17, 1.02), (x - 0.54, y + 0.2, 1.0), (x - 0.52, y + 0.2, 0.84), (x - 0.38, y + 0.17, 0.82)], 0.03, T, n=6)
    for (a, b, c) in [(0.45, -0.32, (110, 196, 240)), (-0.5, -0.4, (255, 214, 96))]:
        torno((x + a, y + b, 0.72), [(0.17, 0), (0.18, 0.02), (0.06, 0.02)], mat("plat", (255, 252, 246), 0.2))
        torno((x + a, y + b, 0.74), [(0.07, 0), (0.12, 0.1), (0.125, 0.17), (0.11, 0.17), (0.09, 0.05), (0, 0.05)], mat(f"taz{c}", c, 0.2))
    torno((x + 0.6, y + 0.3, 0.72), [(0.2, 0), (0.24, 0.03), (0.0, 0.03)], mat("plat", (255, 252, 246), 0.2))
    for k in range(5):
        cyl((x + 0.6 + 0.08 * math.cos(k * 1.7), y + 0.3 + 0.08 * math.sin(k * 1.7), 0.77 + k * 0.032), 0.1, 0.035, mat("gallet", (226, 164, 92), 0.8), v=24)
    for (a, b, c) in [(-1.45, 0.35, (126, 214, 150)), (1.45, 0.25, (255, 176, 96))]:  # pufs
        torno((x + a, y + b, 0), [(0.42, 0), (0.52, 0.1), (0.54, 0.28), (0.48, 0.42), (0.3, 0.47), (0, 0.48)], mat(f"puf{c}", c, 0.95))
        sph((x + a, y + b, 0.48), (0.06, 0.06, 0.03), mat("boton", (255, 214, 96), 0.4), seg=18)


def abu_build():
    Z.piso_madera((0.78, 0.52, 0.32), (0.58, 0.34, 0.20))
    x0, x1, z0, z1 = VEN
    Z.pared_con_hueco(x0, x1, z0, z1, mat("pareda", (255, 216, 186), 0.9), mat("marcov", BLANCO, 0.35))
    ZO = mat("zocalo", (126, 190, 176), 0.65)
    for s in (-1, 1):
        caja((s * 11, -5.4, 8), (0.2, 14.4, 9), mat("pareda2", (252, 202, 170), 0.9), 0.0)
        caja((s * 10.78, -5.4, 0.85), (0.05, 14.4, 0.85), ZO, 0.0)
        rod((s * 10.7, -20, 1.74), (s * 10.7, 9, 1.74), 0.08, mat("trim", BLANCO, 0.4))
        for k in range(-14, 13):
            caja((s * 10.72, k * 0.7, 0.85), (0.02, 0.03, 0.75), mat("zocal2", (104, 170, 156), 0.65), 0.01)
    caja((0, 8.76, 0.85), (20, 0.05, 0.85), ZO, 0.0)
    rod((-20, 8.68, 1.74), (20, 8.68, 1.74), 0.08, mat("trim", BLANCO, 0.4))
    for k in range(-16, 17):
        caja((k * 0.7, 8.7, 0.85), (0.03, 0.02, 0.75), mat("zocal2", (104, 170, 156), 0.65), 0.01)
    for f in range(6):  # empapelado: caparazones (hexágonos) y florcitas
        for k in range(-13, 14):
            x, z = k * 0.95 + (0.475 if f % 2 else 0), 2.35 + f * 0.95
            if (x0 - 1.1 < x < x1 + 1.1 and z < 5.9) or abs(x - CHIM) < 2.0 or x < -6.4 and z < 5.4 or 7.6 < x < 9.6 and z < 4.9:
                continue
            if (k + f) % 2:
                cyl((x, 8.79, z), 0.15, 0.02, mat("hexa", (244, 184, 146), 0.9), rot=(math.pi / 2, 0, 0), v=6)
                cyl((x, 8.775, z), 0.085, 0.02, mat("hexb", (255, 232, 206), 0.9), rot=(math.pi / 2, 0, 0), v=6)
            else:
                for j in range(5):
                    a = j * 1.2566 + 0.3
                    Z.disco((x + 0.065 * math.cos(a), 8.79, z + 0.065 * math.sin(a)), 0.045, mat("florw", (255, 246, 236), 0.9), 0.02, v=16)
                Z.disco((x, 8.78, z), 0.04, mat("florc", (255, 190, 90), 0.9), 0.02, v=16)
    for x in (-7.5, -2.5, 2.9, 7.5):  # vigas del techo
        caja((x, 0, 7.3), (0.2, 9.5, 0.24), mat("viga", (178, 116, 74), 0.7), 0.05).visible_shadow = False
    import cocina as K
    K._jardin_verde((x0 + x1) / 2, alto=1.2)
    for s in (-1, 1):
        a = x0 - 0.45 if s < 0 else x1 + 0.45
        tela((a, 8.4), (a - s * 0.85, 8.4), 2.05, 5.4, mat("corta", (244, 112, 116), 0.85), 0.07, 3)
    rod((x0 - 0.8, 8.4, 5.46), (x1 + 0.8, 8.4, 5.46), 0.055, LATON())
    for x in (x0 - 0.8, x1 + 0.8):
        sph((x, 8.4, 5.46), (0.11,) * 3, LATON(), seg=24)
    S.potted_plant(x1 - 0.55, 8.45, z0 - 0.17, 0.36, pot=(255, 206, 90), leaf=(88, 196, 104), seed=5)
    chimenea(), sillon(), biblioteca(), reloj_pie(), mesa_te()
    # alfombra redonda con dibujo de caparazón
    ax, ay = 1.2, 2.4
    torno((ax, ay, 0), [(2.9, 0), (2.94, 0.03), (2.88, 0.06), (0, 0.062)], mat("alfa", (250, 232, 200), 0.98), n=120)
    torno((ax, ay, 0.05), [(2.62, 0), (2.62, 0.02), (2.36, 0.02), (2.36, 0)], mat("alfa1", (126, 200, 176), 0.98), n=120)
    q = [(0, 0)] + [(1.42 * math.cos(k * math.pi / 3 + 0.52), 1.42 * math.sin(k * math.pi / 3 + 0.52)) for k in range(6)]
    for k, (a, b) in enumerate(q):
        cyl((ax + a, ay + b, 0.066), 0.76, 0.012, mat(f"alfh{k % 2 if k else 2}", [(150, 212, 140), (112, 190, 140), (255, 206, 110)][k % 2 if k else 2], 0.98), v=6)
    # cuadros con dibujos, perchero con sombrero y bastón, puerta
    cuadro(3.0, 4.1, 0.34, 0.42, (190, 226, 255))
    sph((3.0, 8.66, 4.02), (0.2, 0.02, 0.24), mat("dibv", (126, 220, 184), 0.6), seg=28)
    cuadro(3.0, 5.35, 0.42, 0.32, (255, 232, 180))
    sph((3.0, 8.66, 5.3), (0.22, 0.02, 0.2), mat("dibn", (255, 160, 70), 0.6), seg=28)
    cuadro(-5.55, 5.0, 0.42, 0.34, (214, 200, 250))
    for (a, r) in ((-0.16, 0.13), (0.02, 0.18), (0.18, 0.12)):
        sph((-5.55 + a, 8.66, 4.98), (r, 0.02, r), mat("dibl", (255, 255, 255), 0.6), seg=24)
    Z.puerta(-10.78, -1.8, 1, (126, 190, 176))
    caja((10.72, 2.6, 3.0), (0.06, 1.1, 0.12), mat("percm", MAD, 0.45), 0.05)
    for k in range(3):
        sph((10.55, 1.85 + k * 0.75, 3.0), (0.1,) * 3, LATON(), seg=24)
    torno((10.42, 1.85, 2.72), [(0.44, 0), (0.46, 0.03), (0.26, 0.08), (0.24, 0.26), (0.12, 0.34), (0, 0.35)], mat("paja", (250, 214, 130), 0.9), rot=0)
    caja((10.5, 3.35, 2.3), (0.06, 0.2, 0.72), mat("bufa", (244, 112, 116), 0.95), 0.06)
    caja((10.44, 3.55, 2.15), (0.05, 0.16, 0.6), mat("bufa2", (255, 214, 96), 0.95), 0.05)
    # mesa con radio en la pared derecha
    caja((10.0, -1.4, 0.55), (0.62, 0.95, 0.55), mat("comod", MIEL, 0.5), 0.07)
    for z in (0.35, 0.8):
        caja((9.36, -1.4, z), (0.03, 0.8, 0.18), mat("comod2", MAD, 0.5), 0.05)
        sph((9.3, -1.4, z), (0.06,) * 3, LATON(), seg=18)
    caja((9.95, -1.4, 1.42), (0.26, 0.55, 0.3), mat("radio", (244, 84, 92), 0.35), 0.14)
    cyl((9.66, -1.62, 1.42), 0.19, 0.04, mat("radp", (255, 236, 190), 0.6), rot=(0, math.pi / 2, 0), v=36)
    for z in (1.32, 1.54):
        cyl((9.66, -1.15, z), 0.07, 0.06, LATON(), rot=(0, math.pi / 2, 0), v=20)
    S.potted_plant(7.35, 7.6, 0, 0.85, pot=(110, 196, 240), leaf=(88, 196, 104), seed=12)
    S.area_light((0, 1, 9), 900, 10, (1, 0.93, 0.84))
    S.area_light((0, -6, 5), 560, 8, (1, 0.95, 0.9)).rotation_euler = (math.radians(70), 0, 0)
    for (p, e) in (((CHIM, 7.2, 0.9), 60), ((SILLON[0] - 1.75, SILLON[1] + 0.7, 2.6), 40)):
        S.area_light(p, e, 1.2, (1, 0.66, 0.34)).rotation_euler = (math.radians(75), 0, 0)
    Z.relleno(0.55, (1, 0.95, 0.9))


TEMA = dict(
    build=Z.armando(abu_build), sun="room", near=0.1, far=40.0, armar_una_vez=True,
    vistas={
        "general": dict(loc=(0, -10, 2.2), target=(0, 6, 1.3), lens=32),
        "izq": dict(loc=(3.6, -8.2, 2.5), target=(-7.2, 4.2, 1.5), lens=32),
        "der": dict(loc=(-3.4, -8.6, 2.5), target=(7.4, 4.0, 1.5), lens=32),
        "sillon": dict(loc=(-1.2, -1.4, 2.0), target=(-3.6, 6.0, 1.35), lens=30),
        "reloj": dict(loc=(3.9, -0.6, 1.9), target=(7.5, 7.6, 1.5), lens=29),   # el reloj grande, de cerca (31/12)
        "chimenea": dict(loc=(2.6, -0.8, 1.9), target=(5.2, 8.0, 1.6), lens=30),
    },
    caminable=[[-10.3, -6], [10.3, -6], [10.3, -2.6], [9.0, -2.6], [9.0, 0.2], [10.3, 0.4], [10.3, 6.6], [7.8, 6.6], [6.4, 6.6], [3.0, 6.6], [2.6, 8.0], [-1.4, 8.0], [-1.8, 6.6], [-5.8, 7.6], [-10.3, 7.6]],
    obstaculos=[dict(rect=[SILLON[0] - 1.2, SILLON[1] - 0.95, SILLON[0] + 1.2, SILLON[1] + 1.0], nombre="sillón", alto=1.2), dict(c=[SILLON[0] + 1.85, SILLON[1] - 0.5], r=0.5, nombre="canasto", alto=0.6),
                dict(c=[SILLON[0] - 1.75, SILLON[1] + 0.9], r=0.38, nombre="lámpara"), dict(c=list(MESA), r=1.08, nombre="mesa", alto=0.72),
                dict(c=[MESA[0] - 1.45, MESA[1] + 0.35], r=0.55, nombre="puf", alto=0.48), dict(c=[MESA[0] + 1.45, MESA[1] + 0.25], r=0.55, nombre="puf", alto=0.48),
                dict(rect=[CHIM - 2.1, 6.85, CHIM + 2.1, 8.8], nombre="chimenea"), dict(rect=[-10.0, 8.0, -6.6, 8.8], nombre="biblioteca"),
                dict(rect=[7.9, 7.9, 9.3, 8.8], nombre="reloj"), dict(c=[7.35, 7.6], r=0.6, nombre="maceta"), dict(rect=[9.3, -2.4, 10.7, -0.4], nombre="cómoda", alto=1.1)],
    lugares={"centro": (0, 1.0), "frente": (0, -2.6), "izquierda": (-3.6, 0.2), "derecha": (4.5, 0.5), "fondo": (0.8, 7.2), "alfombra": (1.2, 2.4), "ventana": (0.3, 7.6),
             "sillon": (-3.7, 3.9), "junto_sillon": (-1.0, 4.0), "en_sillon": (-3.7, 5.25), "chimenea": (5.2, 6.2), "junto_chimenea": (2.7, 6.0), "biblioteca": (-8.2, 7.2), "mesa": (-6.6, 0.1), "detras_mesa": (-6.6, 3.2),
             "puerta": (-9.6, -1.8), "reloj": (8.6, 7.1), "perchero": (9.8, 2.6)},
    lugares_z={"en_sillon": 0.9},
)
