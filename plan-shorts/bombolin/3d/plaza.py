"""La plaza de juegos (26/12): tobogán, dos hamacas, subibaja y arenero, sobre piso blando de colores, con árboles, cerca,
bancos, faroles, casitas y globos. Las medidas de los juegos salen de episodios/juegos.py. Las hamacas y la tabla del subibaja
no están acá: se mueven, las dibuja el motor (objetos31.py)."""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "episodios"))
import juegos as J  # noqa: E402
import escenarios as S  # noqa: E402
from escenarios import mat, torus  # noqa: E402
import valle as V  # noqa: E402
from valle import cone, cyl, rod, sph  # noqa: E402

ROJO, AMAR, AZUL, VERDE, VIOL, NAR = (240, 74, 88), (255, 206, 64), (66, 150, 245), (76, 200, 120), (164, 116, 236), (255, 146, 60)
P = lambda n, c, r=0.32: mat("pl" + n, c, r)  # plástico brillante  # noqa: E731


def caja(loc, sc, m, bev=0.05, rot=(0, 0, 0)):
    o = S.cube(loc, sc, m, bev)
    o.rotation_euler = rot
    return o


def malla(vs, fs, m, grosor=0.0, suave=True):
    me = bpy.data.meshes.new("malla")
    me.from_pydata([tuple(map(float, v)) for v in vs], [], fs)
    me.update()
    o = bpy.data.objects.new("malla", me)
    bpy.context.scene.collection.objects.link(o)
    me.materials.append(m)
    for f in me.polygons:
        f.use_smooth = suave
    if grosor:
        so = o.modifiers.new("s", "SOLIDIFY")
        so.thickness, so.offset = grosor, -1
    return o


def pasto():
    PA = mat("grass", (150, 220, 96), 0.9)
    nt = PA.node_tree
    no = nt.nodes.new("ShaderNodeTexNoise")
    no.inputs["Scale"].default_value = 0.5
    tc = nt.nodes.new("ShaderNodeNewGeometry")
    nt.links.new(tc.outputs["Position"], no.inputs["Vector"])
    ra = nt.nodes.new("ShaderNodeValToRGB")
    ra.color_ramp.elements[0].position, ra.color_ramp.elements[1].position = 0.38, 0.62
    ra.color_ramp.elements[0].color = (*[S.srgb2lin(v) for v in (124, 206, 88)], 1)
    ra.color_ramp.elements[1].color = (*[S.srgb2lin(v) for v in (166, 230, 108)], 1)
    nt.links.new(no.outputs["Fac"], ra.inputs["Fac"])
    nt.links.new(ra.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    g = S.ground(PA, bumps=0.06)
    cyl((0, 0, -0.42), 160, 0.5, PA, v=96)
    return g


def mancha(x, y, rx, ry, col, z=0.05, sem=0):
    """Piso blando de goma: mancha redondeada de color."""
    n = 96
    vs = [(x, y, z)]
    for i in range(n):
        a = 2 * math.pi * i / n
        w = 1 + 0.05 * math.sin(3 * a + sem) + 0.04 * math.sin(5 * a + 2 * sem)
        vs.append((x + rx * w * math.cos(a), y + ry * w * math.sin(a), z))
    return malla(vs, [(0, i + 1, (i + 1) % n + 1) for i in range(n)], mat(f"goma{col}", col, 0.9), 0.05, False)


def tobogan():
    n, m = 60, 12
    vs, fs = [], []
    tot = J.TOB_LARGO + J.TOB_FIN
    for i in range(n + 1):
        d = tot * i / n
        for j in range(m + 1):  # canaleta en U
            u = -1 + 2 * j / m
            x, y = J.tob_pt(d, u * J.TOB_ANCHO)
            vs.append((x, y, J.tob_perfil(d) + 0.02 + 0.30 * abs(u) ** 5))
    for i in range(n):
        for j in range(m):
            a = i * (m + 1) + j
            fs.append((a, a + 1, a + m + 2, a + m + 1))
    malla(vs, fs, P("amar", AMAR, 0.22), 0.07)
    for lado in (-1, 1):  # borde redondeado
        pts = [Vector((*J.tob_pt(tot * i / n, lado * J.TOB_ANCHO), J.tob_perfil(tot * i / n) + 0.34)) for i in range(n + 1)]
        for a, b in zip(pts, pts[1:]):
            rod(a, b, 0.075, P("rojo", ROJO), v=14)
        for q in (pts[0], pts[-1]):
            sph(q, (0.095,) * 3, P("rojo", ROJO), seg=20)
    ang = math.atan2(J.TOB_DIR[1], J.TOB_DIR[0])
    c = J.tob_pt(-J.TOB_PLAT / 2)
    caja((*c, J.TOB_Z - 0.07), (J.TOB_PLAT / 2 + 0.05, J.TOB_ANCHO + 0.1, 0.08), P("azul", AZUL), 0.05, (0, 0, ang))
    ZT = J.TOB_Z + 2.25
    for d in (0.0, -J.TOB_PLAT):
        for l_ in (-1, 1):
            x, y = J.tob_pt(d, l_ * (J.TOB_ANCHO + 0.08))
            cyl((x, y, ZT / 2), 0.085, ZT, P("azul", AZUL), v=24)
    for l_ in (-1, 1):  # barandas de la torre
        a, b = J.tob_pt(0, l_ * (J.TOB_ANCHO + 0.08)), J.tob_pt(-J.TOB_PLAT, l_ * (J.TOB_ANCHO + 0.08))
        for z in (0.35, 0.72):
            rod((*a, J.TOB_Z + z), (*b, J.TOB_Z + z), 0.05, P("nar", NAR), v=14)
    # techito a dos aguas redondeado
    for l_ in (-1, 1):
        q = J.tob_pt(-J.TOB_PLAT / 2, l_ * 0.5)
        o = caja((*q, ZT + 0.26), (J.TOB_PLAT / 2 + 0.28, 0.66, 0.06), P("rojo", ROJO), 0.05)
        o.rotation_euler = (-l_ * 0.55, 0, ang)
        o.rotation_mode = "XYZ"
    sph((*c, ZT + 0.62), (0.13,) * 3, P("amar", AMAR), seg=24)
    # escalera
    z0 = J.TOB_Z
    for l_ in (-1, 1):
        a, b = J.tob_pt(-J.TOB_PLAT - 0.62, l_ * 0.55), J.tob_pt(-J.TOB_PLAT - 0.02, l_ * 0.55)
        rod((*a, 0.0), (*b, z0 + 0.02), 0.06, P("rojo", ROJO), v=16)
    for k in range(6):
        t = (k + 0.6) / 6
        d = -J.TOB_PLAT - 0.62 + 0.6 * t
        rod((*J.tob_pt(d, -0.55), z0 * t), (*J.tob_pt(d, 0.55), z0 * t), 0.05, P("amar", AMAR), v=14)
    for l_ in (-1, 1):  # patitas del final
        x, y = J.tob_pt(tot - 0.35, l_ * 0.5)
        cyl((x, y, 0.13), 0.06, 0.3, P("azul", AZUL), v=18)


def hamacas():
    x0, x1 = J.HAM_X[0] - 1.35, J.HAM_X[1] + 1.35
    rod((x0 - 0.12, J.HAM_Y, J.HAM_Z), (x1 + 0.12, J.HAM_Y, J.HAM_Z), 0.1, P("viol", VIOL), v=28)
    for x in (x0, x1):
        for s in (-1, 1):
            rod((x, J.HAM_Y, J.HAM_Z), (x, J.HAM_Y + s * 1.15, 0.0), 0.085, P("verde", VERDE), v=24)
            sph((x, J.HAM_Y + s * 1.15, 0.04), (0.14, 0.14, 0.09), P("nar", NAR), seg=20)
        rod((x, J.HAM_Y - 0.72, 1.15), (x, J.HAM_Y + 0.72, 1.15), 0.06, P("amar", AMAR), v=18)
        sph((x, J.HAM_Y, J.HAM_Z), (0.17,) * 3, P("nar", NAR), seg=24)
    for x in J.HAM_X:
        for s in (-0.62, 0.62):
            torus((x + s, J.HAM_Y, J.HAM_Z), 0.12, 0.028, P("gris", (230, 232, 240)), rot=(0, math.pi / 2, 0))


def base_subibaja():
    x, y = J.SUB_C
    cone((x, y, 0.3), 0.42, 0.2, 0.62, P("azul", AZUL), v=40)
    rod((x, y - 0.36, J.SUB_Z - 0.04), (x, y + 0.36, J.SUB_Z - 0.04), 0.09, P("amar", AMAR), v=24)
    for s in (-1, 1):
        o = torus((x + s * J.SUB_L, y, 0.02), 0.26, 0.1, mat("cubierta", (70, 74, 96), 0.8))
        o.scale = (1, 1, 1)


def arenero():
    x, y, r = J.ARENERO
    cyl((x, y, 0.09), r * 0.97, 0.16, S.sand_mat() if hasattr(S, "sand_mat") else mat("arena", (246, 216, 150), 0.95), v=64)
    C = [ROJO, AMAR, AZUL, VERDE, VIOL, NAR]
    q = [(x + r * math.cos(math.pi / 3 * k), y + r * math.sin(math.pi / 3 * k)) for k in range(6)]
    for k in range(6):
        a, b = q[k], q[(k + 1) % 6]
        rod((*a, 0.13), (*b, 0.13), 0.13, P(f"b{k}", C[k]), v=22)
        sph((*a, 0.15), (0.19,) * 3, P("blanco", (255, 252, 245)), seg=24)
    AR = mat("castillo", (238, 200, 128), 0.95)
    cx, cy = x + 0.55, y + 0.55
    cyl((cx, cy, 0.32), 0.34, 0.42, AR, v=32)
    for k in range(8):
        a = k * math.pi / 4
        caja((cx + 0.29 * math.cos(a), cy + 0.29 * math.sin(a), 0.56), (0.05, 0.05, 0.05), AR, 0.015, (0, 0, a))
    cyl((cx, cy, 0.62), 0.17, 0.32, AR, v=28)
    cone((cx, cy, 0.86), 0.21, 0.0, 0.24, AR, v=28)
    rod((cx, cy, 0.95), (cx, cy, 1.25), 0.014, P("blanco", (255, 252, 245)), v=8)
    malla([(cx, cy, 1.25), (cx + 0.2, cy, 1.18), (cx, cy, 1.1)], [(0, 1, 2)], P("rojo", ROJO), 0.015, False)
    bx, by = x - 0.75, y + 0.25  # baldecito y palita
    cone((bx, by, 0.32), 0.16, 0.22, 0.32, P("rojo", ROJO), v=36)
    torus((bx, by, 0.48), 0.22, 0.025, P("amar", AMAR))
    o = torus((bx, by, 0.5), 0.21, 0.016, P("amar", AMAR), rot=(math.pi / 2 - 0.35, 0, 0))
    sph((bx, by, 0.46), (0.19, 0.19, 0.08), AR, seg=28)
    rod((bx + 0.45, by - 0.2, 0.2), (bx + 0.75, by + 0.05, 0.42), 0.03, P("azul", AZUL), v=14)
    caja((bx + 0.4, by - 0.25, 0.19), (0.1, 0.07, 0.02), P("azul", AZUL), 0.02, (0, 0.5, 0.7))
    return o


def arbol(x, y, s, col, fruta=None, sd=0):
    r = random.Random(sd)
    T = mat("tronco", (156, 106, 66), 0.85)
    cone((x, y, 0.85 * s), 0.25 * s, 0.17 * s, 1.7 * s, T, v=24)
    for a in (0.6, 2.6, 4.4):
        rod((x, y, 1.3 * s), (x + 0.55 * s * math.cos(a), y + 0.4 * s * math.sin(a), 2.0 * s), 0.075 * s, T, v=12)
    te = bpy.data.textures.new("copa", "VORONOI")
    te.noise_scale = 0.28 * s
    for (dx, dy, dz, q, k) in [(0, 0, 2.6, 1.02, 0), (-0.72, 0.05, 2.15, 0.74, 1), (0.74, 0, 2.2, 0.76, 1), (0.1, -0.35, 2.05, 0.66, 0), (0.15, 0.1, 3.2, 0.7, 1), (-0.45, -0.1, 2.9, 0.62, 0)]:
        o = sph((x + dx * s, y + dy * s, dz * s), (q * s,) * 3, mat(f"copa{col}{k}", tuple(min(255, int(c * (1 + 0.12 * k))) for c in col), 0.85), seg=64)
        d = o.modifiers.new("d", "DISPLACE")
        d.texture, d.strength, d.mid_level = te, -0.13 * s, 0.4
    if fruta:
        for _ in range(9):
            a, z = r.uniform(3.6, 5.9), r.uniform(1.75, 3.2)
            sph((x + 1.12 * s * math.cos(a), y + 0.95 * s * math.sin(a), z * s), (0.12 * s,) * 3, P(f"fr{fruta}", fruta), seg=18)


def cerca(x0, x1, y, paso=0.62):
    C = [ROJO, AMAR, AZUL, VERDE, VIOL, NAR]
    n = int((x1 - x0) / paso)
    for z in (0.32, 0.74):
        rod((x0, y + 0.07, z), (x1, y + 0.07, z), 0.05, P("blanco", (255, 252, 245)), v=12)
    for k in range(n + 1):
        x = x0 + k * paso
        m = P(f"lap{k % 6}", C[k % 6], 0.5)
        cyl((x, y, 0.5), 0.13, 1.0, m, v=18)
        cone((x, y, 1.12), 0.13, 0.02, 0.26, m, v=18)


def banco(x, y, rz):
    c, s = math.cos(rz), math.sin(rz)
    q = lambda a, b, z: (x + a * c - b * s, y + a * s + b * c, z)  # noqa: E731
    for b in (-0.18, 0.04, 0.26):
        caja(q(0, b, 0.52), (0.95, 0.09, 0.04), mat("madb", (232, 168, 96), 0.6), 0.03, (0, 0, rz))
    for z in (0.8, 1.02):
        caja(q(0, 0.42, z), (0.95, 0.04, 0.09), mat("madb", (232, 168, 96), 0.6), 0.03, (0, 0, rz))
    for a in (-0.75, 0.75):
        rod(q(a, -0.2, 0), q(a, -0.2, 0.5), 0.045, P("azul", AZUL), v=12)
        rod(q(a, 0.38, 0), q(a, 0.42, 1.1), 0.045, P("azul", AZUL), v=12)


def casa(x, y, s, pared, techo):
    caja((x, y, 1.0 * s), (1.2 * s, 0.9 * s, 1.0 * s), mat(f"pared{pared}", pared, 0.8), 0.08)
    malla([(x + a * s, y + b * s, z * s) for b in (-1.1, 1.1) for a, z in ((-1.5, 1.9), (0, 3.1), (1.5, 1.9))],
          [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (0, 2, 5, 3)], mat(f"techo{techo}", techo, 0.7), 0.0, False)
    for a in (-0.65, 0.65):
        caja((x + a * s, y - 0.91 * s, 1.25 * s), (0.25 * s, 0.03, 0.27 * s), mat("vent", (150, 220, 255), 0.2, emis=0.3), 0.03)
    caja((x, y - 0.91 * s, 0.5 * s), (0.25 * s, 0.03, 0.5 * s), mat(f"pta{techo}", tuple(int(c * 0.8) for c in techo), 0.5), 0.03)


def globo(x, y, z, col):
    sph((x, y, z), (0.36, 0.36, 0.44), P(f"glo{col}", col, 0.15), seg=48)
    cone((x, y, z - 0.46), 0.06, 0.02, 0.09, P(f"glo{col}", col), v=14)


def plaza_build():
    V._MALLA.clear()
    viejo = S.sph, S.cyl, S.cone
    S.sph, S.cyl, S.cone = sph, cyl, cone
    try:
        _armar()
    finally:
        S.sph, S.cyl, S.cone = viejo


def _armar():
    g = pasto()
    for (x, y, sx, sz, c) in [(-26, 52, 22, 7, (150, 214, 176)), (22, 54, 26, 8, (160, 218, 180)), (0, 46, 24, 4.5, (128, 208, 140)), (-20, 34, 13, 3.8, (112, 204, 116)),
                              (20, 34, 15, 4.2, (120, 210, 112)), (-46, 14, 16, 8, (150, 212, 160)), (46, 14, 16, 8, (150, 212, 160)), (-40, -14, 14, 6, (140, 205, 150)), (40, -14, 14, 6, (140, 205, 150))]:
        sph((x, y, -1), (6, sx, sz) if abs(x) > abs(y) else (sx, 6, sz), mat("hill" + str(c), c, 0.9, emis=0.12), seg=64)
    S.strip_on(g, [(0.4, -8), (0.2, -3), (0.6, 2), (3.9, 8), (4.6, 14), (2.0, 24)], lambda t: 1.9 * (1 - t) + 0.9 * t, mat("camino", (246, 222, 176), 0.95))
    tx, ty = J.tob_pt(1.4)
    mancha(tx, ty, 3.1, 3.6, (255, 170, 178), 0.045, 1)
    mancha(sum(J.HAM_X) / 2, J.HAM_Y - 0.1, 3.4, 2.5, (164, 208, 255), 0.06, 2)
    mancha(*J.SUB_C, 3.0, 1.7, (255, 226, 140), 0.05, 4)
    tobogan(), hamacas(), base_subibaja(), arenero()
    for a in [(-10.6, 8.6, 1.5, (84, 190, 92), ROJO, 1), (10.8, 8.8, 1.55, (104, 200, 84), None, 2), (-13.5, 3.0, 1.45, (120, 204, 88), None, 3), (13.6, 2.6, 1.4, (84, 190, 92), NAR, 4),
              (-6.5, 13.6, 1.35, (104, 200, 84), None, 5), (7.6, 13.4, 1.3, (84, 190, 92), ROJO, 6), (-15.5, -4, 1.4, (104, 200, 84), None, 7), (15.5, -4.5, 1.4, (120, 204, 88), None, 8),
              (-17, 12, 1.6, (84, 190, 92), None, 9), (17.5, 13, 1.6, (120, 204, 88), None, 10)]:
        arbol(*a)
    cerca(-15, 1.2, 11.2), cerca(6.2, 15.5, 11.2)
    banco(9.6, 5.8, -0.5), banco(-9.4, 2.4, 0.75)
    for (x, y, s, p, t) in [(-15, 25, 1.7, (255, 214, 150), ROJO), (-8.5, 28, 1.6, (190, 226, 255), VIOL), (9, 27, 1.7, (255, 200, 210), AZUL), (16, 24, 1.7, (214, 240, 190), NAR)]:
        casa(x, y, s, p, t)
    for (x, y) in [(3.6, 9.6), (-9.8, -2.6), (10.4, -1.4)]:  # faroles de la plaza
        cyl((x, y, 1.4), 0.06, 2.8, P("azulo", (60, 92, 170)), v=18)
        cone((x, y, 0.12), 0.2, 0.09, 0.26, P("azulo", (60, 92, 170)), v=24)
        sph((x, y, 2.98), (0.27,) * 3, mat("luzf", (255, 244, 200), 0.3, emis=0.8), seg=32)
        cone((x, y, 3.28), 0.24, 0.03, 0.16, P("azulo", (60, 92, 170)), v=24)
    for (x, y, z, c) in [(9.0, 6.6, 2.3, ROJO), (9.5, 6.8, 2.8, AMAR), (10.0, 6.6, 2.35, VIOL)]:
        globo(x, y, z, c)
        rod((x, y, z - 0.5), (9.5, 6.35, 0.95), 0.012, P("blanco", (255, 252, 245)), v=6)
    C = lambda c: c  # noqa: E731
    cols = [(255, 110, 150), (255, 206, 70), (255, 255, 255), (190, 130, 255), (255, 150, 90)]
    for (cx, cy, n, sd) in [(-11.2, 0.6, 8, 1), (-8.6, 10.2, 7, 2), (11.6, 0.4, 8, 3), (0.2, 10.2, 7, 4), (7.8, 9.9, 7, 5), (-12.0, 6.0, 7, 6), (12.2, 6.2, 7, 7), (-7.6, -3.6, 6, 8), (8.4, -3.8, 6, 9)]:
        rr = random.Random(sd)
        for _ in range(n):
            S.big_flower(cx + rr.uniform(-0.9, 0.9), cy + rr.uniform(-0.45, 0.45), rr.uniform(0.3, 0.55), cols[rr.randint(0, 4)], C, rr)
    rr = random.Random(4)
    for _ in range(420):
        x, y = rr.uniform(-16, 16), rr.uniform(-5.5, 20)
        if abs(x - 0.6) < 2.2 or (-9 < x < 9.4 and -2.2 < y < 8.8):
            continue
        for k in (-1, 0, 1):
            cone((x + k * 0.06, y, 0.13), 0.028, 0.0, 0.27, mat("mata", (104, 192, 76), 0.9), rot=(0, k * 0.35, 0))
    S.clouds()
    sph((14, 40, 14), (2.2, 2.2, 2.2), mat("sunball", (255, 225, 90), 0.5, emis=3))


def _obst():
    out = []
    for d in (-1.9, -1.2, -0.4, 0.5, 1.4, 2.3, 3.2, 3.9):
        x, y = J.tob_pt(d)
        out.append(dict(c=[x, y], r=0.85 if d > -1.5 else 0.55, nombre="tobogan", alto=1.0))
    for x in (J.HAM_X[0] - 1.35, J.HAM_X[1] + 1.35):
        for s in (-1.15, 0, 1.15):
            out.append(dict(c=[x, J.HAM_Y + s], r=0.25, nombre="poste"))
    for x in J.HAM_X:
        out.append(dict(c=[x, J.HAM_Y], r=0.75, nombre="columpio", alto=0.8))
    for d in (-1.75, -0.9, 0, 0.9, 1.75):
        out.append(dict(c=[J.SUB_C[0] + d, J.SUB_C[1]], r=0.5, nombre="subibaja", alto=0.8))
    out += [dict(c=[J.ARENERO[0], J.ARENERO[1]], r=J.ARENERO[2] + 0.1, nombre="arenero", alto=0.3), dict(c=[9.6, 5.8], r=1.0, nombre="banco", alto=1.0),
            dict(c=[-9.4, 2.4], r=1.0, nombre="banco", alto=1.0), dict(c=[-10.6, 8.6], r=0.5, nombre="arbol"), dict(c=[10.8, 8.8], r=0.5, nombre="arbol"),
            dict(c=[10.4, -1.4], r=0.3, nombre="farol"), dict(c=[-9.8, -2.6], r=0.3, nombre="farol"), dict(c=[3.6, 9.6], r=0.3, nombre="farol")]
    return out


BORDES = (4.0, 3.75, 3.1, 2.85, 2.2, 1.95, 1.1, 0.85, 0.3, 0.06)   # el camino de Lolo por el borde rojo del tobogán (día 30)


def _borde(d):
    return tuple(round(v, 3) for v in J.tob_pt(d, -J.TOB_ANCHO))


TEMA = dict(
    build=plaza_build, sun="meadow", near=0.1, far=120.0, armar_una_vez=True,
    vistas={
        "general": dict(loc=(0, -10, 2.4), target=(0, 6, 1.5), lens=30),
        "tobogan": dict(loc=(-0.6, -4.6, 2.3), target=(-5.0, 5.4, 1.75), lens=30),
        "columpio": dict(loc=(1.6, -3.8, 1.9), target=(0.8, 5.6, 1.55), lens=30),
        "subibaja": dict(loc=(5.4, -5.0, 1.9), target=(6.3, 3.2, 1.15), lens=32),
        "arenero": dict(loc=(-3.6, -7.4, 2.5), target=(-5.0, 0.4, 0.8), lens=30),
        # día 30: arriba de todo (de cerca), lo que ve quien está por tirarse, y la escalera por detrás
        "arriba": dict(loc=(*J.tob_pt(4.5, 0.5), 3.0), target=(*J.tob_pt(-0.4), 2.72), lens=31),
        "cima": dict(loc=(*J.tob_pt(0.12), J.TOB_Z + 1.25), target=(*J.tob_pt(6.4, -0.3), 0.2), lens=23, relleno=1.3),
        "escalera": dict(loc=(*J.tob_pt(-6.0, 2.6), 2.1), target=(*J.tob_pt(-1.5, -0.45), 1.8), lens=29, relleno=2.4),   # por detrás: nada tapa la cara de quien sube
    },
    caminable=[[-12.0, -6.0], [12.0, -6.0], [12.0, 10.2], [-12.0, 10.2]],
    obstaculos=_obst(),
    lugares={"centro": (0.6, 0.6), "frente": (0, -2.6), "izquierda": (-2.0, -1.0), "derecha": (4.0, 0.2), "fondo": (4.6, 7.8),
             "tobogan": J.acceso("tobogan")[0], "fin_tobogan": J.acceso("tobogan")[1], "columpio_izq": J.acceso("columpio_izq")[0], "columpio_der": J.acceso("columpio_der")[0],
             "subibaja_izq": J.acceso("subibaja_izq")[0], "subibaja_der": J.acceso("subibaja_der")[0], "arenero": (-2.7, -1.0), "banco": (8.6, 4.9),
             **{f"borde{k}": _borde(d) for k, d in enumerate(BORDES)}},
    lugares_z={f"borde{k}": round(J.tob_perfil(d) + 0.38, 3) for k, d in enumerate(BORDES)},
)


def guirnalda_noche():
    """Lucecitas de fiesta de árbol a árbol, detrás de los juegos (28/12)."""
    cols = [(255, 214, 90), (255, 110, 130), (110, 220, 255), (150, 240, 130), (210, 150, 255)]
    n = 0
    for (x0, x1, z0, z1, y) in [(-15.0, -7.0, 4.4, 4.8, 12.4), (-7.0, 2.6, 4.8, 4.8, 12.4), (2.6, 14.5, 4.8, 4.4, 12.4)]:
        k = max(6, int((x1 - x0) / 0.72))
        for i in range(k):
            u = (i + 0.5) / k
            z = z0 + (z1 - z0) * u - 4 * 0.75 * u * (1 - u)
            c = cols[n % 5]
            n += 1
            sph((x0 + (x1 - x0) * u, y, z), (0.13, 0.13, 0.16), mat(f"guirn{c}", c, 0.3, emis=1.6), seg=20)
            if i:
                rod(ant, (x0 + (x1 - x0) * u, y, z + 0.16), 0.018, mat("cable", (60, 66, 96), 0.7), v=6)
            ant = (x0 + (x1 - x0) * u, y, z + 0.16)


def plaza_noche():
    """La plaza de noche con los faroles prendidos (especial de Año Nuevo)."""
    import piezas as Z
    plaza_build()
    guirnalda_noche()
    Z.anochecer(("casav", "vent", "luz", "farl", "globol", "guir"))
    Z.relleno(0.32, (0.62, 0.74, 1.0))
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.material_slots and o.material_slots[0].material and o.material_slots[0].material.name.startswith("moon"):
            o.location, o.scale = (17, 60, 19), [v * 1.4 for v in o.scale]
    for (x, y, z, e) in [(3.6, 9.2, 2.7, 190), (-9.8, -2.8, 2.7, 160), (10.4, -1.6, 2.7, 160), (-4.4, 2.4, 4.4, 230), (1.0, 2.6, 4.4, 200), (7.0, 1.8, 4.2, 170), (-1.0, 9.6, 3.2, 150)]:
        L = bpy.data.lights.new("farol", "POINT")
        L.energy, L.color, L.shadow_soft_size, L.use_shadow = e, (1.0, 0.72, 0.4), 0.4, False
        o = bpy.data.objects.new("farol", L)
        bpy.context.scene.collection.objects.link(o)
        o.location = (x, y, z)


TEMA_NOCHE = dict(TEMA, build=plaza_noche, sun="night")
