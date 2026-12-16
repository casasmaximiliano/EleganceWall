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
from objetos4 import fit, R, box, shape, tube, meta, star_pts, link, ell_y
from modelos import mat, sphere, cyl, torus, cone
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
    """bolsa de harina blanca y gordita, con franja azul, una espiga dorada grande, la boca atada con un moño rojo
    y una nube de harina asomando; montoncito de harina al costado"""
    sc = setup()
    Pa = _mate(mat("paper22", (250, 248, 240), 0.7), grano=0.05, escala=40)
    W, D, H = 0.78, 0.55, 1.0
    meta("bolsa22", Pa, [((0, 0, 0.42), (0.42, 0.3, 0.42)), ((0, 0, 0.72), (0.36, 0.26, 0.3)),
                         ((0, 0, 0.2), (0.43, 0.31, 0.2))], res=0.015)
    # cuello fruncido arriba y moño rojo
    meta("cuello22", Pa, [((0, 0, 1.02), (0.16, 0.13, 0.08)), ((0, 0, 1.12), (0.24, 0.18, 0.07))], res=0.012)
    Rd = mat("flourtie22", (230, 45, 60), 0.35)
    torus((0, 0, 1.03), 0.16, 0.035, Rd)
    for s_ in (-1, 1):
        o = torus((s_ * 0.13, -0.15, 1.08), 0.08, 0.03, Rd, rot=(R(80), R(s_ * 30), 0))
        o.scale = (1.0, 0.8, 1.0)
    sphere((0, -0.15, 1.05), (0.045,) * 3, Rd)
    # harina que se escapa arriba (nube esponjosa)
    Fl = _mate(mat("flourpow22", (255, 255, 255), 0.9), grano=0.2, escala=120)
    meta("harina22", Fl, [((0, 0, 1.22), (0.2, 0.16, 0.1)), ((0.1, -0.02, 1.27), (0.12, 0.1, 0.08)),
                          ((-0.09, 0.02, 1.26), (0.11, 0.09, 0.07))])
    # franja azul con borde blanco y una espiga dorada grande al frente
    Bl = mat("flourband22", (60, 130, 230), 0.4)
    for z in (0.3, 0.62):
        torus((0, 0, z), 1.0, 0.02, Bl).scale = (0.43, 0.31, 1.0)
    Au = mat("wheat22", (255, 195, 50), 0.35)
    yf = -0.31
    tube([(0, yf - 0.03, 0.18), (0.01, yf - 0.04, 0.5), (0.04, yf - 0.03, 0.78)], 0.018, Au)
    for k in range(5):
        z = 0.45 + k * 0.07
        for s in (-1, 1):
            g = sphere((0.012 + 0.006 * k + s * 0.05, yf - 0.05, z), (0.036, 0.018, 0.06), Au, seg=16)
            g.rotation_euler = (0, s * R(-30), 0)
    sphere((0.045, yf - 0.05, 0.82), (0.03, 0.018, 0.055), Au, seg=16)
    meta("harinapiso22", Fl, [((0.55, -0.3, 0.06), (0.16, 0.14, 0.1)), ((0.66, -0.22, 0.04), (0.11, 0.1, 0.06)),
                              ((0.46, -0.4, 0.03), (0.09, 0.08, 0.05))])
    cam(sc, (0, 0, 0.6), 1.8, height=1.4)
    return sc


def egg22():
    """huevo cremita con pintitas, gordito y brillante, en una huevera roja con lunares blancos"""
    sc = setup()
    o = sphere((0, 0, 0.6), (0.31, 0.31, 0.42), mat("egg22", (250, 228, 196), 0.3), seg=64)
    bm = bmesh.new()  # forma de huevo: más angosto arriba
    bm.from_mesh(o.data)
    for v in bm.verts:
        if v.co.z > 0:
            f = 1 - 0.18 * v.co.z
            v.co.x *= f
            v.co.y *= f
    bm.to_mesh(o.data)
    bm.free()
    Eg = o.data.materials[0]  # pintitas con textura (no bolitas pegadas)
    nt = Eg.node_tree; b = nt.nodes["Principled BSDF"]
    vz = nt.nodes.new("ShaderNodeTexVoronoi"); vz.inputs["Scale"].default_value = 14.0
    rmp = nt.nodes.new("ShaderNodeValToRGB")
    rmp.color_ramp.elements[0].position = 0.06; rmp.color_ramp.elements[0].color = (0.55, 0.33, 0.2, 1)
    rmp.color_ramp.elements[1].position = 0.09; rmp.color_ramp.elements[1].color = (0.95, 0.77, 0.55, 1)
    nt.links.new(vz.outputs["Distance"], rmp.inputs["Fac"]); nt.links.new(rmp.outputs["Color"], b.inputs["Base Color"])
    Rd = mat("eggcup22", ROJO, 0.3)
    antes = set(sc.objects)
    _cuenco(0.3, 0.3, Rd, grosor=0.04)
    for ob in set(sc.objects) - antes:
        ob.location.z += 0.2
    cyl((0, 0, 0.11), 0.12, 0.2, Rd)
    cyl((0, 0, 0.03), 0.24, 0.06, Rd)
    torus((0, 0, 0.5), 0.28, 0.03, mat("eggcuprim22", BLANCO, 0.3))
    Dt = mat("eggcupdot22", BLANCO, 0.35)
    for k in range(5):
        a = R(-90 + (k - 2) * 32)
        sphere((0.27 * math.cos(a), 0.27 * math.sin(a), 0.36), (0.035, 0.012, 0.035), Dt, seg=12).rotation_euler = (0, 0, a + R(90))
    cam(sc, (0, 0, 0.5), 1.4, height=1.2)
    return sc


def bowl22():
    """bol rojo brillante con lunares blancos (como los regalos), borde blanco grueso, masa de jengibre bien redonda
    adentro y una cuchara de madera gordita"""
    sc = setup()
    Bw = mat("bowl22", (235, 60, 75), 0.3)
    r, h = 0.78, 0.55
    _cuenco(r, h, Bw, grosor=0.07)
    torus((0, 0, h), r - 0.035, 0.07, mat("bowlrim22", BLANCO, 0.3))
    cyl((0, 0, 0.04), 0.36, 0.08, mat("bowlfoot22", BLANCO, 0.3))
    Dt = mat("bowldot22", BLANCO, 0.35)
    for k in range(9):  # lunares en la panza del bol (los de adelante se ven)
        a = R(-90 + (k - 4) * 26)
        for zz, rr in ((0.24, 0.7), (0.42, 0.775)):
            if (k + (zz > 0.3)) % 2:
                continue
            x, y = rr * math.cos(a), rr * math.sin(a)
            o = sphere((x, y, zz), (0.07, 0.02, 0.07), Dt, seg=20)
            o.rotation_euler = (0, 0, a + R(90))
    Ms = _mate(mat("dough22b", (190, 118, 60), 0.85), grano=0.14)
    meta("masabol22", Ms, [((0, 0, h - 0.04), (0.66, 0.66, 0.1)), ((0.05, -0.05, h + 0.08), (0.42, 0.38, 0.17)),
                           ((-0.2, 0.12, h + 0.05), (0.24, 0.2, 0.1))])
    Wd = mat("spoon22", (220, 160, 95), 0.5)
    tube([(0.12, 0.08, h + 0.12), (0.5, 0.28, h + 0.45), (0.85, 0.45, h + 0.78)], 0.05, Wd)
    o = sphere((0.08, 0.05, h + 0.1), (0.17, 0.12, 0.06), Wd)
    o.rotation_euler = (0, R(-35), R(25))
    sphere((0.88, 0.47, h + 0.82), (0.06,) * 3, Wd)
    cam(sc, (0, 0, 0.5), 2.2, height=1.8)
    return sc


def dough22():
    """bollo de masa de jengibre (mismo tono que la masa estirada): alto y abombado, con huella de dedo, un pliegue
    y harina espolvoreada encima y alrededor, sobre la mesa"""
    sc = setup()
    Ms = _mate(mat("dough22", (215, 152, 92), 0.85), grano=0.14)
    meta("bollo22", Ms, [((0, 0, 0.3), (0.5, 0.45, 0.32)), ((0.16, -0.06, 0.42), (0.26, 0.24, 0.22)),
                         ((-0.18, 0.05, 0.4), (0.27, 0.25, 0.2)), ((0.0, 0.0, 0.1), (0.5, 0.45, 0.1))])
    Dk = mat("dent22", (175, 112, 60), 0.95)
    sphere((0.16, -0.1, 0.63), (0.07, 0.065, 0.025), Dk, seg=24)  # huella de dedo
    Fl = mat("dust22", (252, 250, 245), 0.95)
    import random as _r
    rr = _r.Random(22)
    for _ in range(30):  # harina arriba
        a, d = rr.uniform(0, 6.28), rr.uniform(0, 0.28)
        x, y = d * math.cos(a), d * math.sin(a) * 0.9
        sphere((x, y, 0.66 - 0.6 * d * d), (0.03, 0.03, 0.008), Fl, seg=8)
    for _ in range(40):  # harina en la mesa, alrededor
        a, d = rr.uniform(0, 6.28), rr.uniform(0.6, 0.95)
        sphere((d * math.cos(a), d * math.sin(a) * 0.8, 0.005), (0.04, 0.04, 0.008), Fl, seg=8)
    meta("harinamesa22", Fl, [((0.7, -0.35, 0.02), (0.18, 0.14, 0.05)), ((-0.65, -0.4, 0.015), (0.13, 0.1, 0.04))])
    cam(sc, (0, 0, 0.3), 1.6, height=2.0)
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
    pts = _suave(_hombrecito(1.0), 4)  # cortante grande, apoyado inclinado sobre el borde de la masa
    c = _cinta([(x, z - 0.5) for (x, z) in pts], 0.2, 0.022, mat("cutterman22", ROJO, 0.35), z0=0.0)
    c.location = (1.2, 0.05, 0.24)
    c.rotation_euler = (0, R(-14), R(-20))
    cam(sc, (0.35, 0, 0.05), 3.2, height=4.0)
    return sc


def rollpin22():
    """palote de madera gordito con vetas, mangos rojos brillantes con anillos blancos y harina pegada"""
    sc = setup()
    Wd = mat("rollpin22", (232, 182, 120), 0.5)
    nt = Wd.node_tree; b = nt.nodes["Principled BSDF"]  # vetas suaves de la madera
    wv = nt.nodes.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value = 3.0
    wv.inputs["Distortion"].default_value = 4.0
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"
    mx.inputs[6].default_value = (0.8, 0.5, 0.24, 1); mx.inputs[7].default_value = (0.72, 0.43, 0.19, 1)
    nt.links.new(wv.outputs["Fac"], mx.inputs[0]); nt.links.new(mx.outputs[2], b.inputs["Base Color"])
    Rd = mat("rollhandle22", ROJO, 0.25)
    Wh = mat("rollring22", BLANCO, 0.3)
    cyl((0, 0, 0.26), 0.26, 1.4, Wd, rot=(0, R(90), 0))
    for s in (-1, 1):
        torus((s * 0.7, 0, 0.26), 0.25, 0.03, Wd, rot=(0, R(90), 0))
        cyl((s * 0.8, 0, 0.26), 0.07, 0.2, Wd, rot=(0, R(90), 0))
        sphere((s * 1.04, 0, 0.26), (0.22, 0.12, 0.12), Rd, seg=32)
        torus((s * 0.88, 0, 0.26), 0.1, 0.025, Wh, rot=(0, R(90), 0))
    Fl = mat("rollflour22", (252, 250, 245), 0.95)
    import random as _r
    rr = _r.Random(3)
    for _ in range(22):
        x, a = rr.uniform(-0.6, 0.6), rr.uniform(R(200), R(300))
        sphere((x, 0.255 * math.cos(a) * -1 * 0 + 0.26 * math.cos(a), 0.26 + 0.26 * math.sin(a) * -1),
               (0.035, 0.035, 0.012), Fl, seg=8)
    cam(sc, (0, 0, 0.26), 2.6, height=1.6)
    return sc


def cutter22():
    """cortante de galletas en forma de estrella, amarillo brillante, visto desde arriba, con una estrella de masa
    recién cortada al lado"""
    sc = setup()
    pts = [(x, y) for (x, y) in star_pts(5, 0.55, 0.26)]
    _cinta(_suave(pts, 2), 0.2, 0.026, mat("cutterstar22", (255, 190, 30), 0.3))
    Ms = _mate(mat("starcookie22", (215, 152, 92), 0.85), grano=0.12)
    shape(_suave([(x * 0.8, y * 0.8) for (x, y) in star_pts(5, 0.55, 0.24)], 2), Ms, depth=0.035, bevel=0.035,
          loc=(1.05, -0.3, 0.0), rot=(0, 0, R(15)), smooth=True)
    cam(sc, (0.5, -0.15, 0.1), 2.1, height=5.0)
    return sc


def cutter22_man():
    """cortante de galletas rojo con forma de hombrecito de jengibre"""
    sc = setup()
    pts = _suave(_hombrecito(1.0), 4)
    _cinta([(x, z - 0.5) for (x, z) in pts], 0.2, 0.02, mat("cutterman22", ROJO, 0.55))
    cam(sc, (0, 0, 0.1), 1.4, height=9.0)
    return sc


def _bandeja(m_galleta, deco=False, tag="raw"):
    Me = mat("tray22", (215, 220, 230), 0.22, metal=0.6)
    W, D = 2.5, 1.35
    box((0, 0, 0.04), (W, D, 0.08), Me, 0.04)
    for (x, y, sx, sy) in [(0, -D / 2, W, 0.08), (0, D / 2, W, 0.08), (-W / 2, 0, 0.08, D), (W / 2, 0, 0.08, D)]:
        box((x, y, 0.1), (sx, sy, 0.14), Me, 0.04)
    for s_ in (-1, 1):  # asas rojas
        tube([(s_ * (W / 2 + 0.02), -0.3, 0.14), (s_ * (W / 2 + 0.22), -0.25, 0.16), (s_ * (W / 2 + 0.22), 0.25, 0.16),
              (s_ * (W / 2 + 0.02), 0.3, 0.14)], 0.045, mat("trayhandle22", (230, 50, 65), 0.35))
    # papel de horno con cuadritos
    box((0, 0, 0.085), (W - 0.18, D - 0.18, 0.012), _mate(mat("bakepaper22", (255, 245, 225), 0.85), grano=0.03), 0.004)
    for k, (x, y, rz) in enumerate([(-0.8, -0.38, R(6)), (0.0, -0.36, R(-6)), (0.8, -0.38, R(4))]):
        _galleta((x, y, 0.09), 0.74, m_galleta, deco=deco, rot_z=rz, grosor=0.06, nombre=f"cookie{tag}{k}")
    cam(sc_actual[0], (0, 0, 0.05), 2.9, height=5.0)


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
    """guante de cocina rojo acolchado con lunares blancos, copo de nieve, puño blanco esponjoso y una tirita verde
    para colgarlo"""
    sc = setup()
    Rd = mat("mitt22", (230, 40, 55), 0.55)
    meta("guante22", Rd, [((0, 0, 0.58), (0.33, 0.17, 0.42)), ((0, 0, 0.95), (0.28, 0.15, 0.2)),
                          ((-0.34, 0, 0.62), (0.11, 0.12, 0.23), (0, R(-30), 0))], res=0.015)
    Wh = _mate(mat("mittcuff22", BLANCO, 0.9), grano=0.3, escala=60)
    meta("puno22", Wh, [((0, 0, 0.22), (0.3, 0.18, 0.1)), ((0, 0, 0.27), (0.29, 0.17, 0.08))])
    Dt = mat("mittdot22", BLANCO, 0.4)
    for (x, z) in [(-0.16, 0.95), (0.17, 0.9), (0.2, 0.42), (-0.2, 0.4), (0.02, 1.08)]:
        sphere((x, ell_y((0, 0, 0.58), (0.33, 0.17, 0.42), x, z) - 0.005, z), (0.04, 0.012, 0.04), Dt, seg=16)
    Sn = mat("mittflake22", BLANCO, 0.35)
    for k in range(3):
        a = R(k * 60 + 90)
        p0 = (0.16 * math.cos(a), -0.18, 0.66 + 0.16 * math.sin(a))
        p1 = (-0.16 * math.cos(a), -0.18, 0.66 - 0.16 * math.sin(a))
        tube([p0, p1], 0.022, Sn)
        for p in (p0, p1):
            sphere(p, (0.035,) * 3, Sn, seg=12)
    torus((0.12, 0.0, 1.17), 0.09, 0.025, mat("mittloop22", (60, 170, 90), 0.4), rot=(R(90), 0, 0))
    cam(sc, (0, 0, 0.6), 1.6, height=1.4)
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
    """manga de glaseado a rayas rojas y blancas (como un bastón de caramelo), boquilla plateada y un rulo de
    glaseado blanco brillante que sale; inclinada como cuando se decora"""
    sc = setup()
    import invitados as I
    Cl = I.stripes_mat("icingbag22", (235, 50, 65), (255, 255, 255), freq=22.0, rough=0.4, split=0.5)
    meta("manga22", Cl, [((0, 0, 0.75), (0.25, 0.25, 0.3)), ((0, 0, 0.45), (0.16, 0.16, 0.25)),
                         ((0, 0, 0.22), (0.075, 0.075, 0.14)), ((0, 0, 1.06), (0.13, 0.13, 0.08))], res=0.012)
    torus((0, 0, 1.0), 0.135, 0.035, mat("icingtie22", (60, 170, 90), 0.4))
    cone((0, 0, 0.09), 0.06, 0.02, 0.16, mat("icingtip22", (210, 215, 225), 0.2, metal=0.8))
    Ic = mat("icing22w", BLANCO, 0.15)
    # una gota gorda de glaseado colgando de la punta (no un hilo que parezca una letra)
    meta("gota22", Ic, [((0, 0, -0.01), (0.03, 0.03, 0.05)), ((0, 0, -0.07), (0.048, 0.048, 0.048))], res=0.006)
    for o in list(sc.objects):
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
    """vaso de leche gordito: vidrio con borde grueso y brillo, leche con espuma, pajita a rayas doblada """
    sc = setup()
    Gl = mat("glass22", (215, 235, 250), 0.05, alpha=0.3)
    Mk = mat("milk22", (255, 255, 252), 0.35)
    cyl((0, 0, 0.45), 0.3, 0.9, Gl)
    cyl((0, 0, 0.39), 0.275, 0.74, Mk)
    meta("espuma22", Mk, [((0, 0, 0.77), (0.27, 0.27, 0.04)), ((0.08, 0.05, 0.79), (0.1, 0.1, 0.04)),
                          ((-0.1, -0.06, 0.79), (0.09, 0.09, 0.035))])
    torus((0, 0, 0.9), 0.3, 0.022, mat("glassrim22", (230, 245, 255), 0.05, alpha=0.6))
    cyl((0, 0, 0.03), 0.3, 0.06, mat("glassbase22", (220, 240, 255), 0.05, alpha=0.5))
    sphere((-0.15, -0.26, 0.55), (0.03, 0.01, 0.2), mat("glint22", BLANCO, 0.1, emis=1.2), seg=16)  # brillo
    pts = [(0.08, 0.05, 0.2), (0.1, 0.05, 0.85), (0.14, 0.05, 1.08), (0.32, 0.05, 1.16)]
    for k in range(3):
        tube(pts[k:k + 2], 0.035, mat(f"straw22{k % 2}", (230, 45, 60) if k % 2 == 0 else BLANCO, 0.35))
    cam(sc, (0, 0, 0.5), 1.4, height=1.3)
    return sc


def recipe22():
    """tarjeta de receta cremita con borde de cuadritos rojos, ramito de acebo, dibujo grande de una galleta de
    jengibre decorada y renglones de garabatos de colores"""
    sc = setup()
    Pa = _mate(mat("recipe22", (255, 248, 230), 0.8), grano=0.03)
    box((0, 0, 0.62), (0.96, 0.04, 1.26), mat("recipeborder22", ROJO, 0.4), 0.04)
    box((0, -0.025, 0.62), (0.84, 0.02, 1.14), Pa, 0.01)
    Wh = mat("recipechk22", BLANCO, 0.4)
    for k in range(12):  # cuadritos blancos en el borde
        for (x, z) in [(-0.45 + k * 0.082, 1.22), (-0.45 + k * 0.082, 0.02)]:
            if k % 2 == 0:
                box((x, -0.022, z), (0.04, 0.01, 0.04), Wh, 0.005)
    G = _mate(mat("goldcookie22r", HORNEADA, 0.8), grano=0.05)
    shape(_hombrecito(0.5), G, depth=0.012, bevel=0.012, loc=(0, -0.04, 0.66), rot=(R(90), 0, 0), smooth=True)
    Ic = mat("recipeicing22", BLANCO, 0.3)
    for s in (-1, 1):
        sphere((s * 0.035, -0.07, 0.66 + 0.44), (0.016, 0.008, 0.016), mat("recipeeye22", (50, 35, 30), 0.4), seg=10)
    for k, col in enumerate([ROJO, VERDE]):
        sphere((0, -0.07, 0.66 + 0.29 - 0.08 * k), (0.022, 0.008, 0.022), mat(f"recipebtn22{k}", col, 0.3), seg=12)
    tube([(-0.05, -0.07, 1.06), (0, -0.07, 1.045), (0.05, -0.07, 1.06)], 0.008, Ic)
    cols = [(70, 120, 220), (230, 70, 90), (50, 165, 90), (70, 120, 220)]
    for k in range(4):
        z = 0.53 - k * 0.11
        sphere((-0.33, -0.04, z), (0.018, 0.006, 0.018), mat(f"scribdot22{k}", cols[k], 0.4), seg=10)
        pts = [(-0.27 + 0.6 * j / 12, -0.04, z + 0.014 * math.sin(j * 1.7 + k)) for j in range(13)]
        tube(pts[: 13 - (3 if k % 2 else 0)], 0.009, mat(f"scribble22{k}", cols[k], 0.5))
    Gr = mat("holly22", (40, 160, 80), 0.35)
    for s in (-1, 1):  # acebo en la esquina
        sphere((0.36 + s * 0.07, -0.05, 1.18 + 0.03 * s), (0.09, 0.012, 0.045), Gr, seg=20).rotation_euler = (0, s * R(30), 0)
    for (dx, dz) in [(0, 0), (0.04, -0.03), (-0.03, -0.035)]:
        sphere((0.36 + dx, -0.07, 1.14 + dz), (0.03,) * 3, mat("hollyberry22", ROJO, 0.2), seg=12)
    cam(sc, (0, 0, 0.62), 1.55, height=1.2)
    return sc


def sparkle22():
    """copo de nieve mágico: brazos gorditos celestes y lilas con volumen, centro dorado, halo suave y
    estrellitas doradas alrededor"""
    sc = setup()
    Wh = mat("sparkle22", (200, 235, 255), 0.25, emis=0.35)
    Bl = mat("sparkle22b", (170, 150, 255), 0.25, emis=0.3)
    Au = mat("sparkle22au", (255, 205, 60), 0.25, emis=0.5)
    for k in range(6):
        a = R(k * 60 + 90)
        ca, sa = math.cos(a), math.sin(a)
        tube([(0, 0, 0), (0.5 * ca, 0, 0.5 * sa)], 0.055, Wh)
        for t in (0.26, 0.4):
            for s_ in (-1, 1):
                b = a + s_ * R(45)
                tube([(t * ca, 0, t * sa), (t * ca + 0.14 * math.cos(b), 0, t * sa + 0.14 * math.sin(b))], 0.035, Bl)
        sphere((0.55 * ca, 0, 0.55 * sa), (0.07,) * 3, Wh, seg=20)
    sphere((0, -0.02, 0), (0.13,) * 3, Au, seg=32)
    # resplandor que se desvanece hacia afuera: discos apilados muy transparentes (más denso en el centro)
    halo = mat("sparkle22halo", (215, 238, 255), 0.5, emis=0.5, alpha=0.028)
    for k in range(20):
        r = 0.2 + 0.028 * k
        sphere((0, 0.06 + 0.002 * k, 0), (r, 0.001, r), halo, seg=64)
    for (x, z, r) in [(0.72, 0.5, 0.11), (-0.7, -0.45, 0.09), (-0.6, 0.62, 0.07)]:
        shape(star_pts(5, r, r * 0.45), Au, depth=0.02, bevel=0.02, loc=(x, -0.05, z), smooth=False)
    for o in sc.objects:  # de frente a la cámara (que mira desde -Y, un poco desde arriba)
        if o.type in ("MESH", "CURVE", "META"):
            o.location.z += 0.8
    cam(sc, (0, 0, 0.8), 1.8, height=1.0)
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
