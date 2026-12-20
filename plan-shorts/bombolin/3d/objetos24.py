"""Objetos 3D del día 24 («¡La estrella de Toto quedó chueca!»): manualidades de Navidad en la mesa de Abu.
Las estrellas pasan por ETAPAS (se renderizan con la MISMA cámara fija por grupo, para que al cambiar de etapa el
objeto no salte de tamaño ni de lugar; episode.prop_img_etapas recorta todas con la misma caja):

  Bombolín (amarilla):  sheet24_y (cartulina con la estrella dibujada) → cut24_y (a medio recortar)
                        → star24_y (recortada) → star24_y_paint (con lunares azules pintados)
  Toto (roja, chueca):  sheet24_r (cartulina) → bite24_r (mordida, chueca) → paint24_r (pintura verde corrida)
                        → glue24_r (pegamento y montaña de brillantina)
  Lula:                 blank24_l (estrella blanca) → star24_l (arcoíris de su lluvia de colores)
  Zumbi:                blank24_z (estrella blanca) → star24_z (rayas amarillas y negras, con la colita)
  Abu:                  star24_abu (dorada, prolija); old24_abu (su primera estrella: chueca y gastada, parada,
                        con cintita; la guarda desde chiquita)
  top24_toto            la estrella de Toto PARADA con su cinta, brillantina que brilla (la de la punta del árbol)
  Herramientas: scissors24 (tijera de puntas redondas, mangos rojos), brush24 (pincel con pintura),
                glue24 (frasco de pegamento blanco con tapa naranja), glitter24 (salero de brillantina),
                paints24 (paleta con cuatro potecitos de pintura).
Uso: python3 objetos24.py CARPETA_SALIDA [objeto ...]   (no pisa archivos que ya existan)
"""
import math
import os
import random

import bpy  # noqa: F401
import bmesh  # noqa: F401,E402

from objetos import cam, setup
from objetos4 import fit, R, box, shape, star_pts, link  # noqa: F401
from modelos import mat, sphere, cyl, torus, cone
import modelos as M

AMARILLO = (255, 205, 40)
ROJO = (225, 45, 55)
AZUL = (60, 120, 240)
VERDE = (70, 190, 90)
BLANCO = (250, 250, 248)
DORADO = (240, 190, 60)
NEGRO = (40, 35, 45)


def _papel(m):
    """Cartulina mate (sin brillo de plástico) con un granito suave."""
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.95
    if "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = 0.0
    if "Specular IOR Level" in b.inputs:
        b.inputs["Specular IOR Level"].default_value = 0.2
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 90.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.06
    nt.links.new(nz.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


def _estrella(r1=0.62, r2=0.28, ruido=0.0, mordidas=(), seed=1):
    """Puntos (x, y) de una estrella acostada. ruido = qué tan chueca (cada punta de otro largo y un poco girada);
    mordidas = [(ángulo en grados, ancho en grados, hondo)] = bocados redondos hacia adentro (Toto la recortó
    mordiendo)."""
    rnd = random.Random(seed)
    base = star_pts(5, r1, r2)
    # cada vértice: radio y ángulo un poco cambiados (chueca), sin puntas finas
    ver = []
    for k, (x, y) in enumerate(base):
        r, a = math.hypot(x, y), math.atan2(y, x)
        if ruido:
            r *= 1 + rnd.uniform(-ruido, ruido) * (1.0 if k % 2 == 0 else 0.5)
            a += rnd.uniform(-ruido, ruido) * 0.35
        ver.append((r * math.cos(a), r * math.sin(a)))
    # borde muestreado (para poder morderlo)
    pts = []
    n = len(ver)
    for i in range(n):
        a, b = ver[i], ver[(i + 1) % n]
        for t in range(8):
            u = t / 8
            pts.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u))
    if not mordidas:
        return pts
    out = []
    for (x, y) in pts:
        r, a = math.hypot(x, y), math.atan2(y, x)
        for (ang, ancho, hondo) in mordidas:
            d = (a - math.radians(ang) + math.pi) % (2 * math.pi) - math.pi
            w = math.radians(ancho)
            if abs(d) < w:
                r = max(0.08, r - hondo * math.sqrt(1 - (d / w) ** 2))
        out.append((r * math.cos(a), r * math.sin(a)))
    return out


def _flat(pts, m, z=0.0, grosor=0.03, name="star"):
    return shape(pts, m, depth=grosor / 2, bevel=0.012, loc=(0, 0, z + grosor / 2), rot=(0, 0, 0), smooth=False,
                 name=name)


def _lunares(pts_en, col, r=0.05, z=0.05, name="dot"):
    m = mat(name, col, 0.35)
    for (x, y) in pts_en:
        sphere((x, y, z), (r, r, r * 0.35), m, seg=16)


def _sobre_estrella(n, r1, r2, seed):
    """Puntos al azar dentro de una estrella (para lunares, brillantina, pegamento)."""
    rnd = random.Random(seed)
    out = []
    while len(out) < n:
        x, y = rnd.uniform(-r1, r1), rnd.uniform(-r1, r1)
        a = math.atan2(y, x) - math.pi / 2
        ph = (a % (2 * math.pi / 5)) / (2 * math.pi / 5)
        lim = r2 + (r1 - r2) * (1 - abs(ph - 0.5) * 2) ** 1.6
        if math.hypot(x, y) < lim * 0.82:
            out.append((x, y))
    return out


def _restos(col, seed, n=4, z=0.0):
    """Recortes de cartulina sobre la mesa (alrededor de la estrella), dentro de la caja de la hoja."""
    m = _papel(mat("scrap%d" % seed, col, 0.95))
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.choice((-1, 1)) * rnd.uniform(0.55, 0.78)
        y = rnd.uniform(-0.45, 0.45)
        w, h = rnd.uniform(0.08, 0.16), rnd.uniform(0.05, 0.1)
        a = rnd.uniform(0, math.pi)
        pts = [(x + math.cos(a) * dx - math.sin(a) * dy, y + math.sin(a) * dx + math.cos(a) * dy)
               for (dx, dy) in [(-w, -h), (w, -h * 0.6), (w * 0.8, h), (-w * 0.7, h * 0.8)]]
        _flat(pts, m, z, 0.02, name="scrap")


def _hoja(col, dibujo=None):
    """Cartulina rectangular apoyada (la caja de todo el grupo: 1,7 x 1,2)."""
    m = _papel(mat("sheet%s" % (col,), col, 0.95))
    _flat([(-0.85, -0.6), (0.85, -0.6), (0.85, 0.6), (-0.85, 0.6)], m, 0.0, 0.025, name="sheet")
    if dibujo:  # la estrella dibujada con lápiz (línea gris oscura)
        ml = mat("pencil_line", (70, 70, 80), 0.6)
        n = len(dibujo)
        for i in range(n):
            a, b = dibujo[i], dibujo[(i + 1) % n]
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            cyl(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0.03), 0.009, L, ml,
                rot=(0, R(90), math.atan2(b[1] - a[1], b[0] - a[0])))


def _cam_mesa(sc):
    # cámara alta (la estrella acostada se lee como estrella) pero no cenital: se ve que está sobre la mesa
    cam(sc, (0, 0, 0.0), 2.2, height=7.5)


def _glitter(n, r1, r2, seed, z=0.06):
    cols = [(255, 215, 70), (255, 120, 190), (120, 210, 255), (180, 255, 140), (255, 255, 255)]
    pts = _sobre_estrella(n, r1, r2, seed)
    rnd = random.Random(seed + 7)
    for k, (x, y) in enumerate(pts):
        c = cols[k % len(cols)]
        sphere((x, y, z + rnd.uniform(0, 0.02)), (0.022, 0.022, 0.012), mat("gl%d" % (k % 5), c, 0.15, emis=1.2), seg=8)


# ------------------------------------------------------------------ Bombolín
EST_Y = _estrella(0.56, 0.25)


def sheet24_y():
    sc = setup(); _hoja(AMARILLO, EST_Y); _cam_mesa(sc); return sc


def cut24_y():
    """a medio recortar: la estrella con un pedazo de cartulina todavía pegado a la derecha"""
    sc = setup()
    m = _papel(mat("stary", AMARILLO, 0.95))
    _flat(EST_Y, m, 0.0, 0.025)
    _flat([(0.2, -0.6), (0.85, -0.6), (0.85, 0.6), (0.2, 0.6), (0.36, 0.18), (0.56, 0.17), (0.38, -0.08),
           (0.33, -0.45)], m, 0.0, 0.025, name="leftover")
    _restos(AMARILLO, 3, 3)
    _cam_mesa(sc); return sc


def star24_y():
    sc = setup()
    _flat(EST_Y, _papel(mat("stary", AMARILLO, 0.95)), 0.0, 0.025)
    _restos(AMARILLO, 3, 5)
    _cam_mesa(sc); return sc


def star24_y_paint():
    sc = setup()
    _flat(EST_Y, _papel(mat("stary", AMARILLO, 0.95)), 0.0, 0.025)
    _lunares(_sobre_estrella(9, 0.56, 0.25, 4), AZUL, 0.045, 0.03)
    _restos(AMARILLO, 3, 5)
    _cam_mesa(sc); return sc


# ------------------------------------------------------------------ Toto (chueca)
EST_R = _estrella(0.58, 0.27, ruido=0.2, mordidas=[(54, 9, 0.12), (198, 8, 0.1), (-20, 7, 0.08)], seed=5)


def sheet24_r():
    sc = setup(); _hoja(ROJO); _cam_mesa(sc); return sc


def bite24_r():
    sc = setup()
    _flat(EST_R, _papel(mat("starr", ROJO, 0.95)), 0.0, 0.025)
    _restos(ROJO, 8, 6)
    _cam_mesa(sc); return sc


def _pintura_corrida():
    m = mat("paintgreen", VERDE, 0.25)
    rnd = random.Random(11)
    for (x, y) in _sobre_estrella(6, 0.58, 0.27, 12):
        sphere((x, y, 0.032), (rnd.uniform(0.07, 0.12), rnd.uniform(0.05, 0.1), 0.012), m, seg=16)
    # chorreadas que se salen de la estrella (manchas sobre la mesa)
    for (x, y) in [(0.5, -0.35), (-0.62, 0.15)]:
        sphere((x, y, 0.006), (0.09, 0.06, 0.006), m, seg=16)


def paint24_r():
    sc = setup()
    _flat(EST_R, _papel(mat("starr", ROJO, 0.95)), 0.0, 0.025)
    _pintura_corrida()
    _restos(ROJO, 8, 6)
    _cam_mesa(sc); return sc


def glue24_r():
    """con gotas de pegamento blanco y una MONTAÑA de brillantina (demasiada)"""
    sc = setup()
    _flat(EST_R, _papel(mat("starr", ROJO, 0.95)), 0.0, 0.025)
    _pintura_corrida()
    mg = mat("glueblob", (255, 255, 250), 0.08)
    for (x, y) in _sobre_estrella(4, 0.58, 0.27, 21):
        sphere((x, y, 0.04), (0.06, 0.05, 0.025), mg, seg=16)
    _glitter(140, 0.58, 0.27, 9, 0.05)
    for k in range(40):  # el montoncito en el medio
        a, r = random.Random(k).uniform(0, 6.28), random.Random(k + 50).uniform(0, 0.16)
        sphere((r * math.cos(a), r * math.sin(a), 0.07 + 0.08 * (1 - r / 0.16)), (0.025,) * 3,
               mat("gl%d" % (k % 5), [(255, 215, 70), (255, 120, 190), (120, 210, 255)][k % 3], 0.15, emis=1.2), seg=8)
    _restos(ROJO, 8, 6)
    _cam_mesa(sc); return sc


# ------------------------------------------------------------------ Lula y Zumbi
EST_W = _estrella(0.56, 0.26, seed=2)


def blank24_l():
    sc = setup(); _flat(EST_W, _papel(mat("starw", BLANCO, 0.95)), 0.0, 0.025); _restos(BLANCO, 14, 4); _cam_mesa(sc)
    return sc


def star24_l():
    """arcoíris: franjas de colores (la lluvia de colores de Lula) sobre la estrella blanca"""
    sc = setup()
    _flat(EST_W, _papel(mat("starw", BLANCO, 0.95)), 0.0, 0.025)
    cols = [(240, 70, 80), (255, 160, 50), (255, 220, 60), (90, 200, 100), (70, 150, 240), (160, 100, 230)]
    for k, c in enumerate(cols):
        y = 0.42 - k * 0.15
        m = mat("rb%d" % k, c, 0.4)
        for (x, yy) in _sobre_estrella(700, 0.56, 0.26, 30 + k):
            if abs(yy - y) < 0.075:
                sphere((x, yy, 0.03), (0.045, 0.045, 0.008), m, seg=8)
    _restos(BLANCO, 14, 4)
    _cam_mesa(sc); return sc


def blank24_z():
    sc = setup(); _flat(EST_W, _papel(mat("starw", BLANCO, 0.95)), 0.0, 0.025); _restos(BLANCO, 15, 4); _cam_mesa(sc)
    return sc


def star24_z():
    sc = setup()
    _flat(EST_W, _papel(mat("starw", BLANCO, 0.95)), 0.0, 0.025)
    for k in range(5):
        y = 0.4 - k * 0.2
        m = mat("zst%d" % (k % 2), AMARILLO if k % 2 == 0 else NEGRO, 0.4)
        for (x, yy) in _sobre_estrella(700, 0.56, 0.26, 50 + k):
            if abs(yy - y) < 0.09:
                sphere((x, yy, 0.03), (0.045, 0.045, 0.008), m, seg=8)
    _restos(BLANCO, 15, 4)
    _cam_mesa(sc); return sc


# ------------------------------------------------------------------ Abu
def star24_abu():
    sc = setup()
    _flat(_estrella(0.58, 0.27, seed=3), mat("gold", DORADO, 0.25, metal=0.6), 0.0, 0.03)
    _lunares(_sobre_estrella(7, 0.58, 0.27, 6), (255, 255, 255), 0.03, 0.035, name="pearl")
    _cam_mesa(sc); return sc


def _parada(pts, m, grosor=0.06):
    return shape(pts, m, depth=grosor / 2, bevel=0.02, loc=(0, 0, 0.8), rot=(R(90), 0, 0), smooth=False, name="up")


def old24_abu():
    """la primera estrella de Abu: chueca, de cartón gastado, con pintura descascarada y una cintita roja"""
    sc = setup()
    pts = _estrella(0.6, 0.28, ruido=0.25, seed=17)
    _parada(pts, _papel(mat("oldcard", (205, 170, 115), 0.95)))
    m = mat("oldpaint", (225, 190, 90), 0.7)
    for (x, y) in _sobre_estrella(8, 0.6, 0.28, 18):
        sphere((x, -0.075, 0.8 + y), (0.07, 0.012, 0.05), m, seg=12)
    torus((0, 0, 1.48), 0.08, 0.018, mat("ribbonr", ROJO, 0.4), rot=(R(90), 0, 0))
    cam(sc, (0, 0, 0.85), 1.8, height=0.3)
    return sc


def top24_toto():
    """la estrella chueca de Toto PARADA (para la punta del árbol), con su brillantina que brilla y cinta roja"""
    sc = setup()
    pts = [(x, y) for (x, y) in EST_R]
    _parada(pts, _papel(mat("starr", ROJO, 0.95)))
    cols = [(255, 215, 70), (255, 120, 190), (120, 210, 255), (255, 255, 255)]
    for k, (x, y) in enumerate(_sobre_estrella(110, 0.58, 0.27, 9)):
        sphere((x, -0.075, 0.8 + y), (0.024, 0.012, 0.024), mat("glt%d" % (k % 4), cols[k % 4], 0.15, emis=2.0), seg=8)
    m = mat("paintgreen", VERDE, 0.25)
    for (x, y) in _sobre_estrella(5, 0.58, 0.27, 12):
        sphere((x, -0.07, 0.8 + y), (0.08, 0.012, 0.06), m, seg=12)
    torus((0, 0, 1.45), 0.08, 0.018, mat("ribbonr2", (255, 215, 70), 0.4), rot=(R(90), 0, 0))
    cam(sc, (0, 0, 0.85), 1.8, height=0.3)
    return sc


# ------------------------------------------------------------------ herramientas
def scissors24():
    """tijera de puntas redondas (para chicos): dos mangos rojos (uno arriba, otro abajo), hojas plateadas abiertas
    en V con la punta redondeada y el tornillito en el cruce"""
    sc = setup()
    met = mat("blade", (205, 210, 220), 0.2, metal=0.9)
    red = mat("handle", ROJO, 0.3)
    for s_ in (-1, 1):
        a = R(14 * s_)
        hoja = [(0.0, -0.045), (0.62, -0.035), (0.7, 0.0), (0.62, 0.035), (0.0, 0.045)]
        hoja = [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for (x, y) in hoja]
        shape(hoja, met, depth=0.012, bevel=0.006, loc=(0, 0, 0.05 + 0.02 * s_), rot=(0, 0, 0), name="blade")
        # brazo del mango y el anillo, del lado contrario
        cx, cy = -0.32 * math.cos(-a), -0.32 * math.sin(-a) - 0.06 * s_
        cyl((cx / 2, cy / 2, 0.05), 0.035, 0.3, red, rot=(0, R(90), math.atan2(cy, cx)))
        torus((cx - 0.08, cy - 0.06 * s_, 0.05), 0.12, 0.04, red)
    cyl((0, 0, 0.08), 0.035, 0.03, mat("screw", (150, 150, 160), 0.3, metal=0.8))
    cam(sc, (0.1, 0, 0.05), 1.6, height=7.0)
    return sc


def brush24():
    sc = setup()
    cyl((0, 0, 0.0), 0.05, 1.1, mat("brushwood", (220, 160, 90), 0.5), rot=(0, R(90), 0))
    cyl((0.62, 0, 0.0), 0.06, 0.16, mat("ferrule", (200, 200, 210), 0.2, metal=0.9), rot=(0, R(90), 0))
    cone((0.78, 0, 0.0), 0.065, 0.0, 0.25, mat("bristle", (90, 160, 250), 0.5), rot=(0, R(90), 0))
    cam(sc, (0.2, 0, 0), 1.6, height=1.5)
    return sc


def glue24():
    sc = setup()
    cyl((0, 0, 0.35), 0.22, 0.7, mat("gluebody", (252, 252, 250), 0.25))
    cone((0, 0, 0.82), 0.16, 0.05, 0.25, mat("gluecap", (255, 140, 30), 0.3))
    box((0, -0.2, 0.38), (0.26, 0.04, 0.28), mat("gluelabel", (90, 170, 240), 0.5), 0.02)
    cam(sc, (0, 0, 0.45), 1.3, height=1.2)
    return sc


def glitter24():
    sc = setup()
    cyl((0, 0, 0.3), 0.2, 0.6, mat("glitjar", (220, 120, 230), 0.15, alpha=1.0))
    cyl((0, 0, 0.65), 0.21, 0.12, mat("glitlid", (255, 215, 70), 0.3, metal=0.5))
    for k in range(14):
        a = k * 2 * math.pi / 14
        sphere((0.12 * math.cos(a), 0.12 * math.sin(a) - 0.19, 0.25 + 0.03 * (k % 3)), (0.02,) * 3,
               mat("gl%d" % (k % 5), [(255, 215, 70), (255, 120, 190), (120, 210, 255)][k % 3], 0.15, emis=1.5), seg=8)
    cam(sc, (0, 0, 0.35), 1.1, height=1.2)
    return sc


def paints24():
    """paleta de madera con cuatro potecitos de pintura (rojo, amarillo, azul, verde)"""
    sc = setup()
    shape([(-0.6, -0.35), (0.6, -0.35), (0.65, 0.3), (-0.65, 0.35)], mat("palette", (230, 190, 130), 0.6),
          depth=0.03, bevel=0.02, loc=(0, 0, 0.03), rot=(0, 0, 0), smooth=True, name="pal")
    for k, c in enumerate([ROJO, AMARILLO, AZUL, VERDE]):
        x = -0.42 + k * 0.28
        cyl((x, 0.0, 0.11), 0.11, 0.14, mat("pot", (245, 245, 250), 0.3))
        cyl((x, 0.0, 0.17), 0.095, 0.02, mat("pp%d" % k, c, 0.2))
    cam(sc, (0, 0, 0.1), 1.6, height=3.0)
    return sc


def _colgada(pts, m, deco=None, cinta=(255, 215, 70)):
    sc = setup()
    _parada(pts, m())
    if deco:
        deco()
    torus((0, 0, 1.42), 0.08, 0.018, mat("ribbon_%s" % (cinta,), cinta, 0.4), rot=(R(90), 0, 0))
    cam(sc, (0, 0, 0.85), 1.8, height=0.3)
    return sc


def up24_y():
    def d():
        m = mat("dotblue", AZUL, 0.35)
        for (x, y) in _sobre_estrella(9, 0.56, 0.25, 4):
            sphere((x, -0.07, 0.8 + y), (0.045, 0.012, 0.045), m, seg=12)
    return _colgada(EST_Y, lambda: _papel(mat("stary", AMARILLO, 0.95)), d)


def up24_l():
    cols = [(240, 70, 80), (255, 160, 50), (255, 220, 60), (90, 200, 100), (70, 150, 240), (160, 100, 230)]

    def d():
        for k, c in enumerate(cols):
            y = 0.42 - k * 0.15
            m = mat("rb%d" % k, c, 0.4)
            for (x, yy) in _sobre_estrella(700, 0.56, 0.26, 30 + k):
                if abs(yy - y) < 0.075:
                    sphere((x, -0.07, 0.8 + yy), (0.045, 0.008, 0.045), m, seg=8)
    return _colgada(EST_W, lambda: _papel(mat("starw", BLANCO, 0.95)), d)


def up24_z():
    def d():
        for k in range(5):
            y = 0.4 - k * 0.2
            m = mat("zst%d" % (k % 2), AMARILLO if k % 2 == 0 else NEGRO, 0.4)
            for (x, yy) in _sobre_estrella(700, 0.56, 0.26, 50 + k):
                if abs(yy - y) < 0.09:
                    sphere((x, -0.07, 0.8 + yy), (0.045, 0.008, 0.045), m, seg=8)
    return _colgada(EST_W, lambda: _papel(mat("starw", BLANCO, 0.95)), d)


def glitterpile24():
    """montoncito de brillantina en la nieve (el caminito que deja Toto)"""
    sc = setup()
    cols = [(255, 215, 70), (255, 120, 190), (120, 210, 255), (180, 255, 140), (255, 255, 255)]
    rnd = random.Random(4)
    for k in range(90):
        a, r = rnd.uniform(0, 6.28), rnd.uniform(0, 0.35) ** 1.3
        sphere((r * math.cos(a), r * math.sin(a), 0.02 + 0.08 * max(0.0, 0.3 - r)), (0.03,) * 3,
               mat("glp%d" % (k % 5), cols[k % 5], 0.15, emis=2.0), seg=8)
    cam(sc, (0, 0, 0.02), 1.0, height=4.0)
    return sc


OBJS = dict(up24_y=up24_y, up24_l=up24_l, up24_z=up24_z, glitterpile24=glitterpile24, sheet24_y=sheet24_y, cut24_y=cut24_y, star24_y=star24_y, star24_y_paint=star24_y_paint,
            sheet24_r=sheet24_r, bite24_r=bite24_r, paint24_r=paint24_r, glue24_r=glue24_r,
            blank24_l=blank24_l, star24_l=star24_l, blank24_z=blank24_z, star24_z=star24_z,
            star24_abu=star24_abu, old24_abu=old24_abu, top24_toto=top24_toto,
            scissors24=scissors24, brush24=brush24, glue24=glue24, glitter24=glitter24, paints24=paints24)
# grupos con cámara FIJA (el encuadre del primero vale para todos: las etapas no saltan de tamaño)
GRUPOS = [["sheet24_y", "cut24_y", "star24_y", "star24_y_paint"], ["sheet24_r", "bite24_r", "paint24_r", "glue24_r"],
          ["blank24_l", "star24_l"], ["blank24_z", "star24_z"]]

if __name__ == "__main__":
    fijo = {}
    for name, fn in OBJS.items():
        if M.ONLY and name not in M.ONLY:
            continue
        p = os.path.join(M.OUT, name + ".png")
        if os.path.exists(p):
            continue
        sc = fn()
        g = next((tuple(gr) for gr in GRUPOS if name in gr), None)
        if g is None or g not in fijo:
            fit(sc, 0.06)
            if g is not None:
                c = sc.camera.data
                fijo[g] = (c.ortho_scale, c.shift_x, c.shift_y)
        else:
            c = sc.camera.data
            c.ortho_scale, c.shift_x, c.shift_y = fijo[g]
        M.render(sc, p)
        print("OK", name, flush=True)
