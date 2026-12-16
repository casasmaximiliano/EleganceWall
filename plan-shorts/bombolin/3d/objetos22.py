"""Objetos 3D del día 22 («¡La galleta se escapó!», la cocina navideña de Abu Tortu):
  flour22       = bolsa de harina de papel abierta arriba, con etiqueta azul y una espiga dorada (sin letras)
  egg22         = huevo blanco cremita
  bol22 → bowl22 = bol celeste grande con la masa adentro y una cuchara de madera
  dough22       = bollo de masa de jengibre (mate, con pliegues)
  dough22_man   = masa estirada con un hombrecito de jengibre recién cortado (marcado en la masa)
  rollpin22     = palote de madera con mangos rojos
  cutter22      = cortante de estrella verde
  cutter22_man  = cortante rojo con forma de hombrecito de jengibre
  tray22_raw    = bandeja de horno con galletas crudas (masa clara, sin glaseado)
  tray22_gold   = la misma bandeja con las galletas horneadas, doradas (mismo lugar y tamaño que la cruda)
  mitt22        = guante de cocina rojo con puño blanco y un copo de nieve
  timer22       = reloj de cocina rojo redondo con cuadrante blanco y hojita verde
  icing22       = manga de glaseado blanca con un hilito de glaseado que sale de la punta
  plate22       = plato blanco con borde rojo y tres galletas decoradas (el plato para Papá Noel)
  milk22        = vaso de leche (vidrio con leche blanca y una pajita a rayas)
  recipe22      = tarjeta de receta con un dibujo de galleta y renglones de garabatos (sin letras)
  sparkle22     = copo de nieve mágico que brilla (celeste y blanco, con halo)
Uso: python3 objetos22.py CARPETA_SALIDA [objeto ...]   (no pisa archivos que ya existan)
"""
import math
import os

import bpy  # noqa: F401
import bmesh  # noqa: E402 (después de bpy)
from mathutils import Matrix, Vector  # noqa: F401

from objetos import cam, setup
from objetos4 import fit, R, box, shape, tube, meta, star_pts, link
from modelos import mat, sphere, cyl, torus
import modelos as M

BLANCO = (255, 255, 255)
CREMA = (255, 246, 228)
MASA = (232, 190, 132)       # masa cruda (clara)
HORNEADA = (196, 122, 62)    # galleta horneada (como Jengibrito)
ROJO = (220, 35, 50)
VERDE = (50, 165, 90)
MADERA = (200, 145, 90)


# ------------------------------------------------------------------ utilidades
def _mate(m, rough=0.9, grano=0.1, escala=70.0):
    """Material mate con granito (masa, papel, galleta): sin barniz para que no parezca plástico."""
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    if "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = 0.0
    if "Specular IOR Level" in b.inputs:
        b.inputs["Specular IOR Level"].default_value = 0.25
    if grano:
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = escala
        nz.inputs["Detail"].default_value = 4.0
        bump = nt.nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = grano
        nt.links.new(nz.outputs["Fac"], bump.inputs["Height"])
        nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


def _hombrecito(h=1.0):
    """Silueta (x, z) de un hombrecito de jengibre de alto h, apoyado en z=0 (para cortar, cortante y galletas)."""
    der = [(0.0, 1.0), (0.11, 0.985), (0.19, 0.93), (0.215, 0.84), (0.19, 0.75), (0.11, 0.7),
           (0.22, 0.68), (0.36, 0.64), (0.41, 0.58), (0.37, 0.52), (0.18, 0.5),
           (0.2, 0.32), (0.27, 0.1), (0.25, 0.02), (0.17, 0.0), (0.11, 0.05), (0.03, 0.27)]
    izq = [(-x, z) for (x, z) in reversed(der[1:])]
    return [(x * h, z * h) for (x, z) in der + [(0.0, 0.26)] + izq]


def _galleta(loc, h, m, deco=False, rot_z=0.0, grosor=0.08, nombre="cookie"):
    """Galleta de hombrecito acostada (cara hacia arriba). deco: glaseado blanco, ojos y botones."""
    x0, y0, z0 = loc
    sh = shape(_hombrecito(h), m, depth=grosor / 2, bevel=grosor / 2, loc=(x0, y0, z0 + grosor), rot=(0, 0, rot_z),
               smooth=True, name=nombre)
    if deco:
        ca, sa = math.cos(rot_z), math.sin(rot_z)

        def P(px, pz, dz=0.0):  # punto de la silueta (px, pz) → mundo, sobre la galleta
            return (x0 + px * ca - pz * sa, y0 + px * sa + pz * ca, z0 + grosor * 2 + 0.005 + dz)
        Ic = mat("icing22", BLANCO, 0.35)
        for s in (-1, 1):  # ojitos y glaseado ondulado en manos y pies
            sphere(P(s * 0.065 * h, 0.87 * h), (0.022 * h,) * 3, mat("cookieeye22", (50, 35, 30), 0.4), seg=12)
            tube([P(s * (0.31 + 0.03 * k) * h, (0.62 - 0.035 * k + 0.02 * (k % 2)) * h) for k in range(4)],
                 0.012 * h, Ic)
            tube([P(s * (0.13 + 0.045 * k) * h, (0.08 + 0.025 * (k % 2)) * h) for k in range(4)], 0.012 * h, Ic)
        tube([P((-0.07 + 0.035 * k) * h, (0.79 - 0.02 * (1 - abs(k - 2) / 2)) * h) for k in range(5)], 0.012 * h, Ic)
        for k, col in enumerate([ROJO, VERDE, ROJO]):
            sphere(P(0, (0.6 - k * 0.13) * h), (0.035 * h, 0.035 * h, 0.02 * h), mat(f"candy22{k}", col, 0.2), seg=16)
    return sh


def _cuenco(r, h, m, grosor=0.06):
    """Bol abierto hecho al torno: perfil (radio, altura) girado con Screw; pared con espesor y borde redondeado."""
    prof = []
    for k in range(17):  # pared de afuera: de la base al borde (cuarto de elipse)
        a = R(90) * k / 16
        prof.append((0.35 * r + 0.65 * r * math.sin(a), h - h * math.cos(a)))
    for k in range(17):  # pared de adentro: del borde a la base
        a = R(90) * (16 - k) / 16
        prof.append((max(0.0, 0.35 * r - grosor + (0.65 * r) * math.sin(a)), grosor + (h - grosor) * (1 - math.cos(a))))
    me = bpy.data.meshes.new("bowlprof")
    me.from_pydata([(x, 0, z) for (x, z) in prof], [(i, i + 1) for i in range(len(prof) - 1)], [])
    o = link(bpy.data.objects.new("bowl", me))
    sc_ = o.modifiers.new("torno", "SCREW")
    sc_.steps = sc_.render_steps = 96
    sc_.use_merge_vertices = True
    sc_.use_smooth_shade = True
    o.data.materials.append(m)
    torus((0, 0, h), r - grosor / 2, grosor / 2 + 0.005, m)
    return o


def _cinta(pts, alto, grosor, m, z0=0.0, name="cutter"):
    """Cinta vertical cerrada (las paredes de un cortante de galletas) que sigue la silueta pts (x, y) en planta."""
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "2D"
    cu.fill_mode = "NONE"
    cu.extrude = alto / 2
    cu.bevel_depth = grosor
    cu.bevel_resolution = 3
    cu.resolution_u = 12
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for p, (x, y) in zip(sp.points, pts):
        p.co = (x, y, 0, 1)
    sp.use_cyclic_u = True
    sp.use_smooth = True
    cu.materials.append(m)
    ob = link(bpy.data.objects.new(name, cu))
    ob.location = (0, 0, z0 + alto / 2)
    return ob


def _suave(pts, n=6):
    """Redondea una silueta poligonal con Chaikin (para que el cortante no tenga quiebres)."""
    for _ in range(n // 2):
        out = []
        N = len(pts)
        for i in range(N):
            a, b = Vector(pts[i]), Vector(pts[(i + 1) % N])
            out += [tuple(a * 0.75 + b * 0.25), tuple(a * 0.25 + b * 0.75)]
        pts = out
    return pts


# ------------------------------------------------------------------ objetos
def flour22():
    """bolsa de harina de papel crema, abierta arriba con la harina asomando, etiqueta azul con espiga dorada"""
    sc = setup()
    Pa = _mate(mat("paper22", (220, 180, 130), 0.85), grano=0.08, escala=40)
    W, D, H = 0.7, 0.45, 1.0
    o = box((0, 0, H / 2), (W, D, H), Pa, 0.09)
    me = o.data  # un poco más ancha abajo y con la panza abombada, como una bolsa llena
    for v in me.vertices:
        z = v.co.z / H + 0.5
        f = 1.06 - 0.1 * z + 0.06 * math.sin(math.pi * z)
        v.co.x *= f
        v.co.y *= f
    # boca enrollada: un rollo de papel alrededor de la abertura
    for (x, y, sx, sy) in [(0, -D / 2, W / 2 + 0.03, 0.05), (0, D / 2, W / 2 + 0.03, 0.05),
                           (-W / 2, 0, 0.05, D / 2 + 0.03), (W / 2, 0, 0.05, D / 2 + 0.03)]:
        sphere((x, y, H + 0.0), (sx, sy, 0.06), Pa, seg=32)
    # pliegues verticales a los costados
    for s_ in (-1, 1):
        tube([(s_ * W * 0.5, -D * 0.2, 0.08), (s_ * W * 0.49, -D * 0.2, H - 0.08)], 0.01,
             mat("paperfold22", (190, 150, 105), 0.9))
    # harina asomando (montañita blanca)
    Fl = _mate(mat("flourpow22", (252, 252, 250), 0.95), grano=0.25, escala=120)
    meta("harina22", Fl, [((0, 0, H + 0.04), (0.3, 0.18, 0.1)), ((0.08, 0.02, H + 0.12), (0.14, 0.1, 0.09)),
                          ((-0.1, -0.03, H + 0.1), (0.12, 0.09, 0.07))])
    # etiqueta azul con borde blanco y una espiga dorada
    Bl = mat("flourlab22", (70, 130, 220), 0.5)
    box((0, -D / 2 - 0.006, 0.52), (0.58, 0.012, 0.5), mat("flourlabw22", BLANCO, 0.5), 0.01)
    box((0, -D / 2 - 0.013, 0.52), (0.52, 0.012, 0.44), Bl, 0.01)
    Au = mat("wheat22", (250, 200, 70), 0.4)
    tube([(0, -D / 2 - 0.03, 0.34), (0.01, -D / 2 - 0.03, 0.55), (0.03, -D / 2 - 0.03, 0.7)], 0.012, Au)
    for k in range(4):
        z = 0.5 + k * 0.055
        for s in (-1, 1):
            g = sphere((0.01 + 0.004 * k + s * 0.035, -D / 2 - 0.035, z), (0.025, 0.012, 0.045), Au, seg=16)
            g.rotation_euler = (0, s * R(-30), 0)
    sphere((0.032, -D / 2 - 0.035, 0.73), (0.022, 0.012, 0.04), Au, seg=16)
    # un poco de harina derramada en la base
    meta("harinapiso22", Fl, [((0.5, -0.32, 0.05), (0.14, 0.12, 0.08)), ((0.58, -0.25, 0.03), (0.1, 0.09, 0.05)),
                              ((0.42, -0.38, 0.025), (0.08, 0.07, 0.04))])
    cam(sc, (0, 0, 0.55), 1.8, height=1.3)
    return sc


def egg22():
    """huevo blanco cremita, liso"""
    sc = setup()
    o = sphere((0, 0, 0.42), (0.31, 0.31, 0.42), mat("egg22", (252, 244, 228), 0.45), seg=64)
    bm = bmesh.new()  # forma de huevo: más angosto arriba
    bm.from_mesh(o.data)
    for v in bm.verts:
        if v.co.z > 0:
            f = 1 - 0.18 * v.co.z
            v.co.x *= f
            v.co.y *= f
    bm.to_mesh(o.data)
    bm.free()
    cam(sc, (0, 0, 0.42), 1.2, height=1.2)
    return sc


def bowl22():
    """bol celeste grande con la masa de jengibre adentro y una cuchara de madera apoyada"""
    sc = setup()
    Bw = mat("bowl22", (120, 190, 235), 0.3)
    r, h = 0.75, 0.48
    _cuenco(r, h, Bw)
    Ms = _mate(mat("dough22b", (205, 140, 80), 0.9), grano=0.12)
    meta("masabol22", Ms, [((0, 0, h - 0.06), (0.62, 0.62, 0.1)), ((0.15, -0.1, h + 0.02), (0.3, 0.26, 0.09)),
                           ((-0.18, 0.1, h + 0.01), (0.26, 0.22, 0.08))])
    Wd = mat("spoon22", MADERA, 0.6)
    tube([(0.1, 0.05, h + 0.05), (0.5, 0.25, h + 0.35), (0.85, 0.42, h + 0.62)], 0.035, Wd)
    sphere((0.05, 0.02, h + 0.06), (0.14, 0.1, 0.04), Wd)
    cam(sc, (0, 0, 0.45), 2.2, height=1.6)
    return sc


def dough22():
    """bollo de masa de jengibre: mate, aplastado abajo, con pliegues suaves"""
    sc = setup()
    Ms = _mate(mat("dough22", (178, 108, 55), 0.9), grano=0.16)
    meta("bollo22", Ms, [((0, 0, 0.17), (0.56, 0.49, 0.25)), ((0.2, -0.08, 0.27), (0.24, 0.22, 0.15)),
                         ((-0.22, 0.06, 0.26), (0.26, 0.24, 0.14)), ((0.02, 0.2, 0.3), (0.2, 0.18, 0.1))])
    # marca de dedo arriba (hoyito más oscuro)
    sphere((0.08, -0.12, 0.415), (0.07, 0.06, 0.02), mat("dent22", (140, 82, 40), 0.95), seg=24)
    # harina espolvoreada encima
    Fl = mat("dust22", (252, 250, 245), 0.95)
    import random as _r
    rr = _r.Random(22)
    for _ in range(34):
        a, d = rr.uniform(0, 6.28), rr.uniform(0, 0.33)
        x, y = d * math.cos(a), d * math.sin(a) * 0.9
        z = 0.2 + 0.22 * math.sqrt(max(0.0, 1 - (x / 0.58) ** 2 - (y / 0.5) ** 2)) + 0.03
        sphere((x, y, z), (0.03, 0.03, 0.008), Fl, seg=8)
    cam(sc, (0, 0, 0.22), 1.3, height=2.4)
    return sc


def dough22_man():
    """masa estirada sobre la mesa, con un hombrecito recién cortado y marcado (la galleta que va a cobrar vida)"""
    sc = setup()
    Ms = _mate(mat("doughsheet22", (215, 152, 92), 0.9), grano=0.12)
    sh = shape(_suave([(-1.0, -0.6), (-0.1, -0.7), (0.95, -0.66), (1.08, -0.05), (1.05, 0.55), (0.1, 0.68), (-0.9, 0.65), (-1.06, 0.0)], 8), Ms, depth=0.02, bevel=0.02,
               rot=(0, 0, 0), smooth=False)
    sh.location = (0, 0, 0.04)
    # el hombrecito cortado: un poco más alto que la masa, con la ranura del corte alrededor
    man = _galleta((0.0, -0.45, 0.01), 0.95, Ms, grosor=0.05, nombre="cutman22")
    sil = _suave([(x, z - 0.45) for (x, z) in _hombrecito(0.95)], 4)
    _cinta(sil, 0.012, 0.012, mat("cutline22", (150, 90, 45), 0.9), z0=0.105, name="cutline22")
    _ = man
    # el cortante rojo al costado, como recién levantado
    pts = _suave(_hombrecito(0.55), 4)
    c = _cinta([(x + 1.55, z - 0.3) for (x, z) in pts], 0.14, 0.014, mat("cutterman22", ROJO, 0.55), z0=0.0)
    _ = c
    cam(sc, (0.25, 0, 0.05), 2.9, height=4.0)
    return sc


def rollpin22():
    """palote de madera clara acostado, con mangos rojos"""
    sc = setup()
    Wd = _mate(mat("rollpin22", (225, 180, 125), 0.6), grano=0.05, escala=30)
    Rd = mat("rollhandle22", ROJO, 0.35)
    cyl((0, 0, 0.18), 0.18, 1.3, Wd, rot=(0, R(90), 0))
    for s in (-1, 1):
        cyl((s * 0.72, 0, 0.18), 0.05, 0.16, Wd, rot=(0, R(90), 0))
        o = sphere((s * 0.92, 0, 0.18), (0.2, 0.075, 0.075), Rd)
        _ = o
    cam(sc, (0, 0, 0.18), 2.3, height=1.4)
    return sc


def cutter22():
    """cortante de galletas en forma de estrella, verde"""
    sc = setup()
    pts = [(x, y) for (x, y) in star_pts(5, 0.5, 0.24)]
    _cinta(_suave(pts, 2), 0.18, 0.018, mat("cutterstar22", VERDE, 0.55))
    cam(sc, (0, 0, 0.09), 1.4, height=9.0)
    return sc


def cutter22_man():
    """cortante de galletas rojo con forma de hombrecito de jengibre"""
    sc = setup()
    pts = _suave(_hombrecito(1.0), 4)
    _cinta([(x, z - 0.5) for (x, z) in pts], 0.2, 0.02, mat("cutterman22", ROJO, 0.55))
    cam(sc, (0, 0, 0.1), 1.4, height=9.0)
    return sc


def _bandeja(m_galleta, deco=False, tag="raw"):
    Me = mat("tray22", (205, 210, 220), 0.25, metal=0.6)
    W, D = 2.5, 1.3
    box((0, 0, 0.03), (W, D, 0.06), Me, 0.03)
    for (x, y, sx, sy) in [(0, -D / 2, W, 0.05), (0, D / 2, W, 0.05), (-W / 2, 0, 0.05, D), (W / 2, 0, 0.05, D)]:
        box((x, y, 0.08), (sx, sy, 0.1), Me, 0.02)
    # papel de horno
    box((0, 0, 0.065), (W - 0.15, D - 0.15, 0.01), _mate(mat("bakepaper22", (250, 240, 220), 0.9), grano=0.03), 0.004)
    for k, (x, y, rz) in enumerate([(-0.78, -0.38, R(4)), (0.0, -0.38, R(-5)), (0.78, -0.38, R(3))]):
        _galleta((x, y, 0.07), 0.72, m_galleta, deco=deco, rot_z=rz, grosor=0.04, nombre=f"cookie{tag}{k}")
    cam(sc_actual[0], (0, 0, 0.05), 2.8, height=6.5)


sc_actual = [None]


def tray22_raw():
    """bandeja de horno metálica con papel y tres hombrecitos de masa cruda (clara)"""
    sc = setup()
    sc_actual[0] = sc
    _bandeja(_mate(mat("rawcookie22", MASA, 0.9), grano=0.12), tag="raw")
    return sc


def tray22_gold():
    """la misma bandeja con las galletas horneadas y doradas (todavía sin glaseado)"""
    sc = setup()
    sc_actual[0] = sc
    _bandeja(_mate(mat("goldcookie22", (165, 92, 40), 0.6), grano=0.12), tag="gold")
    return sc


def mitt22():
    """guante de cocina rojo acolchado con puño blanco y un copo de nieve blanco"""
    sc = setup()
    Rd = _mate(mat("mitt22", ROJO, 0.8), grano=0.18, escala=25)
    meta("guante22", Rd, [((0, 0, 0.58), (0.32, 0.16, 0.42)), ((0, 0, 0.95), (0.27, 0.14, 0.2)),
                          ((-0.33, 0, 0.62), (0.1, 0.11, 0.22), (0, R(-30), 0))])
    Wh = _mate(mat("mittcuff22", BLANCO, 0.9), grano=0.25, escala=60)
    meta("puno22", Wh, [((0, 0, 0.22), (0.27, 0.15, 0.085)), ((0, 0, 0.26), (0.26, 0.145, 0.07))])
    Sn = mat("mittflake22", BLANCO, 0.4)
    for k in range(3):
        a = R(k * 60)
        tube([(0.17 * math.cos(a), -0.17, 0.6 + 0.17 * math.sin(a)),
              (-0.17 * math.cos(a), -0.17, 0.6 - 0.17 * math.sin(a))], 0.018, Sn)
    cam(sc, (0, 0, 0.55), 1.6, height=1.4)
    return sc


def timer22():
    """reloj de cocina redondo rojo, cuadrante blanco con marquitas y aguja, perilla y hojita verde arriba"""
    sc = setup()
    Rd = mat("timer22", ROJO, 0.3)
    sphere((0, 0, 0.42), (0.42, 0.38, 0.4), Rd, seg=64)
    Wh = mat("timerdial22", BLANCO, 0.35)
    y = -0.38
    cyl((0, y + 0.02, 0.42), 0.27, 0.04, Wh, rot=(R(90), 0, 0))
    Ink = mat("timerink22", (45, 35, 55), 0.5)
    for k in range(12):
        a = R(k * 30)
        L = 0.06 if k % 3 == 0 else 0.035
        tube([(0.24 * math.sin(a), y - 0.005, 0.42 + 0.24 * math.cos(a)),
              ((0.24 - L) * math.sin(a), y - 0.005, 0.42 + (0.24 - L) * math.cos(a))], 0.008, Ink)
    tube([(0, y - 0.01, 0.42), (0.12, y - 0.01, 0.5)], 0.012, Ink)
    sphere((0, y - 0.01, 0.42), (0.025, 0.01, 0.025), Ink, seg=16)
    cyl((0, 0, 0.84), 0.06, 0.08, mat("timerknob22", (240, 240, 240), 0.3))
    Gr = mat("timerleaf22", VERDE, 0.5)
    for s in (-1, 1):
        lf = sphere((s * 0.12, 0.0, 0.82), (0.13, 0.06, 0.03), Gr)
        lf.rotation_euler = (0, s * R(-20), 0)
    cam(sc, (0, 0, 0.45), 1.3, height=1.3)
    return sc


def icing22():
    """manga de glaseado blanca (cono de tela) con boquilla plateada y un hilito de glaseado que sale"""
    sc = setup()
    Cl = _mate(mat("icingbag22", (70, 175, 105), 0.6), grano=0.03)
    meta("manga22", Cl, [((0, 0, 0.75), (0.24, 0.24, 0.3)), ((0, 0, 0.45), (0.15, 0.15, 0.25)),
                         ((0, 0, 0.22), (0.07, 0.07, 0.14)), ((0, 0, 1.06), (0.12, 0.12, 0.08))])
    torus((0, 0, 1.0), 0.13, 0.03, mat("icingtie22", ROJO, 0.4))
    cyl((0, 0, 0.09), 0.035, 0.12, mat("icingtip22", (200, 205, 215), 0.2, metal=0.7))
    Ic = mat("icing22w", BLANCO, 0.3)
    tube([(0, 0, 0.03), (0, 0, -0.05)] + [(0.06 * math.cos(k * 0.9), 0.06 * math.sin(k * 0.9), -0.08 - 0.03 * k)
                                          for k in range(8)], 0.028, Ic)
    for o in list(sc.objects):  # inclinada 45°, como cuando se decora
        if o.parent is None:
            o.matrix_world = Matrix.Rotation(R(-45), 4, "Y") @ o.matrix_world
    cam(sc, (0, 0, 0.45), 1.6, height=1.3)
    return sc


def plate22():
    """plato blanco con borde rojo y tres galletas de jengibre decoradas con glaseado y botones (para Papá Noel)"""
    sc = setup()
    Wh = mat("plate22", BLANCO, 0.25)
    cyl((0, 0, 0.03), 0.95, 0.04, Wh)
    o = cyl((0, 0, 0.065), 0.75, 0.03, Wh)
    _ = o
    torus((0, 0, 0.07), 0.93, 0.035, mat("platerim22", ROJO, 0.25))
    G = _mate(mat("goldcookie22p", HORNEADA, 0.85), grano=0.12)
    for k, (x, y, rz) in enumerate([(-0.4, -0.3, R(15)), (0.4, -0.3, R(-12)), (0.0, -0.2, R(0))]):
        _galleta((x, y, 0.08 + 0.09 * (k == 2)), 0.7, G, deco=True, rot_z=rz, nombre=f"cookiep{k}")
    cam(sc, (0, 0, 0.1), 2.2, height=2.6)
    return sc


def milk22():
    """vaso de vidrio con leche blanca, un poquito de espuma y una pajita roja y blanca"""
    sc = setup()
    Gl = mat("glass22", (215, 235, 250), 0.05, alpha=0.35)
    Mk = mat("milk22", (252, 252, 248), 0.4)
    cyl((0, 0, 0.45), 0.25, 0.9, Gl)
    cyl((0, 0, 0.38), 0.225, 0.72, Mk)
    sphere((0, 0, 0.74), (0.225, 0.225, 0.03), Mk)
    torus((0, 0, 0.9), 0.25, 0.012, Gl)
    for k in range(8):  # pajita a rayas
        z0, z1 = 0.25 + k * 0.12, 0.25 + (k + 1) * 0.12
        f = lambda z: (0.06 + (z - 0.25) * 0.12, 0.04, z)  # noqa: E731
        tube([f(z0), f(z1)], 0.03, mat(f"straw22{k % 2}", ROJO if k % 2 == 0 else BLANCO, 0.4))
    cam(sc, (0, 0, 0.5), 1.4, height=1.3)
    return sc


def recipe22():
    """tarjeta de receta cremita con borde rojo, el dibujo de una galleta de jengibre y renglones de garabatos"""
    sc = setup()
    Pa = _mate(mat("recipe22", (255, 248, 230), 0.85), grano=0.03)
    box((0, 0, 0.6), (0.9, 0.02, 1.2), mat("recipeborder22", ROJO, 0.5), 0.02)
    box((0, -0.012, 0.6), (0.82, 0.02, 1.12), Pa, 0.01)
    G = _mate(mat("goldcookie22r", HORNEADA, 0.85), grano=0.05)
    sh = shape(_hombrecito(0.42), G, depth=0.006, bevel=0.006, loc=(0, -0.03, 0.72), smooth=True)
    _ = sh
    for s in (-1, 1):
        sphere((s * 0.03, -0.045, 0.72 + 0.37), (0.012, 0.005, 0.012), mat("recipeeye22", (50, 35, 30), 0.4), seg=10)
    cols = [(90, 110, 200), (90, 110, 200), (220, 70, 80), (90, 110, 200)]
    for k in range(4):
        z = 0.5 - k * 0.1
        pts = [(-0.3 + 0.6 * j / 12, -0.03, z + 0.012 * math.sin(j * 1.7 + k)) for j in range(13)]
        tube(pts[: 13 - (3 if k % 2 else 0)], 0.007, mat(f"scribble22{k}", cols[k], 0.6))
    cam(sc, (0, 0, 0.6), 1.5, height=1.2)
    return sc


def sparkle22():
    """copo de nieve mágico que brilla: seis brazos celestes y blancos con ramitas y un halo de luz"""
    sc = setup()
    Wh = mat("sparkle22", (235, 248, 255), 0.2, emis=2.2)
    Bl = mat("sparkle22b", (140, 210, 255), 0.2, emis=1.6)
    for k in range(6):
        a = R(k * 60 + 90)
        ca, sa = math.cos(a), math.sin(a)
        tube([(0, 0, 0), (0.5 * ca, 0, 0.5 * sa)], 0.035, Wh)
        for t in (0.28, 0.42):
            for s in (-1, 1):
                b = a + s * R(45)
                tube([(t * ca, 0, t * sa), (t * ca + 0.13 * math.cos(b), 0, t * sa + 0.13 * math.sin(b))], 0.022, Bl)
        sphere((0.54 * ca, 0, 0.54 * sa), (0.05,) * 3, Wh, seg=16)
    sphere((0, 0, 0), (0.09,) * 3, Wh, seg=24)
    for o in sc.objects:  # de frente a la cámara (que mira desde −Y, un poco desde arriba)
        if o.type in ("MESH", "CURVE"):
            o.location.z += 0.7
    cam(sc, (0, 0, 0.7), 1.5, height=1.0)
    return sc


OBJS = dict(flour22=flour22, egg22=egg22, bowl22=bowl22, dough22=dough22, dough22_man=dough22_man,
            rollpin22=rollpin22, cutter22=cutter22, cutter22_man=cutter22_man, tray22_raw=tray22_raw,
            tray22_gold=tray22_gold, mitt22=mitt22, timer22=timer22, icing22=icing22, plate22=plate22,
            milk22=milk22, recipe22=recipe22, sparkle22=sparkle22)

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
