"""El jardín nuevo de Bombolín (26/12): la casa al fondo del camino, árboles con hojas, manzano con cajones, huerta con
regadera, laguna con puente y nenúfares, cerca blanca y canteros. Conserva los nombres de lugares del jardín anterior."""
import math
import random

import escenarios as S
import piezas as Z
from escenarios import mat, torus
from piezas import BLANCO, arbol, arbusto, caja, curva, hongo, malla, piedra, torno
from valle import cone, cyl, rod, sph

ROJO, AMAR, AZUL, VERDE, VIOL, NAR = (240, 74, 88), (255, 206, 64), (66, 150, 245), (76, 200, 120), (164, 116, 236), (255, 146, 60)


def casa(x, y, s=1.0):
    """La casa: paredes amarillas (como el empapelado del cuarto), techo de tejas rojas, porche y chimenea."""
    W = mat("casap", (255, 230, 140), 0.8)
    q = lambda a, b, h: (x + a * s, y + b * s, h * s)  # noqa: E731
    caja(q(0, 2.0, 1.7), (3.2 * s, 2.0 * s, 1.7 * s), W, 0.1)
    caja(q(0, 2.0, 0.2), (3.3 * s, 2.1 * s, 0.2 * s), mat("casab", (186, 180, 200), 0.85), 0.08)
    malla([q(a, b, h) for b in (-0.0, 0.02) for a, h in ((-3.15, 3.3), (0, 5.55), (3.15, 3.3))], [(0, 1, 2), (3, 5, 4)], W, 0.0, False)
    T = [mat(f"teja{k}", c, 0.6) for k, c in enumerate([(232, 82, 80), (214, 66, 70), (246, 104, 92)])]
    an = math.atan2(2.35, 3.3)
    r = random.Random(2)
    for l_ in (-1, 1):
        for i in range(8):  # hileras de tejas redondeadas
            d = (i + 0.4) / 8
            for k in range(13):
                o = sph(q(l_ * 3.75 * (1 - d), -0.45 + k * 0.4, 5.75 - 2.75 * (1 - d)), (0.36 * s, 0.22 * s, 0.09 * s), T[r.randint(0, 2)], seg=20)
                o.rotation_euler = (0, l_ * an, 0)
        o = caja(q(l_ * 1.85, 1.95, 4.25), (2.3 * s, 2.6 * s, 0.06 * s), T[1], 0.03, (0, l_ * an, 0))
        rod(q(0, -0.6, 5.72), q(l_ * 3.8, -0.6, 2.98), 0.09 * s, mat("casam", BLANCO, 0.4), v=14)
    rod(q(0, -0.6, 5.78), q(0, 4.5, 5.78), 0.14 * s, T[2], v=18)
    caja(q(1.9, 2.4, 5.4), (0.36 * s, 0.36 * s, 0.9 * s), mat("chim", (210, 130, 104), 0.8), 0.05)
    caja(q(1.9, 2.4, 6.35), (0.46 * s, 0.46 * s, 0.1 * s), mat("casam", BLANCO, 0.4), 0.04)
    # puerta celeste redondeada, con estrella; dos ventanas con cortinas y macetas; ventanita redonda arriba
    caja(q(0, -0.03, 1.25), (0.78 * s, 0.08 * s, 1.25 * s), mat("casam", BLANCO, 0.4), 0.1)
    caja(q(0, -0.1, 1.2), (0.62 * s, 0.08 * s, 1.12 * s), mat("casad", (92, 176, 238), 0.4), 0.09)
    S.star(q(0, -0.22, 1.75), 0.2 * s, mat("doorstar", (255, 220, 90), 0.4), 0.05)
    sph(q(0.42, -0.24, 1.15), (0.075 * s,) * 3, mat("laton", (244, 194, 84), 0.25), seg=24)
    for a in (-1.95, 1.95):
        caja(q(a, -0.02, 1.95), (0.72 * s, 0.07 * s, 0.7 * s), mat("casam", BLANCO, 0.4), 0.06)
        caja(q(a, -0.08, 1.95), (0.58 * s, 0.05 * s, 0.56 * s), mat("casav", (150, 216, 255), 0.1, emis=0.25), 0.03)
        for l_ in (-1, 1):
            caja(q(a + l_ * 0.44, -0.12, 1.98), (0.14 * s, 0.03 * s, 0.54 * s), mat("casac", (255, 150, 130), 0.8), 0.04)
        caja(q(a, -0.15, 1.95), (0.03 * s, 0.03 * s, 0.56 * s), mat("casam", BLANCO, 0.4), 0.01)
        caja(q(a, -0.3, 1.12), (0.74 * s, 0.22 * s, 0.15 * s), mat("casamac", (222, 128, 84), 0.7), 0.05)
        for k in range(6):
            c = [(255, 110, 150), (255, 206, 70), (255, 255, 255)][k % 3]
            sph(q(a - 0.6 + k * 0.24, -0.32, 1.4), (0.13 * s, 0.12 * s, 0.12 * s), mat(f"casaf{k % 3}", c, 0.6), seg=20)
            sph(q(a - 0.6 + k * 0.24, -0.3, 1.28), (0.15 * s, 0.14 * s, 0.09 * s), mat("casah", (92, 190, 88), 0.8), seg=20)
    torus(q(0, -0.06, 4.1), 0.42 * s, 0.09 * s, mat("casam", BLANCO, 0.4), rot=(math.pi / 2, 0, 0))
    S.disc(q(0, -0.04, 4.1), 0.4 * s, mat("casav", (150, 216, 255), 0.1, emis=0.25), 0.04)
    for k in range(3):  # escalones
        caja(q(0, -0.42 - 0.3 * k, 0.3 - 0.1 * k), ((1.1 + 0.12 * k) * s, 0.3 * s, 0.1 * s), mat("casab", (186, 180, 200), 0.85), 0.05)


def laguna(x, y):
    torno((x, y, 0), [(1.1, 0.0), (1.06, 0.09), (0.98, 0.09), (0.94, 0.03)], mat("lagb", (232, 208, 150), 0.95), esc=(3.6, 2.0), n=96)
    torno((x, y, 0.04), [(0.99, 0.0), (0.02, 0.004)], mat("laga", (86, 190, 242), 0.05), esc=(3.6, 2.0), n=96)
    for k, (a, b, r) in enumerate([(-1.0, -0.2, 0.5), (1.5, 0.2, 0.42), (0.2, 0.6, 0.36)]):  # ondas
        for j in (1.0, 0.65):
            torus((x + a, y + b, 0.045), r * j, 0.012, mat("lago", (196, 236, 255), 0.2), sc=(1.4, 0.8, 0.5))
    r = random.Random(4)
    for k in range(26):
        a = k * 2 * math.pi / 26
        piedra(x + 3.95 * math.cos(a), y + 2.2 * math.sin(a), r.uniform(0.2, 0.36), [(190, 186, 204), (172, 170, 192), (206, 198, 206)][k % 3], sd=k)
    for (a, b, q) in [(-2.2, 0.3, 0.42), (-1.5, -0.7, 0.32), (1.9, -0.6, 0.38), (2.5, 0.4, 0.3), (0.6, 1.1, 0.32)]:
        n, c = 28, [(x + a, y + b, 0.07)]
        for i in range(n + 1):
            t = 0.25 + (2 * math.pi - 0.5) * i / n
            c.append((x + a + q * math.cos(t), y + b + q * 0.8 * math.sin(t), 0.085))
        malla(c, [(0, i + 1, i + 2) for i in range(n)], mat("nenu", (84, 186, 96), 0.5), 0.02)
    for (a, b) in [(-2.2, 0.3), (1.9, -0.6)]:
        for k in range(8):
            t = k * math.pi / 4
            o = sph((x + a + 0.1 * math.cos(t), y + b + 0.1 * math.sin(t), 0.17), (0.11, 0.05, 0.03), mat("nenf", (255, 160, 200), 0.5), seg=16)
            o.rotation_euler = (0, -0.7, t)
        sph((x + a, y + b, 0.18), (0.05,) * 3, mat("nenc", (255, 220, 90), 0.5), seg=14)
    for k in range(11):  # juncos
        a, h = -3.3 + r.uniform(-0.45, 0.45), r.uniform(0.9, 1.7)
        b = 1.1 + r.uniform(-0.3, 0.3)
        curva([(x + a, y + b, 0), (x + a + 0.04, y + b, h * 0.6), (x + a + r.uniform(-0.2, 0.2), y + b, h)], 0.028, mat("junco", (98, 176, 84), 0.8), n=4, v=8)
        if k % 2 == 0:
            cyl((x + a + 0.05, y + b, h * 0.92), 0.07, 0.36, mat("junp", (150, 96, 62), 0.85), v=18)


def huerta(x, y):
    """Cantero de madera con zanahorias, lechugas y tomates, y una regadera al lado."""
    M = mat("huem", (206, 142, 84), 0.75)
    caja((x, y, 0.13), (1.75, 0.95, 0.12), mat("huet", (132, 88, 62), 0.95), 0.05)
    for s in (-1, 1):
        caja((x, y + s * 1.0, 0.17), (1.85, 0.07, 0.17), M, 0.04)
        caja((x + s * 1.82, y, 0.17), (0.07, 1.05, 0.17), M, 0.04)
    for k in range(6):  # zanahorias
        a = x - 1.45 + k * 0.3
        cone((a, y - 0.55, 0.3), 0.05, 0.1, 0.18, mat("zana", NAR, 0.5), v=18)
        for j in range(5):
            t = j * 1.257
            rod((a, y - 0.55, 0.36), (a + 0.1 * math.cos(t), y - 0.55 + 0.1 * math.sin(t), 0.72), 0.018, mat("zanh", (96, 200, 92), 0.7), v=8)
    for k in range(4):  # lechugas
        a = x - 1.3 + k * 0.62
        for j in range(9):
            t, e = j * 2.4, 0.1 + 0.02 * j
            o = sph((a + e * math.cos(t), y + 0.05 + e * math.sin(t), 0.38 + 0.02 * j), (0.15, 0.05, 0.15), mat(f"lech{j % 2}", [(150, 220, 96), (120, 204, 84)][j % 2], 0.7), seg=18)
            o.rotation_euler = (0.5 * math.sin(t), 0, t + 1.57)
    for k in range(3):  # tomates con su palo
        a = x + 0.75 + k * 0.42
        rod((a, y + 0.6, 0.2), (a, y + 0.6, 1.25), 0.025, M, v=10)
        for j in range(7):
            sph((a + 0.12 * math.cos(j * 2.4), y + 0.6 + 0.1 * math.sin(j * 2.4), 0.45 + j * 0.11), (0.13, 0.12, 0.09), mat("tomh", (84, 180, 88), 0.8), seg=18)
        for j in range(3):
            sph((a + 0.15 * math.cos(j * 2.0 + 3.6), y + 0.46, 0.5 + j * 0.24), (0.09,) * 3, mat("tom", ROJO, 0.25), seg=24)
    rx, ry = x + 2.35, y - 0.75  # regadera
    A = mat("rega", (74, 150, 240), 0.25)
    torno((rx, ry, 0), [(0.27, 0), (0.3, 0.04), (0.27, 0.42), (0.2, 0.5), (0.17, 0.5), (0.2, 0.36)], A)
    rod((rx + 0.24, ry, 0.14), (rx + 0.62, ry, 0.52), 0.045, A, v=16)
    o = cone((rx + 0.66, ry, 0.56), 0.05, 0.13, 0.1, mat("regam", AMAR, 0.3), v=28)
    o.rotation_euler = (0, 0.8, 0)
    curva([(rx - 0.25, ry, 0.14), (rx - 0.52, ry, 0.3), (rx - 0.4, ry, 0.62), (rx, ry, 0.68), (rx + 0.16, ry, 0.48)], 0.03, mat("regam", AMAR, 0.3), n=6)


def cerca_blanca(p, q, paso=0.55):
    M = mat("cerb", (255, 252, 246), 0.5)
    n = max(1, int(math.dist(p, q) / paso))
    dx, dy = (q[0] - p[0]) / n, (q[1] - p[1]) / n
    rz = math.atan2(dy, dx)
    for z in (0.36, 0.78):
        rod((*p, z), (*q, z), 0.05, M, v=14)
    for k in range(n + 1):
        x, y = p[0] + k * dx, p[1] + k * dy
        caja((x, y, 0.52), (0.15, 0.045, 0.52), M, 0.05, (0, 0, rz))
        cone((x, y, 1.13), 0.19, 0.02, 0.24, M, rot=(0, 0, rz + math.pi / 4), v=4)


def jardin_build():
    g = Z.pasto()
    Z.lomas()
    S.strip_on(g, [(0.5, -8), (0.0, 1), (1.6, 8), (0.9, 14), (0.6, 21.5)], lambda t: 2.1 * (1 - t) + 1.3 * t, mat("camino", (246, 222, 176), 0.95))
    r = random.Random(12)
    B = [(0.5, -8), (0.0, 1), (1.6, 8), (0.9, 14), (0.6, 21.5)]
    for i in range(len(B) - 1):  # piedritas al borde del camino, solo atrás
        for k in range(9):
            t = k / 9
            x, y = B[i][0] + (B[i + 1][0] - B[i][0]) * t, B[i][1] + (B[i + 1][1] - B[i][1]) * t
            if y < 7:
                continue
            for s in (-1, 1):
                piedra(x + s * 1.25, y, r.uniform(0.13, 0.2), (206, 198, 206), sd=k)
    casa(0.6, 23.0, 1.35)
    for a in [(-7, 7, 1.35, (84, 190, 92), ROJO, 1), (7.4, 9.4, 1.4, (104, 200, 84), None, 2), (-11.5, 13.6, 1.5, (120, 204, 88), None, 3), (12, 15.5, 1.4, (84, 190, 92), NAR, 4),
              (-8.5, 21, 1.4, (104, 200, 84), None, 5), (9.5, 22.5, 1.4, (120, 204, 88), None, 6), (-15.5, 3, 1.5, (104, 200, 84), None, 7), (15.5, 3, 1.5, (84, 190, 92), ROJO, 8),
              (-16, -5, 1.4, (120, 204, 88), None, 9), (16, -5, 1.4, (104, 200, 84), None, 10), (-18, 11, 1.6, (84, 190, 92), None, 11), (18, 10.5, 1.6, (120, 204, 88), None, 12)]:
        arbol(*a)
    for k, (x, y) in enumerate([(-5.9, 5.9), (-6.6, 5.7)]):  # manzanas caídas
        sph((x, y, 0.12), (0.13,) * 3, mat("manz", ROJO, 0.25), seg=28)
        rod((x, y, 0.22), (x + 0.03, y, 0.32), 0.014, mat("tronco", (156, 106, 66), 0.85), v=8)
    # casita de pájaros en el árbol de la derecha
    cyl((6.0, 7.6, 1.3), 0.06, 2.6, mat("huem", (206, 142, 84), 0.75), v=18)
    caja((6.0, 7.6, 2.85), (0.34, 0.3, 0.34), mat("paj", AZUL, 0.4), 0.05)
    for s in (-1, 1):
        caja((6.0 + s * 0.24, 7.55, 3.32), (0.36, 0.42, 0.04), mat("pajt", ROJO, 0.4), 0.03, (0, s * 0.72, 0))
    S.disc((6.0, 7.28, 2.92), 0.12, mat("pajh", (60, 44, 60), 0.9), 0.03)
    rod((6.0, 7.3, 2.68), (6.0, 7.08, 2.68), 0.025, mat("pajp", AMAR, 0.4), v=10)
    laguna(-6.0, 16.0), huerta(9.2, 4.6)
    for a in [(-5.5, 3.5, 0.95, (95, 195, 80), (255, 255, 255), 1), (5.6, 4.2, 0.85, (110, 204, 84), (255, 130, 170), 2), (-9.5, 4.0, 1.15, (84, 188, 88), (255, 206, 70), 3),
              (-8.5, 10.0, 1.0, (110, 204, 84), (190, 130, 255), 4), (-14, -1.5, 1.1, (95, 195, 80), (255, 130, 170), 5), (13.6, -1.5, 1.1, (95, 195, 80), (255, 255, 255), 6),
              (-2.6, 21.6, 0.9, (84, 188, 88), (255, 130, 170), 7), (3.9, 21.6, 0.9, (84, 188, 88), (255, 206, 70), 8)]:
        arbusto(*a)
    for a in [(-4.1, 1.2, 1.05), (-3.45, 1.75, 0.7), (4.6, 1.3, 0.85), (-12, 9, 1.1)]:
        hongo(*a)
    for a in [(3.6, 2.6, 0.5), (4.25, 2.95, 0.32), (-9, 8, 0.75), (-8.2, 8.3, 0.45), (-1.9, 13.2, 0.4)]:
        piedra(*a, sd=a[0])
    cerca_blanca((4.4, 18.6), (15, 18.6)), cerca_blanca((-15, 18.6), (-2.4, 18.6)), cerca_blanca((11.8, 9.6), (15.5, 7.0))
    for (x, y, n, sd) in [(-4.9, 0.0, 9, 1), (5.2, -0.9, 9, 2), (-7.6, 2.4, 8, 3), (8.0, 1.6, 8, 4), (-2.9, 5.6, 6, 5), (3.7, 6.9, 6, 6), (-11.2, 6.6, 7, 7), (12.4, 7.0, 7, 8),
                          (-1.4, 10.4, 6, 9), (5.0, 13.2, 7, 10), (-11, -2.6, 8, 21), (11, -3.2, 8, 22), (3.6, 17.8, 7, 23), (-2.2, 17.9, 7, 24), (9, 17.8, 8, 25), (-12, 17.9, 8, 26)]:
        Z.flores(x, y, n, sd)
    Z.matas(((-17, 17), (-5.5, 21)), 460, lambda x, y: abs(x - 0.7) < 2.3 or (-10.5 < x < -1.7 and 13.4 < y < 18.6) or (7.2 < x < 12 and 3.3 < y < 5.9))
    S.clouds()
    sph((14, 40, 14), (2.2, 2.2, 2.2), mat("sunball", (255, 225, 90), 0.5, emis=3))


TEMA = dict(
    build=Z.armando(jardin_build), sun="meadow", near=0.1, far=120.0, armar_una_vez=True,
    vistas={
        "general": dict(loc=(0, -10, 2.2), target=(0, 6, 1.3), lens=32),
        "izq": dict(loc=(4.0, -8.5, 2.3), target=(-8.5, 9.5, 1.2), lens=32),
        "der": dict(loc=(-4.0, -8.5, 2.3), target=(8.5, 9.0, 1.2), lens=32),
        "detalle": dict(loc=(-2.0, 7.6, 2.3), target=(-6.4, 16.0, 0.7), lens=30),
        "casa": dict(loc=(1.6, 8.0, 2.1), target=(0.5, 20.0, 2.3), lens=30),
        "huerta": dict(loc=(6.0, -2.4, 2.1), target=(9.0, 5.4, 0.9), lens=30),
    },
    caminable=[[-14, -6], [14, -6], [14, 2.6], [6.9, 2.6], [4.6, 6.2], [4.6, 17.6], [2.6, 21], [-1.4, 21], [-1.6, 13.0], [-10.6, 13.0], [-10.6, 9.0], [-14, 7]],
    obstaculos=[dict(c=[-7, 7], r=0.6, nombre="manzano"), dict(c=[-11.5, 13.6], r=0.7, nombre="tronco"), dict(c=[7.4, 9.4], r=0.6, nombre="tronco"),
                dict(c=[-5.5, 3.5], r=0.95, nombre="arbusto"), dict(c=[5.6, 4.2], r=0.85, nombre="arbusto"), dict(c=[-9.5, 4.0], r=1.15, nombre="arbusto"),
                dict(c=[-8.5, 10.0], r=1.0, nombre="arbusto"), dict(c=[3.85, 2.75], r=0.65, nombre="piedras", alto=0.5), dict(c=[-8.8, 8.1], r=0.8, nombre="piedras", alto=0.6),
                dict(c=[-3.8, 1.4], r=0.65, nombre="hongos"), dict(c=[4.6, 1.3], r=0.4, nombre="hongo"), dict(c=[-12, 9], r=0.5, nombre="hongo"),
                dict(rect=[7.3, 3.5, 12.0, 5.7], nombre="huerta", alto=1.2), dict(c=[6.0, 7.6], r=0.25, nombre="poste")],
    lugares={"centro": (0, 1.0), "frente": (0, -2.4), "camino": (1.2, 6.0), "lejos": (0.9, 13.0), "laguna": (-5.4, 12.6), "orilla": (-7.5, 12.6),
             "arbol": (-7.3, 5.5), "manzano": (-7.3, 5.5), "hongos": (-2.7, 0.7), "flores": (-4.8, -1.4), "piedras": (2.7, 1.6), "cerca": (5.0, 6.0),
             "arbusto": (-5.4, 2.1), "detras_arbusto": (-5.4, 4.9), "arbusto_izq": (-5.4, 2.1), "detras_arbusto_izq": (-5.4, 4.9),
             "arbusto_der": (4.7, 3.2), "detras_arbusto_der": (5.6, 5.45), "escondite": (-9.5, 5.6), "detras_arbusto_grande": (-9.5, 5.6), "arbusto_grande": (-9.0, 2.3),
             "detras_hongos": (-3.7, 2.6), "detras_piedras": (3.9, 3.8), "junto_arbol": (-6.8, 8.2), "izquierda": (-4.5, 0.5), "derecha": (4.5, 0.5),
             "huerta": (9.0, 2.4), "puerta_casa": (0.6, 20.6)},
)


def jardin_noche():
    """El jardín de noche (28/12): luna grande, faroles junto al camino y luz cálida que sale de la casa."""
    import piezas as Z
    jardin_build()
    for (x, y) in FAROLES:
        cyl((x, y, 0.95), 0.05, 1.9, mat("poste", (96, 74, 62), 0.6))
        sph((x, y, 0.06), (0.17, 0.17, 0.09), mat("poste", (96, 74, 62), 0.6))
        sph((x, y, 2.05), (0.21, 0.21, 0.24), mat("farl", (255, 214, 130), 0.3, emis=2.0))
        cone((x, y, 2.33), 0.27, 0.03, 0.18, mat("poste", (96, 74, 62), 0.6))
    Z.anochecer()
    Z.luna((13, 60, 18), 1.4)
    Z.faroles([(x, y - 0.35, 1.95, 110) for (x, y) in FAROLES] + [(0.6, 19.5, 3.6, 260), (-6.8, 3.2, 3.8, 120), (8.6, 1.5, 3.8, 120), (0.3, 0.5, 5.5, 130)])
    Z.relleno(0.32, (0.62, 0.74, 1.0))


FAROLES = [(-2.0, 7.4), (3.6, 9.0), (-1.4, 18.0), (2.7, 18.0)]
OBST_NOCHE = [dict(c=[x, y], r=0.25, nombre="farol") for (x, y) in FAROLES]
