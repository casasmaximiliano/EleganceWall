"""Pista de carrera como escenario 3D del mundo (tema «pista» de vistas.py).

Reemplaza a las dos capas planas de carrera.py: acá la pista es un lugar de verdad, con profundidad, que se puede
mirar de costado, desde la largada, desde la meta y de cerca. Mismo estilo que carrera.py: tierra con líneas blancas,
cerca blanca, banderines, flores, arbustos, hongos, árboles redondos y lomas.

Medidas (unidades del mundo = metros; Bombolín mide 1,78):
  - La pista corre a lo largo del eje X. Largada en x = LARGADA_X (-24) y meta en x = META_X (+24): 48 m de carrera.
    La tierra sigue de -44 a +44 para que nunca se vea dónde termina.
  - 5 carriles de CARRIL_W = 1,8 m de ancho. Carril 1 es el más cercano a la cámara de costado (y = -3,6) y
    carril 5 el más lejano (y = +3,6). Líneas blancas en y = ±0,9, ±2,7 y ±4,5.
  - La largada y la meta están MODELADAS con postes FUERA de los carriles (|y| >= 5,4): nadie los atraviesa.
    El cartel a cuadros de la meta pasa por arriba, a 3,9 m (más alto que cualquiera, también los que vuelan).
Se usa desde vistas.py (pista_build); no renderiza nada solo.
"""
import math
import random

import bpy

import escenarios as S
from escenarios import mat, sph, cyl, cube, cone, rod, flat, tree, big_flower

LARGADA_X, META_X = -24.0, 24.0
CARRIL_W = 1.8
N_CARRILES = 5
CARRILES_Y = [round(-CARRIL_W * (N_CARRILES - 1) / 2 + k * CARRIL_W, 3) for k in range(N_CARRILES)]  # -3,6 … 3,6
BORDE_Y = CARRIL_W * N_CARRILES / 2  # 4,5
TRACK_X = (-44.0, 44.0)
CERCA_Y = 7.0  # cerca blanca del lado de atrás (el de la cámara de costado no lleva: taparía los pies)
POSTE_META_Y = 5.7
POSTE_LARGADA_Y = 5.4
LANE_COLS = [(255, 95, 110), (255, 200, 60), (110, 200, 110), (100, 170, 255), (190, 130, 255)]


_HECHOS = set()


def compactar():
    """Junta en una sola malla todos los objetos de malla creados desde la última vez (con sus modificadores ya
    aplicados). Blender se vuelve cada vez más lento al agregar objetos cuando hay miles: así quedan pocos."""
    nuevos = [o for o in bpy.data.objects if o.type == "MESH" and o.name not in _HECHOS]
    if len(nuevos) > 1:
        for o in bpy.context.view_layer.objects:
            o.select_set(False)
        for o in nuevos:
            o.select_set(True)
        bpy.context.view_layer.objects.active = nuevos[0]
        bpy.ops.object.convert(target="MESH")
        bpy.ops.object.join()
    for o in bpy.data.objects:
        _HECHOS.add(o.name)


def checker_mat(name, c1, c2, size):
    """Material a cuadros (cuadros de `size` metros, en coordenadas del mundo: no se estiran con la escala)."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.55
    tc = nt.nodes.new("ShaderNodeNewGeometry")
    ck = nt.nodes.new("ShaderNodeTexChecker")
    ck.inputs["Scale"].default_value = 1.0 / size  # el checker de Blender cambia de color cada 1/scale
    ck.inputs["Color1"].default_value = tuple(S.srgb2lin(x) for x in c1) + (1,)
    ck.inputs["Color2"].default_value = tuple(S.srgb2lin(x) for x in c2) + (1,)
    nt.links.new(tc.outputs["Position"], ck.inputs["Vector"])
    nt.links.new(ck.outputs["Color"], b.inputs["Base Color"])
    return m


def plane(loc, sx, sy, m):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc)
    o = bpy.context.object
    o.scale = (sx, sy, 1)
    o.data.materials.append(m)
    return o


def flower_bunch(x, y, n, seed, spread=(0.8, 0.4)):
    cols = [(255, 120, 160), (255, 220, 70), (255, 255, 255), (185, 140, 255), (255, 150, 60), (120, 190, 255)]
    rr = random.Random(seed)
    for _ in range(n):
        big_flower(x + rr.uniform(-spread[0], spread[0]), y + rr.uniform(-spread[1], spread[1]), rr.uniform(0.35, 0.6),
                   cols[rr.randint(0, 5)], lambda c: c, rr)


def bush(x, y, r, seed, face=-1):
    """Arbusto con bolitas (face = -1: las bolitas miran a -y, hacia la cámara de costado; +1: hacia +y)."""
    rnd = random.Random(seed)
    sph((x, y, 0.3), (r, 0.85 * r, 0.65 * r), mat("bush", (95, 195, 70), 0.85))
    sph((x + 0.5 * r, y + face * 0.2, 0.25), (0.6 * r, 0.55 * r, 0.5 * r), mat("bush2", (115, 205, 75), 0.85))
    for k in range(8):
        a = rnd.uniform(0.3, math.pi - 0.3)
        b = rnd.uniform(-1.0, 1.0)
        sph((x + math.cos(a) * r * 0.8, y + face * 0.6 * r * math.cos(b * 0.6), 0.3 + math.sin(a) * 0.5 * r), (0.09,) * 3,
            mat("berry" + str(k % 2), [(255, 255, 255), (255, 130, 170)][k % 2], 0.4), seg=12)


def mushroom(x, y, s):
    cyl((x, y, 0.25 * s), 0.12 * s, 0.5 * s, mat("mstem", (255, 245, 225), 0.6))
    sph((x, y, 0.5 * s), (0.42 * s, 0.42 * s, 0.3 * s), mat("mcap", (240, 70, 70), 0.45))
    for k in range(7):
        a = k * 2 * math.pi / 7 + 0.4
        sph((x + 0.27 * s * math.cos(a), y + 0.27 * s * math.sin(a), 0.64 * s), (0.07 * s, 0.07 * s, 0.04 * s),
            mat("mdot", (255, 255, 255), 0.5), seg=10)
    sph((x, y, 0.79 * s), (0.08 * s, 0.08 * s, 0.05 * s), mat("mdot", (255, 255, 255), 0.5), seg=10)


def fence(y, x0, x1, step=1.6):
    W = mat("fence", (255, 250, 240), 0.6)
    n = int((x1 - x0) / step)
    for k in range(n + 1):
        x = x0 + k * step
        cube((x, y, 0.55), (0.1, 0.1, 0.55), W, 0.04)
        o = cone((x, y, 1.18), 0.16, 0.0, 0.2, W)
        o.rotation_euler = (0, 0, math.pi / 4)
    for z in (0.4, 0.85):
        rod((x0, y - 0.11, z), (x0 + n * step, y - 0.11, z), 0.06, mat("fencebar", (250, 240, 225), 0.6), v=12)


def garland(p0, p1, z0, sag, cols, n, size=0.42):
    """Guirnalda de banderines entre dos puntos (cada banderín girado 35°: se ve de costado y desde las puntas)."""
    (x0, y0), (x1, y1) = p0, p1
    S_ = mat("string", (250, 250, 250), 0.6)
    pts = []
    for k in range(9):
        t = k / 8
        pts.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, z0 - sag * 4 * t * (1 - t)))
    for a, b in zip(pts, pts[1:]):
        rod(a, b, 0.02, S_, v=6)
    ang = math.atan2(y1 - y0, x1 - x0)
    for k in range(n):
        t = (k + 0.5) / n
        x, y, z = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, z0 - sag * 4 * t * (1 - t)
        f = flat([(-size / 2, 0), (size / 2, 0), (0, -size * 1.15)], mat(f"pen{k % len(cols)}", cols[k % len(cols)], 0.7),
                 (0, 0, 0), 0.03)
        f.location = (x, y, z - 0.02)
        f.rotation_euler = (0, 0, ang + (0.6 if k % 2 else -0.6))


def pole(x, y, h=3.2, cap=(255, 205, 60)):
    cyl((x, y, h / 2), 0.07, h, mat("pole", (250, 250, 255), 0.4))
    sph((x, y, h + 0.05), (0.14,) * 3, mat(f"polecap{cap}", cap, 0.3))


def flag(x, y, z, col, w=0.9, h=0.6, toward=-1):
    """Banderita rectangular en la punta de un poste (flameando hacia ±x)."""
    pts = [(0, 0), (toward * w, -0.08), (toward * w * 0.95, -h * 0.55), (toward * w, -h), (0, -h + 0.05)]
    f = flat(pts, col if not isinstance(col, tuple) else mat(f"flag{col}", col, 0.6), (x, y, z), 0.03)
    f.rotation_euler = (0, 0, 0.35)
    return f


def clouds_at(spots, seed):
    rnd = random.Random(seed)
    mb = bpy.data.metaballs.new("clouds")
    mb.resolution = 0.3
    mb.render_resolution = 0.2
    ob = bpy.data.objects.new("clouds", mb)
    bpy.context.scene.collection.objects.link(ob)
    for (cx, cy, cz, sc) in spots:
        for _ in range(5):
            e = mb.elements.new()
            e.co = (cx + rnd.uniform(-2.5, 2.5) * sc, cy + rnd.uniform(-1.0, 1.0) * sc, cz + rnd.uniform(-0.5, 0.8) * sc)
            e.radius = rnd.uniform(1.4, 2.2) * sc
    ob.data.materials.append(mat("cloud", (255, 255, 255), 0.9, emis=0.4))
    ob.visible_shadow = False


def meta_arch():
    """Arco de llegada: dos postes a rayas fuera de la pista, cartel a cuadros arriba, banderas a cuadros, globos
    y la línea a cuadros pintada en el piso."""
    CK = checker_mat("checker", (255, 255, 255), (45, 45, 60), 0.3)
    R, Wt = mat("archred", (235, 60, 70), 0.45), mat("archwhite", (255, 255, 255), 0.45)
    top = 4.9
    for s in (-1, 1):
        y = s * POSTE_META_Y
        cyl((META_X, y, 0.12), 0.42, 0.24, mat("archbase", (255, 205, 60), 0.4), v=32)
        for k in range(8):  # poste a rayas rojas y blancas
            cyl((META_X, y, 0.24 + (k + 0.5) * (top - 0.24) / 8), 0.18, (top - 0.24) / 8 + 0.002, R if k % 2 == 0 else Wt, v=24)
        sph((META_X, y, top + 0.05), (0.26,) * 3, mat("archcap", (255, 205, 60), 0.3))
        S.balloons(META_X, y - s * 0.1, top + 0.8, [(255, 90, 120), (110, 190, 255), (255, 215, 70)], 3 + s)
    # cartel a cuadros, apoyado entre los postes (abajo a 3,9 m)
    o = cube((META_X, 0, 4.3), (0.12, POSTE_META_Y - 0.15, 0.4), CK, 0.04)
    rod((META_X, -POSTE_META_Y, 4.75), (META_X, POSTE_META_Y, 4.75), 0.07, mat("archcap", (255, 205, 60), 0.3))
    rod((META_X, -POSTE_META_Y, 3.85), (META_X, POSTE_META_Y, 3.85), 0.07, mat("archcap", (255, 205, 60), 0.3))
    # estrella dorada en el medio del cartel, de los dos lados
    for s in (-1, 1):
        st = S.star((0, 0, 0), 0.55, mat("archstar", (255, 210, 60), 0.35, emis=0.3), 0.08)
        st.location = (META_X + s * 0.16, 0, 4.3)
        st.rotation_euler = (0, 0, math.pi / 2)
    # línea de llegada a cuadros en el piso
    plane((META_X, 0, 0.025), 0.9, 2 * BORDE_Y, CK)
    # banderas a cuadros en dos postecitos al costado (fuera de la pista)
    for s in (-1, 1):
        y = s * (POSTE_META_Y + 1.0)
        pole(META_X + 1.2, y, 2.6, cap=(255, 255, 255))
        flag(META_X + 1.2, y, 2.55, CK, w=1.0, h=0.7, toward=-1)


def largada():
    """Línea de largada blanca, marcas de color de cada carril y dos postes con banderas verdes al costado."""
    plane((LARGADA_X, 0, 0.022), 0.3, 2 * BORDE_Y, mat("line", (255, 255, 255), 0.6))
    for k, y in enumerate(CARRILES_Y):  # círculo de color de cada carril, justo detrás de la línea
        o = cyl((LARGADA_X - 1.0, y, 0.02), 0.32, 0.02, mat(f"lanemark{k}", LANE_COLS[k], 0.5), v=32)
        cyl((LARGADA_X - 1.0, y, 0.025), 0.2, 0.02, mat("lanemarkc", (255, 255, 255), 0.5), v=32)
    G = mat("startgreen", (90, 200, 110), 0.5)
    for s in (-1, 1):
        y = s * POSTE_LARGADA_Y
        cyl((LARGADA_X, y, 0.1), 0.3, 0.2, mat("archbase", (255, 205, 60), 0.4), v=32)
        pole(LARGADA_X, y, 3.0, cap=(255, 205, 60))
        flag(LARGADA_X, y, 2.95, G, w=1.0, h=0.65, toward=1)
    # guirnalda de banderines entre los dos postes de la largada (bien arriba: no la toca nadie)
    garland((LARGADA_X, -POSTE_LARGADA_Y), (LARGADA_X, POSTE_LARGADA_Y), 3.0, 0.5,
            [(255, 90, 120), (255, 210, 70), (110, 190, 255), (130, 215, 120), (190, 140, 255)], 14)


def pista_build():
    import time
    t0 = time.time()

    def marca(q):
        compactar()
        print(f'pista: {q} {time.time() - t0:.0f} s, {len(bpy.data.objects)} objetos', flush=True)
    rnd = random.Random(3)
    # piso de pasto grande y plano (los pies del motor van a z = 0)
    cyl((0, 0, -0.25), 180, 0.5, mat("grass", (165, 225, 85), 0.9), v=96)
    # tierra de la pista con líneas blancas y bordes un poco más oscuros
    plane((0, 0, 0.01), TRACK_X[1] - TRACK_X[0], 2 * BORDE_Y + 0.5, mat("track", (236, 190, 125), 0.95))
    for s in (-1, 1):
        plane((0, s * (BORDE_Y + 0.4), 0.008), TRACK_X[1] - TRACK_X[0], 0.3, mat("trackedge", (215, 165, 105), 0.95))
    for y in [-BORDE_Y, -BORDE_Y + CARRIL_W, -BORDE_Y + 2 * CARRIL_W, BORDE_Y - 2 * CARRIL_W, BORDE_Y - CARRIL_W, BORDE_Y]:
        plane((0, y, 0.02), TRACK_X[1] - TRACK_X[0], 0.12, mat("line", (255, 255, 255), 0.6))
    # puntas redondeadas de la tierra (la pista no termina en un corte recto)
    for s in (-1, 1):
        o = cyl((s * TRACK_X[1], 0, 0.01), BORDE_Y + 0.55, 0.02, mat("track", (236, 190, 125), 0.95), v=48)
    # piedritas sobre la tierra (dan sensación de velocidad al pasar)
    for k in range(50):
        x, y = rnd.uniform(*TRACK_X), rnd.uniform(-BORDE_Y + 0.2, BORDE_Y - 0.2)
        if min(abs(y - c) for c in (-2.7, -0.9, 0.9, 2.7)) < 0.15:
            continue
        sph((x, y, 0.02), (0.09, 0.07, 0.03), mat("pebble", (205, 160, 105), 0.9), seg=10)
    compactar()
    marca('largada()')
    largada()
    meta_arch()
    marca('# cerca blanca del l')
    # cerca blanca del lado de atrás, mástiles con guirnaldas de banderines a lo largo
    fence(CERCA_Y, TRACK_X[0], TRACK_X[1])
    PC = [(255, 90, 120), (255, 210, 70), (110, 190, 255), (130, 215, 120), (190, 140, 255)]
    xs = [-40 + 8 * k for k in range(11)]
    for x in xs:
        pole(x, CERCA_Y + 0.6)
    for a, b in zip(xs, xs[1:]):
        garland((a, CERCA_Y + 0.6), (b, CERCA_Y + 0.6), 3.05, 0.6, PC, 10)
        compactar()
    # del lado de la cámara de costado: solo mástiles lejos del centro y flores bajas (no tapan a nadie)
    for x in (-36, -30, 30, 36):
        pole(x, -BORDE_Y - 1.6, 2.6)
    marca('# flores, hongos y a')
    # flores, hongos y arbustos detrás de la cerca
    for k in range(17):
        x = -42 + 5.2 * k + rnd.uniform(-0.8, 0.8)
        flower_bunch(x, CERCA_Y + 1.3 + 0.4 * (k % 2), 6, k + 1)
        compactar()
    for k in range(11):
        bush(-41 + 8 * k + rnd.uniform(-1, 1), CERCA_Y + 2.8, rnd.uniform(0.85, 1.1), k + 7)
    for k in range(10):
        mushroom(-37 + 8 * k + rnd.uniform(-1, 1), CERCA_Y + 1.9, rnd.uniform(0.6, 0.9))
    marca('# flores, hongos y a')
    # flores, hongos y arbustos del lado de adelante (lejos de la pista, para las vistas de las puntas)
    # (nada entre x = -8 y x = 14: ahí quedarían cortados abajo en las vistas general y lateral_cerca)
    def libre_adelante(x):
        return not (-8.0 < x < 14.0)
    for k in range(15):
        x = -42 + 6 * k + rnd.uniform(-0.8, 0.8)
        if libre_adelante(x):
            flower_bunch(x, -BORDE_Y - 2.6 - 0.4 * (k % 2), 5, 50 + k)
            compactar()
    for k in range(10):
        x = -40 + 8.5 * k + rnd.uniform(-1, 1)
        if libre_adelante(x):
            bush(x, -BORDE_Y - 4.4, rnd.uniform(0.8, 1.0), 70 + k, face=1)
    for k in range(6):
        x = -33 + 12 * k + rnd.uniform(-1, 1)
        if libre_adelante(x):
            mushroom(x, -BORDE_Y - 3.4, rnd.uniform(0.6, 0.8))
    marca('# árboles redondos d')
    # árboles redondos detrás (dos filas) y del lado de adelante (para las vistas de las puntas y de costado)
    cols = [(70, 190, 75), (95, 200, 70), (60, 175, 90), (110, 205, 80), (80, 195, 85)]
    for k in range(17):
        x = -44 + 5.5 * k + rnd.uniform(-1, 1)
        compactar()
        tree(x, 12.5 + (k % 3) * 1.0, 1.0 + 0.25 * ((k * 7) % 3), col=cols[k % 5], fruit=(255, 80, 80) if k % 3 == 0 else None)
    for k in range(12):
        tree(-42 + 7.6 * k + rnd.uniform(-1, 1), 19.0 + (k % 2) * 1.5, 1.3 + 0.2 * (k % 3), col=cols[(k + 2) % 5])
    for k in range(14):
        x = -44 + 6.8 * k + rnd.uniform(-1, 1)
        compactar()
        if abs(x) < 24:  # del lado de adelante, solo cerca de las puntas: si no, tapan la cámara de «seguimiento»
            continue
        tree(x, -15.5 - (k % 3) * 1.2, 1.1 + 0.2 * (k % 3), col=cols[(k + 1) % 5], fruit=(255, 80, 80) if k % 4 == 1 else None)
    marca('# cierre de las punt')
    # cierre de las puntas: árboles y arbustos más allá de donde termina la tierra
    for s in (-1, 1):
        for k, y in enumerate([-12, -8.5, -5, -1.5, 2, 5.5, 9, 12.5]):
            tree(s * (49 + (k % 2) * 1.5), y, 1.2 + 0.2 * (k % 3), col=cols[k % 5], fruit=(255, 80, 80) if k % 3 == 0 else None)
        for k, y in enumerate([-10, -6.5, -3, 0.5, 4, 7.5, 11]):
            bush(s * 46.5, y, 1.0, 90 + k + (10 if s > 0 else 0), face=-s)
    marca('# lomas en capas')
    # lomas en capas alrededor (más azuladas las de lejos)
    for (x, y, sx, sy, sz, c) in [(-30, 40, 22, 8, 7, (125, 210, 115)), (10, 44, 26, 8, 8, (100, 190, 95)),
                                  (42, 38, 20, 8, 6, (115, 200, 105)), (-10, 60, 30, 8, 11, (150, 205, 170)),
                                  (35, 62, 28, 8, 12, (140, 195, 175)), (-45, 58, 22, 8, 10, (150, 205, 170)),
                                  (70, 0, 8, 26, 9, (125, 210, 115)), (-70, 0, 8, 26, 9, (115, 200, 105)),
                                  (90, 20, 8, 30, 13, (150, 205, 170)), (-90, 20, 8, 30, 13, (140, 195, 175)),
                                  (0, -95, 30, 8, 8, (125, 210, 115)), (-40, -92, 22, 8, 7, (100, 190, 95)),
                                  (40, -94, 24, 8, 8, (115, 200, 105))]:
        sph((x, y, -1), (sx, sy, sz), mat("hill" + str(c), c, 0.9), seg=48)
    for k, (x, y) in enumerate([(-36, 33), (-22, 35), (-4, 37), (14, 36), (30, 34), (62, -8), (63, 10), (-62, -6), (-63, 9)]):
        tree(x, y, 0.8, col=[(70, 175, 95), (90, 190, 85)][k % 2])
    marca('# nubes (detrás')
    # nubes (detrás de la pista y sobre las dos puntas)
    clouds_at([(-24, 45, 10, 1.0), (-4, 50, 11, 1.1), (16, 46, 9.5, 1.0), (34, 52, 11, 1.0),
               (75, -10, 10, 1.0), (78, 12, 11, 1.1), (-75, -8, 10, 1.0), (-78, 14, 11, 1.1),
               (-20, -105, 10, 1.0), (15, -108, 11, 1.0)], 5)
    sph((30, 80, 18), (2.6, 2.6, 2.6), mat("sunball", (255, 225, 90), 0.5, emis=3))
    marca("listo")
