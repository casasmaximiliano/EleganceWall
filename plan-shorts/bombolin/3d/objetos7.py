"""Objetos 3D del día 7 («¡Feliz cumple, Abu Tortu!»), mismo estilo, luz y lienzo que objetos4/5/6.py.

Pastel de cumpleaños, pastel mojado por la lluvia, pastel de frutas, lista con lápiz, teclado de juguete,
notas musicales, piedra pintada con un corazón, paleta de pintor, cohete, nube, guirnalda de banderines,
regalo, racimo de uvas y globo azul.
Uso: python3 objetos7.py CARPETA_SALIDA [objeto ...]
No pisa archivos que ya existan en la carpeta.
"""
import math
import os
import random

import bpy  # noqa: F401  (carga mathutils)
from mathutils import Vector

from objetos import cam, setup
from objetos4 import meta, group, fit, R, box, deform, shine, tube, shape, rounded, since, one_leaf
from modelos import mat, sphere, cyl, torus, cone
import modelos as M


_N = 0


def _tag(base):
    """Nombre único por pieza de metaball (los que comparten nombre base se funden entre sí)."""
    global _N
    _N += 1
    return f"{base}{_N}x"


INK = (45, 40, 55)


def bcyl(loc, r, h, m, bev=0.04, rot=(0, 0, 0)):
    """Cilindro con el borde redondeado."""
    o = cyl(loc, r, h, m, rot=rot)
    b = o.modifiers.new("bev", "BEVEL")
    b.width, b.segments = bev, 4
    return o


def teardrop(loc, s, m, up=True):
    """Gota (punta arriba si up) de radio s."""
    o = sphere(loc, (1, 1, 1), m, seg=32)
    sg = 1 if up else -1
    deform(o, lambda v: Vector((v.x * (1 - max(sg * v.z, 0)) ** 0.8, v.y * (1 - max(sg * v.z, 0)) ** 0.8,
                                v.z * (1.6 if sg * v.z > 0 else 1.0))))
    o.scale = (s, s, s)
    return o


def berry(loc, s=1.0, rot=(0, 0, 0)):
    """Fresa chiquita (para decorar pasteles): cuerpo rojo en punta hacia abajo, semillitas y hojitas verdes."""
    Rd = mat("berry7", (235, 35, 55), 0.25)

    def build():
        b = sphere((0, 0, 0), (1, 1, 1), Rd, seg=32)
        deform(b, lambda v: Vector((v.x * (0.55 + 0.45 * (v.z + 1) / 2) ** 1.2,
                                    v.y * (0.55 + 0.45 * (v.z + 1) / 2) ** 1.2, v.z * (1.2 if v.z < 0 else 1))))
        b.scale = (0.13 * s, 0.13 * s, 0.14 * s)
        Sd = mat("seed7", (255, 225, 90), 0.4)
        for zz, xx in [(-0.04, -0.05), (-0.04, 0.05), (0.04, 0.0), (0.04, -0.09), (0.04, 0.09), (-0.1, 0.0)]:
            sphere((xx * s, -0.115 * s * math.sqrt(max(0.2, 1 - (xx / 0.13) ** 2)), zz * s),
                   (0.014 * s, 0.01 * s, 0.02 * s), Sd, seg=10)
        G = mat("berryleaf7", (60, 180, 70), 0.5)
        for k in range(5):
            a = k / 5 * 2 * math.pi
            o = sphere((0.06 * s * math.cos(a), 0.06 * s * math.sin(a), 0.135 * s), (0.07 * s, 0.025 * s, 0.012 * s), G,
                       seg=16)
            o.rotation_euler = (0, R(-15), a)
    return group(since(build), loc, rot)


# ------------------------------------------------------------------ pasteles
def _tier(z0, r, h, side, cap, rough, wet, seed, n_drips=None):
    """Un piso del pastel: bizcocho con cobertura arriba, chorreaditos y copitos de crema en la base."""
    random.seed(seed)
    bcyl((0, 0, z0 + h / 2), r, h, side, 0.05)
    bcyl((0, 0, z0 + h + 0.02), r + 0.025, 0.08, cap, 0.035)
    n = n_drips or int(2 * math.pi * r / 0.16)
    for k in range(n):
        a = k / n * 2 * math.pi + random.uniform(-0.08, 0.08)
        L = h * (random.uniform(0.15, 0.42) if not wet else random.uniform(0.55, 1.0))
        rr = r + 0.012
        sphere((rr * math.cos(a), rr * math.sin(a), z0 + h + 0.03 - L / 2), (0.065, 0.065, L / 2 + 0.03), cap, seg=24)
        sphere((rr * math.cos(a), rr * math.sin(a), z0 + h + 0.03 - L), (0.075, 0.075, 0.075), cap, seg=24)
    nd = int(2 * math.pi * r / 0.13)
    for k in range(nd):
        a = k / nd * 2 * math.pi
        sphere(((r + 0.02) * math.cos(a), (r + 0.02) * math.sin(a), z0 + 0.05), (0.075, 0.075, 0.065),
               mat("dollop7", (255, 250, 240), rough), seg=20)


def _candle(x, y, z, col, lit=True, tilt=(0, 0, 0)):
    def build():
        c = mat("candle7", col, 0.35)
        bcyl((0, 0, 0.19), 0.05, 0.38, c, 0.015)
        for zz in (0.08, 0.19, 0.3):  # rayitas blancas
            torus((0, 0, zz), 0.05, 0.014, mat("candlew7", (255, 255, 255), 0.35))
        cyl((0, 0, 0.41), 0.01, 0.06, mat("wick7", INK, 0.6))
        if lit:
            teardrop((0, 0, 0.5), 0.065, mat("flame7", (255, 150, 30), 0.3, emis=4.0))
            teardrop((0, -0.025, 0.49), 0.035, mat("flamec7", (255, 245, 170), 0.3, emis=6.0))
        else:  # humito gris de vela recién apagada
            tube([(0, 0, 0.45), (0.04, 0, 0.55), (-0.03, 0, 0.65), (0.03, 0, 0.76)], 0.016,
                 mat("smoke7", (170, 170, 185), 0.6, alpha=0.7), radii=[1.0, 0.9, 0.7, 0.4])
    return group(since(build), (x, y, z), tilt)


def cake_build(wet=False, lit=None):
    sc = setup()
    lit = (not wet) if lit is None else lit
    rough = 0.12 if wet else 0.4
    Pk = mat("pinkside7", (245, 125, 170) if not wet else (225, 105, 150), rough)
    Wt = mat("whitecap7", (255, 252, 245) if not wet else (240, 240, 250), rough)
    Ws = mat("whiteside7", (255, 248, 238) if not wet else (238, 236, 245), rough)
    Pc = mat("pinkcap7", (245, 100, 160) if not wet else (230, 90, 150), rough)
    # plato celeste con borde
    Pl = mat("plate7", (150, 210, 255), 0.25)
    bcyl((0, 0, 0.04), 1.3, 0.08, Pl, 0.03)
    torus((0, 0, 0.08), 1.28, 0.035, Pl)
    h1 = 0.62 if not wet else 0.5
    h2 = 0.5 if not wet else 0.4
    # piso de abajo: rosado con chorreado blanco
    bot = since(lambda: _tier(0.08, 0.95, h1, Pk, Wt, rough, wet, 1))
    z1 = 0.08 + h1 + 0.07
    for k in range(8):  # fresas en el escalón
        a = k / 8 * 2 * math.pi + 0.2
        if wet and k in (1, 4):
            continue  # se cayeron al plato
        bot += [berry((0.8 * math.cos(a), 0.8 * math.sin(a), z1 + 0.13), 1.05, (0, 0, a))]
    if wet:
        group(bot, (0, 0, 0), (0, 0, 0), 1.0).scale = (1.06, 1.06, 1.0)

    def top():
        _tier(z1, 0.62, h2, Ws, Pc, rough, wet, 2)
        zt = z1 + h2 + 0.08
        cols = [(80, 150, 245), (255, 200, 40), (120, 210, 90), (180, 110, 230), (255, 130, 60)]
        for k in range(5):
            a = R(-72 + k * 72)
            tl = (R(random.uniform(-22, 22)), R(random.uniform(-22, 22)), 0) if wet else (0, 0, 0)
            _candle(0.36 * math.cos(a), 0.36 * math.sin(a), zt - 0.02, cols[k], lit=lit, tilt=tl)
        berry((0, 0, zt + 0.12), 1.25)
    tp = [o for o in since(top) if o.parent is None]
    if wet:  # el piso de arriba se resbaló y se ladeó
        group(tp, (0.1, 0, -0.08), (0, R(7), 0))
        Dr = mat("raindrop7", (90, 175, 255), 0.05, alpha=0.9)
        random.seed(7)
        for (x, y, z, s) in [(-1.05, -0.4, 2.0, 0.12), (-0.4, -0.6, 2.45, 0.1), (0.45, -0.5, 2.25, 0.13),
                             (1.1, -0.3, 1.75, 0.11), (-0.95, -0.7, 1.25, 0.09), (1.2, -0.8, 1.05, 0.1),
                             (0.05, -0.9, 2.05, 0.08)]:
            teardrop((x, y, z), s, Dr)
            shine((x - 0.3 * s, y - s * 0.95, z + 0.2 * s), s * 2.2, rot=(0, R(-30), 0))
        # charco rosado y blanco de cobertura derretida en el plato, y fresas caídas
        sphere((-0.75, -0.75, 0.1), (0.42, 0.3, 0.03), Pc, seg=32)
        sphere((0.85, -0.6, 0.1), (0.35, 0.28, 0.03), Wt, seg=32)
        sphere((0.25, -1.0, 0.1), (0.3, 0.18, 0.025), mat("puddle7", (110, 185, 255), 0.05, alpha=0.85), seg=32)
        berry((-0.95, -0.95, 0.19), 1.0, (R(80), 0, R(20)))
        berry((1.05, -0.85, 0.19), 1.0, (R(-75), 0, R(-30)))
    cam(sc, (0, 0, 0.9), 3.2, height=2.9)
    return sc


def cake():
    """Pastel de cumpleaños de dos pisos: rosado con chorreado blanco abajo, blanco con chorreado rosado arriba,
    fresas, copitos de crema y cinco velitas encendidas, sobre un plato celeste."""
    return cake_build(False)


def cake_out():
    """El mismo pastel con las cinco velitas recién sopladas (apagadas, con humito): para «¡Sopla las velitas!»."""
    return cake_build(False, lit=False)


def cake_wet():
    """El mismo pastel mojado por la lluvia: aplastado, el piso de arriba ladeado, la cobertura chorreada hasta el
    plato, velitas torcidas y apagadas (con humito), fresas caídas, charcos y gotas de lluvia."""
    return cake_build(True)


def fruit_cake():
    """Pastel de frutas de un piso: bizcocho con capas de crema y mermelada, y arriba fresas, rodajas de plátano y
    uvas moradas y verdes."""
    sc = setup()
    Sp = mat("sponge7", (245, 200, 120), 0.6)
    Cr = mat("cream7", (255, 250, 240), 0.4)
    Jm = mat("jam7", (225, 45, 70), 0.2)
    Pl = mat("plate7", (150, 210, 255), 0.25)
    bcyl((0, 0, 0.04), 1.3, 0.08, Pl, 0.03)
    torus((0, 0, 0.08), 1.28, 0.035, Pl)
    bcyl((0, 0, 0.08 + 0.32), 1.0, 0.64, Sp, 0.05)
    torus((0, 0, 0.32), 1.0, 0.04, Cr)  # capas de crema y mermelada a la vista
    torus((0, 0, 0.4), 1.0, 0.035, Jm)
    torus((0, 0, 0.48), 1.0, 0.04, Cr)
    bcyl((0, 0, 0.74), 1.02, 0.08, Cr, 0.035)
    n = 32
    for k in range(n):  # copitos de crema en el borde de arriba
        a = k / n * 2 * math.pi
        sphere((0.96 * math.cos(a), 0.96 * math.sin(a), 0.8), (0.09, 0.09, 0.08), Cr, seg=20)
        sphere((1.02 * math.cos(a), 1.02 * math.sin(a), 0.11), (0.07, 0.07, 0.06), Cr, seg=16)
    zt = 0.79
    # anillo de fresas
    for k in range(9):
        a = k / 9 * 2 * math.pi
        berry((0.72 * math.cos(a), 0.72 * math.sin(a), zt + 0.12), 1.25, (R(-25), 0, a + R(90)))
    # rodajas de plátano, un poco paradas para que se vean
    Bn = mat("banana7", (255, 228, 120), 0.4)
    Bc = mat("bananac7", (235, 190, 70), 0.4)
    for k in range(8):
        a = k / 8 * 2 * math.pi + 0.35
        x, y = 0.43 * math.cos(a), 0.43 * math.sin(a)
        bcyl((x, y, zt + 0.1), 0.15, 0.05, Bn, 0.02, rot=(R(55), 0, 0))
        torus((x, y - 0.03, zt + 0.11), 0.08, 0.01, Bc, rot=(R(55), 0, 0))
        for j in range(3):
            aa = j / 3 * 2 * math.pi
            sphere((x + 0.03 * math.cos(aa), y - 0.03, zt + 0.11 + 0.03 * math.sin(aa)), (0.012, 0.012, 0.012),
                   mat("bseed7", (150, 110, 60), 0.5), seg=10)
    # montañita de uvas en el centro
    Gp = mat("grape7", (130, 55, 175), 0.15)
    Gg = mat("grapeg7", (150, 215, 80), 0.15)
    random.seed(3)
    pts = []
    for k in range(7):  # uvas moradas en ronda y verdes en el medio
        a = k / 7 * 2 * math.pi
        pts.append((0.2 * math.cos(a), 0.2 * math.sin(a), 0.09, Gp))
    for (x, y) in [(0.0, 0.0), (0.07, -0.08), (-0.08, 0.06)]:
        pts.append((x, y, 0.2, Gg))
    for (x, y, z, m) in pts:
        sphere((x, y, zt + z), (0.1, 0.1, 0.1), m, seg=24)
        shine((x - 0.03, y - 0.09, zt + z + 0.04), 0.5, rot=(0, R(-30), 0))
    cam(sc, (0, 0, 0.5), 3.0, height=3.6)
    return sc


# ------------------------------------------------------------------ lista
def list_():
    """Hoja de papel rayada (renglones celestes y margen rojo) con una lista: casillas con tildes verdes y
    garabatos de letra; esquina doblada y un lápiz amarillo apoyado."""
    sc = setup()
    Pp = mat("paper7", (255, 253, 245), 0.7)
    Ln = mat("line7", (120, 185, 245), 0.5)
    Mg = mat("margin7", (240, 80, 90), 0.5)
    Wr = mat("write7", (50, 70, 160), 0.5)
    Ck = mat("check7", (40, 175, 80), 0.4)
    Wp, Hp = 1.5, 1.95
    parts = [box((0, 0, Hp / 2), (Wp, 0.03, Hp), Pp, 0.012)]
    for k in range(7):
        z = 0.3 + k * 0.215
        parts.append(box((0.05, -0.02, z), (Wp - 0.12, 0.012, 0.022), Ln, 0.004))
    parts.append(box((-0.45, -0.022, Hp / 2), (0.025, 0.012, Hp - 0.04), Mg, 0.004))
    # título (garabato más grueso)
    pts = [(-0.3 + j * 0.06, -0.035, 1.73 + 0.04 * math.sin(j * 1.7)) for j in range(12)]
    parts.append(tube(pts, 0.025, Wr))
    random.seed(4)
    for k in range(4):
        z = 1.43 - k * 0.32
        # casilla
        for (dx, dz, w, h) in [(0, 0.08, 0.17, 0.025), (0, -0.08, 0.17, 0.025), (-0.075, 0, 0.025, 0.17),
                               (0.075, 0, 0.025, 0.17)]:
            parts.append(box((-0.62 + dx, -0.03, z + dz), (w, 0.015, h), Wr, 0.006))
        if k < 3:  # tilde verde grande
            parts.append(tube([(-0.69, -0.05, z + 0.01), (-0.63, -0.05, z - 0.07), (-0.5, -0.05, z + 0.16)],
                              0.03, Ck, poly=True))
        n = random.randint(9, 13)
        pts = [(-0.35 + j * 0.065, -0.035, z + 0.03 * math.sin(j * 2.1 + k)) for j in range(n)]
        parts.append(tube(pts, 0.018, Wr))
    # esquina de abajo a la derecha doblada
    parts.append(shape([(0, 0), (-0.28, 0), (0, 0.28)], mat("paperfold7", (225, 225, 220), 0.7), depth=0.006,
                       bevel=0.006, loc=(Wp / 2, -0.03, 0.0)))
    group(parts, (0, 0, 0), (R(-8), 0, R(-6)))
    # lápiz amarillo cruzado adelante

    def pencil():
        Yl = mat("pencil7", (255, 200, 30), 0.35)
        cyl((0, 0, 0), 0.075, 1.3, Yl)
        for k in range(6):  # caras del lápiz (rayitas más oscuras)
            a = k / 6 * 2 * math.pi
            box((0.074 * math.cos(a), 0.074 * math.sin(a), 0), (0.012, 0.012, 1.28),
                mat("pencil7b", (235, 165, 20), 0.35), 0.004, rot=(0, 0, a))
        cyl((0, 0, 0.7), 0.078, 0.12, mat("ferrule7", (200, 205, 215), 0.2, metal=0.6))
        o = cyl((0, 0, 0.82), 0.075, 0.14, mat("eraser7", (255, 130, 160), 0.6))
        b = o.modifiers.new("bev", "BEVEL")
        b.width, b.segments = 0.03, 4
        cone((0, 0, -0.75), 0.075, 0.025, 0.2, mat("wood7", (245, 205, 150), 0.6))
        cone((0, 0, -0.875), 0.025, 0.0, 0.06, mat("lead7", INK, 0.4))
    group(since(pencil), (0.45, -0.35, 0.75), (0, R(-40), 0))
    cam(sc, (0, 0, 1.0), 2.6, height=1.3)
    return sc


# ------------------------------------------------------------------ teclado musical
def keyboard():
    """Teclado musical de juguete: carcasa roja, panel amarillo con parlante y botones de colores, teclas
    blancas y negras grandes."""
    sc = setup()

    def build():
        Bd = mat("kbbody7", (235, 60, 75), 0.35)
        Pn = mat("kbpanel7", (255, 205, 50), 0.4)
        Wk = mat("kbwhite7", (255, 255, 255), 0.3)
        Bk = mat("kbblack7", (40, 40, 55), 0.3)
        L, D = 2.9, 1.25
        box((0, 0, 0.17), (L, D, 0.34), Bd, 0.12)
        box((0, 0.33, 0.35), (L - 0.2, 0.42, 0.05), Pn, 0.03)
        # parlante (círculo de agujeritos) a la izquierda
        for ring, n in [(0.0, 1), (0.07, 6), (0.14, 12)]:
            for k in range(n):
                a = k / n * 2 * math.pi
                sphere((-1.05 + ring * math.cos(a), 0.33 + ring * math.sin(a), 0.38), (0.025, 0.025, 0.012),
                       mat("kbhole7", INK, 0.6), seg=12)
        torus((-1.05, 0.33, 0.375), 0.19, 0.02, mat("kbring7", (250, 250, 250), 0.4))
        # botones de colores
        for k, col in enumerate([(70, 140, 250), (80, 200, 100), (180, 100, 235), (255, 120, 50)]):
            x = 0.25 + k * 0.28
            bcyl((x, 0.33, 0.39), 0.09, 0.07, mat(f"kbbtn{k}7", col, 0.25), 0.025)
        # perilla
        bcyl((-0.55, 0.33, 0.4), 0.1, 0.1, mat("kbknob7", (70, 140, 250), 0.3), 0.03)
        # teclas blancas
        n = 11
        w = (L - 0.3) / n
        for k in range(n):
            x = -(L - 0.3) / 2 + w * (k + 0.5)
            box((x, -0.22, 0.36), (w - 0.035, 0.68, 0.1), Wk, 0.025)
        # teclas negras (patrón 2 y 3)
        for k in range(n - 1):
            if k % 7 in (2, 6):
                continue
            x = -(L - 0.3) / 2 + w * (k + 1)
            box((x, -0.06, 0.44), (w * 0.55, 0.4, 0.1), Bk, 0.02)
    group(since(build), (0, 0, 0), (R(22), 0, 0))
    cam(sc, (0, 0, 0.3), 3.2, height=2.6)
    return sc


# ------------------------------------------------------------------ notas musicales
def _note_head(x, z, m, s=1.0):
    o = sphere((x, 0, z), (0.24 * s, 0.13 * s, 0.17 * s), m, seg=40)
    o.rotation_euler = (0, R(-25), 0)
    return o


def music_notes():
    """Dos notas musicales gruesas: una corchea doble (azul) y una corchea con banderita (rosada), con brillitos."""
    sc = setup()
    Bl = mat("noteb7", (60, 130, 250), 0.2)
    Pk = mat("notep7", (250, 80, 150), 0.2)
    # corchea doble azul (dos cabezas, dos plicas y una barra gruesa inclinada)
    heads = [(-0.85, 0.0), (0.05, 0.25)]
    tops = [1.35, 1.6]
    for (x, z), t in zip(heads, tops):
        _note_head(x, z, Bl)
        box((x + 0.2, 0, (z + t) / 2 + 0.03), (0.09, 0.11, t - z), Bl, 0.03)
    dx = heads[1][0] - heads[0][0]
    ang = math.atan2(tops[1] - tops[0], dx)
    box(((heads[0][0] + heads[1][0]) / 2 + 0.2, 0, (tops[0] + tops[1]) / 2 - 0.08), (dx / math.cos(ang) + 0.09, 0.12, 0.22),
        Bl, 0.04, rot=(0, -ang, 0))
    shine((heads[0][0] - 0.08, -0.14, heads[0][1] + 0.07), 1.0, rot=(0, R(-25), 0))
    shine((heads[1][0] - 0.08, -0.14, heads[1][1] + 0.07), 1.0, rot=(0, R(-25), 0))
    # corchea rosada con banderita, más adelante y a la derecha
    x0, z0 = 0.95, -0.35
    _note_head(x0, z0, Pk, 1.05)
    top = z0 + 1.35
    box((x0 + 0.21, -0.02, (z0 + top) / 2 + 0.03), (0.09, 0.11, top - z0), Pk, 0.03)
    tube([(x0 + 0.21, -0.02, top), (x0 + 0.45, -0.02, top - 0.25), (x0 + 0.55, -0.02, top - 0.55),
          (x0 + 0.42, -0.02, top - 0.82)], 0.07, Pk, radii=[1.0, 1.0, 0.8, 0.45])
    shine((x0 - 0.08, -0.16, z0 + 0.07), 1.0, rot=(0, R(-25), 0))
    cam(sc, (0, 0, 0.6), 2.6, height=0.8)
    return sc


# ------------------------------------------------------------------ piedra pintada
def _heart_image(n=256):
    img = bpy.data.images.new("heart7", n, n, alpha=True)
    px = [0.0] * (n * n * 4)
    red, light = (0.93, 0.13, 0.2), (1.0, 0.75, 0.78)
    for j in range(n):
        for i in range(n):
            # coordenadas -1.3..1.3, corazón implícito clásico
            x = (i / (n - 1) - 0.5) * 2.6
            y = (j / (n - 1) - 0.5) * 2.6 + 0.15
            f = (x * x + y * y - 1) ** 3 - x * x * y ** 3
            k = (j * n + i) * 4
            if f <= 0:
                c = red
                # brillito de pintura arriba a la izquierda
                if (x + 0.55) ** 2 + (y - 0.45) ** 2 < 0.035:
                    c = light
                px[k:k + 4] = [c[0], c[1], c[2], 1.0]
    img.pixels = px
    return img


def painted_rock():
    """Piedra gris redondeada con un corazón rojo pintado al frente."""
    sc = setup()
    m = bpy.data.materials.new("rock7")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.6
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sp = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sp.inputs[0])
    # coordenadas de la imagen: x y z del objeto (frente a la cámara)
    sx = nt.nodes.new("ShaderNodeMath")
    sx.operation = "MULTIPLY_ADD"
    sx.inputs[1].default_value, sx.inputs[2].default_value = 0.62, 0.5
    nt.links.new(sp.outputs["X"], sx.inputs[0])
    sz = nt.nodes.new("ShaderNodeMath")
    sz.operation = "MULTIPLY_ADD"
    sz.inputs[1].default_value, sz.inputs[2].default_value = 0.62, 0.5
    nt.links.new(sp.outputs["Z"], sz.inputs[0])
    cb = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(sx.outputs[0], cb.inputs[0])
    nt.links.new(sz.outputs[0], cb.inputs[1])
    tx = nt.nodes.new("ShaderNodeTexImage")
    tx.image = _heart_image()
    tx.extension = "CLIP"
    nt.links.new(cb.outputs[0], tx.inputs[0])
    front = nt.nodes.new("ShaderNodeMath")
    front.operation = "LESS_THAN"
    front.inputs[1].default_value = -0.2
    nt.links.new(sp.outputs["Y"], front.inputs[0])
    fac = nt.nodes.new("ShaderNodeMath")
    fac.operation = "MULTIPLY"
    nt.links.new(tx.outputs["Alpha"], fac.inputs[0])
    nt.links.new(front.outputs[0], fac.inputs[1])
    # gris de piedra con manchitas (ruido)
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 9.0
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = tuple(M.srgb2lin(v) for v in (140, 140, 152)) + (1,)
    ramp.color_ramp.elements[1].color = tuple(M.srgb2lin(v) for v in (185, 185, 195)) + (1,)
    nt.links.new(nz.outputs["Fac"], ramp.inputs[0])
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    sock = lambda col, nm, t: [x for x in col if x.name == nm and x.type == t][0]
    nt.links.new(fac.outputs[0], sock(mix.inputs, "Factor", "VALUE"))
    nt.links.new(ramp.outputs["Color"], sock(mix.inputs, "A", "RGBA"))
    nt.links.new(tx.outputs["Color"], sock(mix.inputs, "B", "RGBA"))
    nt.links.new(sock(mix.outputs, "Result", "RGBA"), b.inputs["Base Color"])
    # la pintura brilla un poco más que la piedra
    rg = nt.nodes.new("ShaderNodeMapRange")
    nt.links.new(fac.outputs[0], rg.inputs[0])
    rg.inputs[3].default_value, rg.inputs[4].default_value = 0.75, 0.3
    nt.links.new(rg.outputs[0], b.inputs["Roughness"])
    rock = sphere((0, 0, 0.62), (1, 1, 1), m, seg=96)
    random.seed(5)
    ph = [random.uniform(0, 6) for _ in range(4)]

    def f(v):
        k = 1 + 0.05 * math.sin(3 * v.x + ph[0]) * math.cos(2 * v.z + ph[1]) + 0.03 * math.sin(5 * v.y + ph[2])
        w = v * k
        w.z = max(w.z, -0.82)  # base chata para que se apoye
        return w
    deform(rock, f)
    rock.scale = (1.0, 0.72, 0.75)
    cam(sc, (0, 0, 0.6), 2.6, height=1.3)
    return sc


# ------------------------------------------------------------------ paleta de pintor
def paints():
    """Paleta de pintor de madera (con agujero para el pulgar) llena de manchas de colores y un pincel con la
    punta azul."""
    sc = setup()

    def build():
        Wd = mat("palette7", (225, 170, 105), 0.5)
        pts = []
        for k in range(48):
            a = k / 48 * 2 * math.pi
            r = 1.0
            # muesca para el pulgar abajo a la izquierda
            d = (a - R(215) + math.pi) % (2 * math.pi) - math.pi
            r -= 0.28 * math.exp(-(d / 0.28) ** 2)
            pts.append((1.25 * r * math.cos(a), 0.95 * r * math.sin(a)))
        ob = shape(pts, Wd, depth=0.05, bevel=0.03, loc=(0, 0, 0))
        spl = ob.data.splines.new("POLY")
        spl.points.add(23)
        for k, p in enumerate(spl.points):
            a = -k / 24 * 2 * math.pi
            p.co = (-0.62 + 0.16 * math.cos(a), -0.3 + 0.13 * math.sin(a), 0, 1)
        spl.use_cyclic_u = True
        cols = [(240, 40, 55), (255, 140, 30), (255, 215, 40), (70, 190, 80), (50, 120, 245), (165, 85, 225),
                (255, 255, 255)]
        spots = [(-0.55, 0.45), (-0.05, 0.62), (0.5, 0.55), (0.9, 0.15), (0.75, -0.38), (0.25, -0.62), (-0.2, 0.08)]
        for k, ((x, z), col) in enumerate(zip(spots, cols)):
            meta(_tag("paint"), mat(f"paint{k}7", col, 0.15),
                 [((x, -0.08, z), (0.2, 0.06, 0.17)), ((x + 0.12, -0.08, z - 0.06), (0.1, 0.05, 0.09)),
                  ((x - 0.1, -0.08, z + 0.07), (0.09, 0.05, 0.08))])
        # pincel cruzado
        Hd = mat("brushh7", (200, 60, 60), 0.35)
        tube([(1.25, -0.2, -0.95), (0.25, -0.2, -0.1)], 0.055, Hd, poly=True, radii=[0.8, 1.0])
        tube([(0.25, -0.2, -0.1), (0.07, -0.2, 0.05)], 0.065, mat("ferrule7", (200, 205, 215), 0.2, metal=0.6),
             poly=True)
        meta(_tag("bristle"), mat("bristle7", (50, 120, 245), 0.3),
             [((0.0, -0.2, 0.11), (0.09, 0.07, 0.13), (0, R(-50), 0)), ((-0.08, -0.2, 0.18), (0.05, 0.05, 0.07))])
    group(since(build), (0, 0, 0), (R(-25), 0, R(-8)))
    cam(sc, (0, 0, 0), 2.8, height=1.0)
    return sc


# ------------------------------------------------------------------ cohete
def rocket():
    """Cohete de juguete blanco con punta, aletas y franja rojas, ventanita celeste y fuego en la cola."""
    sc = setup()

    def build():
        Wt = mat("rocketw7", (250, 250, 255), 0.3)
        Rd = mat("rocketr7", (235, 45, 60), 0.3)
        body = sphere((0, 0, 1.0), (1, 1, 1), Wt, seg=64)
        deform(body, lambda v: Vector((v.x * (1 - 0.15 * v.z ** 2), v.y * (1 - 0.15 * v.z ** 2), v.z)))
        body.scale = (0.42, 0.42, 0.85)
        nose = sphere((0, 0, 1.0), (1, 1, 1), Rd, seg=64)
        deform(nose, lambda v: Vector((v.x * (1 - 0.15 * v.z ** 2) * 1.008, v.y * (1 - 0.15 * v.z ** 2) * 1.008,
                                       v.z if v.z > 0.55 else 0.55)))
        nose.scale = (0.42, 0.42, 0.85)
        torus((0, 0, 0.62), 0.39, 0.04, Rd)
        # ventanita
        sphere((0, -0.36, 1.12), (0.16, 0.08, 0.16), mat("rocketgl7", (120, 205, 255), 0.05), seg=32)
        torus((0, -0.38, 1.12), 0.17, 0.035, mat("rocketfr7", (200, 205, 215), 0.2, metal=0.5), rot=(R(80), 0, 0))
        shine((-0.05, -0.45, 1.17), 0.8, rot=(0, R(-30), 0))
        # aletas
        fin = rounded([(0.3, 0.55), (0.72, 0.1), (0.72, -0.2), (0.3, 0.08)], 0.06)
        for a in (-30, -150, 90):
            shape(fin, Rd, depth=0.03, bevel=0.03, loc=(0, 0, 0.18), rot=(R(90), 0, R(a)))
        # tobera y fuego
        cone((0, 0, 0.12), 0.18, 0.24, 0.16, mat("nozzle7", (120, 125, 140), 0.3, metal=0.4))
        # fuego pegado a la tobera: llama naranja con corazón amarillo
        meta(_tag("fire"), mat("fire7", (255, 95, 20), 0.3, emis=2.2),
             [((0, 0, -0.02), (0.2, 0.2, 0.14)), ((0, 0, -0.2), (0.15, 0.15, 0.2)), ((0, 0, -0.42), (0.07, 0.07, 0.14))])
        meta(_tag("firec"), mat("firec7", (255, 235, 120), 0.3, emis=3.5),
             [((0, -0.1, -0.04), (0.11, 0.06, 0.09)), ((0, -0.1, -0.16), (0.07, 0.05, 0.11))])
    group(since(build), (0, 0, 0), (0, R(30), 0))
    cam(sc, (0, 0, 0.6), 2.8, height=1.2)
    return sc


# ------------------------------------------------------------------ nube
def cloud():
    """Nube esponjosa blanca (sin cara, para no confundirla con Lula)."""
    sc = setup()
    Wt = mat("cloud7", (250, 252, 255), 0.85)
    # bolitas bien marcadas (silueta clásica de nube) sobre una base chata
    for (x, y, z, r) in [(0, 0.05, 0.95, 0.62), (-0.72, 0.0, 0.62, 0.46), (0.74, 0.0, 0.68, 0.5),
                         (-1.25, 0.0, 0.36, 0.3), (1.3, 0.0, 0.38, 0.32), (-0.35, -0.2, 0.42, 0.4),
                         (0.38, -0.2, 0.45, 0.4)]:
        sphere((x, y, z), (r, r * 0.85, r), Wt, seg=48)
    sphere((0, 0, 0.3), (1.35, 0.45, 0.28), Wt, seg=48)
    cam(sc, (0, 0, 0.5), 3.0, height=1.0)
    return sc


# ------------------------------------------------------------------ guirnalda
def garland():
    """Guirnalda de banderines triangulares de colores colgando de un cordón."""
    sc = setup()
    Cd = mat("cord7", (255, 250, 240), 0.6)
    x0, x1, zt, sag = -1.8, 1.8, 1.0, 0.45

    def zc(x):
        t = (x - x0) / (x1 - x0)
        return zt - sag * 4 * t * (1 - t)
    tube([(x, 0, zc(x)) for x in [x0 + k * (x1 - x0) / 12 for k in range(13)]], 0.02, Cd)
    for x in (x0, x1):
        sphere((x, 0, zt), (0.06, 0.06, 0.06), Cd)
    cols = [(240, 50, 60), (255, 150, 30), (255, 215, 40), (70, 190, 80), (50, 140, 245), (165, 85, 225),
            (250, 100, 170)]
    tri = rounded([(-0.2, 0.0), (0.2, 0.0), (0.0, -0.5)], 0.035)
    n = 9
    for k in range(n):
        x = x0 + (k + 0.5) * (x1 - x0) / n
        sl = (zc(x + 0.01) - zc(x - 0.01)) / 0.02
        shape(tri, mat(f"flag{k % 7}7", cols[k % 7], 0.5), depth=0.02, bevel=0.02, loc=(x, -0.01, zc(x) + 0.01),
              rot=(R(90), -math.atan(sl) * 0.6, 0))
        sphere((x, -0.06, zc(x) - 0.17), (0.045, 0.01, 0.045), mat("flagdot7", (255, 255, 255), 0.5), seg=16)
    cam(sc, (0, 0, 0.6), 3.8, height=1.0)
    return sc


# ------------------------------------------------------------------ regalo
def gift():
    """Caja de regalo rosada con lunares blancos, cinta dorada cruzada y un moño grande arriba."""
    sc = setup()
    Bx = mat("giftbox7", (240, 70, 120), 0.35)
    Rb = mat("ribbon7", (255, 205, 40), 0.25)
    Dt = mat("giftdot7", (255, 255, 255), 0.4)
    S, H = 1.2, 0.95
    box((0, 0, H / 2), (S, S, H), Bx, 0.05)
    box((0, 0, H + 0.1), (S + 0.1, S + 0.1, 0.22), Bx, 0.05)  # tapa
    for (sx, sy) in [(0.2, S + 0.03), (S + 0.03, 0.2)]:
        box((0, 0, H / 2), (sx, sy, H), Rb, 0.02)
    for (sx, sy) in [(0.21, S + 0.13), (S + 0.13, 0.21)]:
        box((0, 0, H + 0.1), (sx, sy, 0.23), Rb, 0.02)
    # lunares en el frente y en el costado
    for (x, z) in [(-0.38, 0.25), (-0.38, 0.7), (0.38, 0.25), (0.38, 0.7)]:
        sphere((x, -S / 2 - 0.005, z), (0.075, 0.02, 0.075), Dt, seg=24)
        sphere((S / 2 + 0.005, x, z), (0.02, 0.075, 0.075), Dt, seg=24)
    for (x, y) in [(-0.38, -0.38), (0.38, -0.38), (-0.38, 0.38), (0.38, 0.38)]:
        sphere((x, y, H + 0.215), (0.075, 0.075, 0.02), Dt, seg=24)
    # moño: dos lazos, nudo y dos colitas
    zt = H + 0.22
    for sx in (-1, 1):
        o = torus((sx * 0.26, -0.02, zt + 0.2), 0.22, 0.07, Rb, rot=(R(90), R(sx * 35), 0))
        o.scale = (1.0, 0.75, 1.0)
    sphere((0, -0.02, zt + 0.1), (0.13, 0.12, 0.11), Rb)
    for sx in (-1, 1):
        box((sx * 0.17, -0.25, zt + 0.0), (0.16, 0.36, 0.03), Rb, 0.01, rot=(R(10), 0, R(sx * 25)))
    cam(sc, (0, 0, 0.7), 2.6, height=2.2)
    return sc


# ------------------------------------------------------------------ uvas
def grapes():
    """Racimo de uvas moradas con rabito marrón, zarcillo y una hoja verde."""
    sc = setup()
    Gp = mat("grapes7", (125, 50, 170), 0.15)
    Gd = mat("grapesd7", (100, 40, 145), 0.15)
    rows = [5, 5, 4, 4, 3, 2, 1]
    random.seed(9)
    r = 0.17
    for i, n in enumerate(rows):
        z = 1.25 - i * 0.24
        for j in range(n):
            x = (j - (n - 1) / 2) * 0.3 + random.uniform(-0.02, 0.02)
            for y, m in ((0.12, Gd), (-0.1, Gp)):
                if y > 0 and n == 1:
                    continue
                xx = x + (0.15 if y > 0 else 0)
                if y > 0 and abs(xx) > (n - 1) / 2 * 0.3:
                    continue
                sphere((xx, y, z + random.uniform(-0.02, 0.02)), (r, r, r * 1.08), m, seg=32)
            shine((x - 0.06, -0.25, z + 0.07), 0.7, rot=(0, R(-30), 0))
    Br = mat("gstem7", (120, 80, 45), 0.7)
    tube([(0.0, 0.0, 1.35), (0.02, 0.0, 1.6), (0.12, 0.0, 1.78)], 0.045, Br)
    tube([(0.05, 0.0, 1.6), (0.3, -0.02, 1.72), (0.4, -0.02, 1.62), (0.33, -0.02, 1.55), (0.3, -0.02, 1.62)], 0.015,
         mat("tendril7", (110, 185, 70), 0.5))
    one_leaf((70, 180, 70), (-0.1, 0.02, 1.55), (0, R(-60), 0), 0.75, name="gleaf7")
    cam(sc, (0, 0, 0.9), 2.6, height=1.2)
    return sc


# ------------------------------------------------------------------ globo azul
def balloon_blue():
    """Globo azul (como el rojo de objetos4.py) para «decoro con cosas azules»."""
    sc = setup()
    Bl = mat("balloonb7", (40, 120, 240), 0.12)
    b = sphere((0, 0, 1.25), (1, 1, 1), Bl, seg=64)
    deform(b, lambda v: Vector((v.x * (0.88 + 0.12 * v.z), v.y * (0.88 + 0.12 * v.z), v.z)))
    b.scale = (0.52, 0.5, 0.62)
    cone((0, 0, 0.6), 0.07, 0.02, 0.1, Bl)
    shine((-0.2, -0.47, 1.48), 1.3, rot=(0, R(-35), 0))
    tube([(0, 0, 0.56), (0.08, 0, 0.35), (-0.06, 0, 0.1), (0.05, 0, -0.15), (-0.02, 0, -0.4)], 0.012,
         mat("string", (250, 250, 250), 0.6))
    cam(sc, (0, 0, 0.65), 2.1, height=1.2)
    return sc


OBJS = dict(cake=cake, cake_out=cake_out, cake_wet=cake_wet, fruit_cake=fruit_cake, list=list_, keyboard=keyboard,
            music_notes=music_notes, painted_rock=painted_rock, paints=paints, rocket=rocket, cloud=cloud,
            garland=garland, gift=gift, grapes=grapes, balloon_blue=balloon_blue)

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
