"""Objetos 3D del día 6 (invierno y ciudad), mismo estilo que objetos4.py y objetos5.py.

Muñeco de nieve, trineo, taza de chocolate, bufanda, frasco de miel, planeta Tierra, edificio y colectivo escolar.
Uso: python3 objetos6.py CARPETA_SALIDA [objeto ...]
No pisa archivos que ya existan en la carpeta.
"""
import math
import os
import random

import bpy  # noqa: F401  (carga mathutils)
from mathutils import Vector

from objetos import cam, setup
from objetos4 import meta, group, fit, R, box, deform, shine, tube, shape, rounded
from modelos import mat, sphere, cyl, torus, cone
import modelos as M


_N = 0


def _tag(base):
    """Nombre único por pieza de metaball (los que comparten nombre base se funden entre sí)."""
    global _N
    _N += 1
    return f"{base}{_N}x"


COAL = (45, 40, 50)


# ------------------------------------------------------------------ muñeco de nieve
def snowman():
    """Muñeco de nieve de tres bolas con ojos y botones de carbón, nariz de zanahoria, bufanda roja a rayas,
    gorro de lana azul con pompón y bracitos de rama."""
    sc = setup()
    Sn = mat("snowman6", (245, 250, 255), 0.55)
    Sn2 = mat("snowshade6", (215, 232, 250), 0.6)
    Co = mat("coal6", COAL, 0.6)
    # tres bolas bien separadas (se marca el pliegue entre una y otra)
    sphere((0, 0, 0.55), (0.62, 0.62, 0.56), Sn, seg=64)
    sphere((0, 0, 1.4), (0.45, 0.45, 0.42), Sn, seg=64)
    sphere((0, 0, 2.05), (0.33, 0.33, 0.32), Sn, seg=64)
    # montoncitos de nieve irregulares en la base
    for (x, y, r) in [(-0.45, -0.25, 0.22), (0.5, -0.2, 0.2), (0.1, -0.55, 0.16), (-0.1, 0.4, 0.2)]:
        sphere((x, y, 0.05), (r, r * 0.9, r * 0.45), Sn2)
    # carita: ojos de carbón grandes con brillo, boca de piedritas y cachetes
    for sx in (-1, 1):
        sphere((sx * 0.12, -0.3, 2.12), (0.055, 0.04, 0.065), Co)
        sphere((sx * 0.12 - 0.015, -0.335, 2.145), (0.016, 0.01, 0.016), mat("eyeshine6", (255, 255, 255), 0.1, emis=1.0))
        sphere((sx * 0.21, -0.26, 1.98), (0.06, 0.02, 0.04), mat("cheek", (255, 140, 160), 0.6))
    for k in range(5):
        a = R(-60 + k * 30)
        sphere((0.13 * math.sin(a), -0.31, 1.92 - 0.06 * math.cos(a)), (0.022, 0.02, 0.022), Co)
    # nariz de zanahoria apuntando a la cámara
    Or = mat("carrot", (255, 130, 30), 0.45)
    d = Vector((-0.55, -0.83, -0.05)).normalized()  # apunta adelante y un poco a la izquierda: se ve de perfil
    nose = cone((0, 0, 0), 0.085, 0.01, 0.5, Or)
    nose.rotation_mode = "QUATERNION"
    nose.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d)
    nose.location = Vector((0.0, -0.3, 2.03)) + d * 0.25
    for t in (0.12, 0.22, 0.32):  # rayitas de la zanahoria
        o = torus(tuple(Vector((0.0, -0.3, 2.03)) + d * t), 0.085 * (1 - t / 0.52) + 0.006, 0.008,
                  mat("carrotl", (220, 95, 20), 0.5))
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d)
    # botones de carbón
    for z, y in [(1.5, -0.44), (1.3, -0.45), (1.1, -0.41)]:
        sphere((0, y, z), (0.055, 0.03, 0.055), Co)
    # bufanda roja con rayas blancas: anillo en el cuello y una punta que cae
    Rd = mat("scarfred6", (235, 55, 70), 0.6)
    Wt = mat("scarfwht6", (255, 245, 235), 0.6)
    ring = torus((0, 0, 1.73), 0.36, 0.09, Rd)
    ring.scale = (1.0, 1.0, 0.85)
    for k in range(10):  # rayitas sobre el anillo
        a = R(k * 36 + 18)
        o = torus((0.37 * math.cos(a), 0.37 * math.sin(a), 1.73), 0.093, 0.025, Wt)
        o.rotation_euler = (R(90), 0, a + R(90))
    for k in range(5):  # punta que cuelga adelante, a la derecha
        z = 1.66 - k * 0.12
        box((0.22 + k * 0.012, -0.4 - k * 0.012, z), (0.2, 0.08, 0.12), Rd if k % 2 == 0 else Wt, 0.03,
            rot=(R(-12), R(8), 0))
    for j in range(4):  # flequito
        cyl((0.16 + j * 0.045 + 0.06, -0.47, 1.06), 0.013, 0.1, Rd)
    # gorro de lana azul con borde doblado y pompón amarillo
    Bl = mat("hatblue6", (60, 130, 245), 0.7)
    hat = sphere((0, 0, 2.2), (0.33, 0.33, 0.34), Bl)
    deform(hat, lambda v: Vector((v.x, v.y, max(v.z, 0.0))))
    torus((0, 0, 2.21), 0.315, 0.06, mat("hatrim6", (255, 210, 60), 0.7))
    for z in (2.33, 2.43):
        torus((0, 0, z), 0.3 - (z - 2.3) * 0.9, 0.022, mat("hatrim6", (255, 210, 60), 0.7))
    sphere((0, 0, 2.6), (0.1, 0.1, 0.1), mat("pompom6", (255, 210, 60), 0.9))
    # bracitos de rama con deditos
    Br = mat("branch6", (120, 80, 50), 0.8)
    for sx in (-1, 1):
        p0 = (sx * 0.4, -0.02, 1.45)
        p1 = (sx * 0.78, -0.05, 1.7)
        p2 = (sx * 1.0, -0.05, 1.9)
        tube([p0, p1, p2], 0.035, Br)
        tube([p1, (sx * 0.9, -0.05, 1.6)], 0.025, Br, poly=True)
        tube([p2, (sx * 1.08, -0.05, 2.0)], 0.02, Br, poly=True)
        tube([p2, (sx * 1.1, -0.05, 1.88)], 0.02, Br, poly=True)
    cam(sc, (0, 0, 1.3), 3.0, height=1.7)
    return sc


# ------------------------------------------------------------------ trineo
def sled():
    """Trineo de madera rojo (tablitas) sobre patines dorados que se enrulan adelante, con su soguita."""
    sc = setup()
    Wd = mat("sledwood6", (230, 60, 60), 0.5)
    Wd2 = mat("sledwood6b", (190, 45, 50), 0.5)
    Ru = mat("runner6", (250, 205, 70), 0.3, metal=0.3)
    L, Wd_ = 2.0, 0.9
    # tablitas del asiento (cruzadas al largo) sobre dos largueros
    for k in range(6):
        x = -0.78 + k * 0.3
        box((x, 0, 0.55), (0.22, Wd_ + 0.08, 0.07), Wd, 0.03)
    for sy in (-1, 1):
        box((0, sy * 0.36, 0.48), (1.85, 0.1, 0.09), Wd2, 0.03)
    # patines: barra al piso que sube y se enrula adelante (a la derecha)
    for sy in (-1, 1):
        y = sy * 0.45
        pts = [(-0.95, y, 0.12), (0.3, y, 0.08), (0.85, y, 0.1), (1.12, y, 0.3), (1.12, y, 0.56), (0.95, y, 0.62),
               (0.88, y, 0.48)]
        tube(pts, 0.05, Ru)
        sphere((-0.95, y, 0.12), (0.05, 0.05, 0.05), Ru)
        for px in (-0.6, 0.0, 0.55):  # paticas que unen el patín con el asiento
            cyl((px, y * 0.92, 0.3), 0.035, 0.4, Ru)
    # soguita amarilla del frente
    Rp = mat("rope6", (240, 225, 180), 0.8)
    tube([(0.95, -0.45, 0.55), (1.35, -0.35, 0.35), (1.55, 0.0, 0.15), (1.35, 0.35, 0.35), (0.95, 0.45, 0.55)],
         0.025, Rp)
    group([o for o in bpy.data.objects if o.type in ("MESH", "CURVE")], (0, 0, 0), (0, 0, R(-22)))
    cam(sc, (0, 0, 0.4), 2.6, height=2.6)
    return sc


# ------------------------------------------------------------------ taza de chocolate
def mug():
    """Taza roja de chocolate caliente con malvaviscos y tres hilitos de vapor."""
    sc = setup()
    Cu = mat("mug6", (235, 70, 80), 0.3)
    Cw = mat("mugw6", (255, 245, 235), 0.4)
    Ch = mat("choco6", (120, 65, 35), 0.25)
    body = cyl((0, 0, 0.5), 0.5, 1.0, Cu)
    deform(body, lambda v: Vector((v.x * (0.92 + 0.08 * (v.z + 0.5)), v.y * (0.92 + 0.08 * (v.z + 0.5)), v.z)))
    bv = body.modifiers.new("bev", "BEVEL")
    bv.width, bv.segments = 0.05, 4
    torus((0, 0, 1.0), 0.48, 0.045, Cu)
    cyl((0, 0, 0.95), 0.47, 0.04, Ch)
    # lunares blancos en la taza (de cara a la cámara)
    for (a, z) in [(-50, 0.35), (-20, 0.65), (15, 0.3), (-55, 0.75), (35, 0.6)]:
        x, y = 0.5 * math.sin(R(a)), -0.5 * math.cos(R(a))
        o = sphere((x * 1.0, y * 1.0, z), (0.065, 0.02, 0.065), Cw)
        o.rotation_euler = (0, 0, R(a))
    # asa
    torus((0.52, 0, 0.52), 0.24, 0.07, Cu, rot=(R(90), 0, 0))
    # malvaviscos
    for (x, y) in [(-0.15, -0.12), (0.12, -0.05), (0.0, 0.18), (-0.25, 0.12), (0.25, 0.2)]:
        o = box((x, y, 0.99), (0.15, 0.15, 0.12), mat("marsh6", (255, 235, 240), 0.6), 0.04)
        o.rotation_euler = (R(10), R(-8), R(x * 200))
    # vapor: tres cintas onduladas blancas y translúcidas
    St = mat("steam6", (255, 255, 255), 0.3, emis=0.4, alpha=0.75)
    for k, x0 in enumerate((-0.2, 0.05, 0.28)):
        pts = []
        for j in range(7):
            z = 1.02 + j * 0.14
            pts.append((x0 + 0.07 * math.sin(j * 1.3 + k * 1.5), -0.05, z))
        tube(pts, 0.04, St, radii=[1.0, 1.0, 0.95, 0.85, 0.7, 0.5, 0.3])
    shine((-0.3, -0.45, 0.7), 1.2, rot=(0, R(-20), 0))
    cam(sc, (0, 0, 0.8), 2.4, height=1.6)
    return sc


# ------------------------------------------------------------------ bufanda
def scarf():
    """Bufanda de lana a rayas (roja, blanca y verde) con el nudo y dos puntas con flecos, colgada en el aire."""
    sc = setup()
    cols = [mat("sc_r6", (235, 55, 70), 0.75), mat("sc_w6", (255, 245, 235), 0.75), mat("sc_g6", (60, 185, 110), 0.75)]
    Fr = cols[0]
    # aro (como si rodeara un cuello invisible), visto un poco desde arriba
    n = 18
    for k in range(n):
        a = k / n * 2 * math.pi
        o = box((0.42 * math.cos(a), 0.42 * math.sin(a), 1.6), (0.17, 0.16, 0.3), cols[k % 3], 0.06)
        o.rotation_euler = (0, 0, a + R(90))
    # dos puntas que caen adelante: una larga y una más corta, en tiritas de colores
    for side, (x0, ln, tilt) in enumerate([(-0.16, 9, 6), (0.2, 7, -10)]):
        for k in range(ln):
            z = 1.38 - k * 0.15
            x = x0 + math.sin(k * 0.5) * 0.03 * (1 if side else -1) + k * 0.006 * (1 if side else -1)
            box((x, -0.44 - 0.01 * k, z), (0.3, 0.1, 0.16), cols[k % 3], 0.045, rot=(R(-5), R(tilt), 0))
        zf = 1.38 - ln * 0.15 + 0.03
        for j in range(6):  # flecos
            xx = x + (-0.12 + j * 0.048)
            cyl((xx, -0.44 - 0.01 * ln, zf - 0.06), 0.018, 0.14, Fr)
            sphere((xx, -0.44 - 0.01 * ln, zf - 0.14), (0.025, 0.025, 0.025), Fr)
    # nudito donde se cruzan
    sphere((0.0, -0.45, 1.5), (0.2, 0.12, 0.16), cols[0])
    cam(sc, (0, 0, 1.0), 2.4, height=2.0)
    return sc


# ------------------------------------------------------------------ frasco de miel
def honey():
    """Frasco de miel dorada con tapa de tela a cuadros atada, etiqueta con una abejita, chorrito que cae
    y cucharón de madera al lado."""
    sc = setup()
    Gl = mat("jarglass6", (255, 200, 80), 0.05, alpha=0.45)
    Hy = mat("honey6", (255, 170, 20), 0.15, sss=0.2)
    jar = cyl((0, 0, 0.62), 0.55, 1.1, Gl)
    bv = jar.modifiers.new("bev", "BEVEL")
    bv.width, bv.segments = 0.18, 6
    hy = cyl((0, 0, 0.52), 0.5, 0.92, Hy)  # la miel llena el frasco hasta arriba
    bh = hy.modifiers.new("bev", "BEVEL")
    bh.width, bh.segments = 0.15, 6
    # cuello y tapa de madera marrón con estrías, y un moñito de cordón
    cyl((0, 0, 1.22), 0.44, 0.1, Gl)
    Lw = mat("lid6", (150, 90, 50), 0.5)
    lid = cyl((0, 0, 1.33), 0.5, 0.2, Lw)
    bl = lid.modifiers.new("bev", "BEVEL")
    bl.width, bl.segments = 0.06, 4
    for k in range(24):
        a = R(k * 15)
        box((0.5 * math.cos(a), 0.5 * math.sin(a), 1.33), (0.035, 0.035, 0.16), mat("lid6b", (120, 70, 40), 0.5), 0.01)
    torus((0, 0, 1.21), 0.47, 0.03, mat("cord6", (250, 220, 120), 0.6))
    for sx in (-1, 1):  # moñito al frente
        o = sphere((sx * 0.09, -0.49, 1.21), (0.09, 0.04, 0.05), mat("cord6", (250, 220, 120), 0.6))
        o.rotation_euler = (0, R(sx * 15), 0)
    # chorrito de miel que cae por el borde
    meta(_tag("drip"), Hy, [((0.25, -0.5, 1.12), (0.1, 0.07, 0.05)), ((0.27, -0.55, 1.0), (0.05, 0.045, 0.1)),
                            ((0.27, -0.56, 0.9), (0.065, 0.055, 0.065))])
    # etiqueta clara con forma de hexágono (panal) y una abejita
    hexa = rounded([(0.26 * math.cos(R(30 + 60 * k)), 0.26 * math.sin(R(30 + 60 * k))) for k in range(6)], 0.04)
    shape(hexa, mat("label6", (255, 248, 225), 0.6), depth=0.01, bevel=0.015, loc=(-0.05, -0.56, 0.55))
    Yb = mat("bee6", (255, 205, 40), 0.4)
    sphere((-0.05, -0.6, 0.55), (0.11, 0.035, 0.08), Yb)
    for dx in (-0.03, 0.04):
        box((-0.05 + dx, -0.63, 0.55), (0.03, 0.02, 0.15), mat("ink", COAL, 0.6), 0.01)
    for sx in (-1, 1):
        o = sphere((-0.05 + sx * 0.05, -0.62, 0.66), (0.06, 0.015, 0.04), mat("wing6", (220, 240, 255), 0.2, alpha=0.8))
        o.rotation_euler = (0, R(sx * -30), 0)
    sphere((-0.18, -0.6, 0.56), (0.05, 0.03, 0.05), mat("ink", COAL, 0.6))
    # cucharón de madera apoyado a la derecha
    Wd = mat("dipper6", (205, 135, 75), 0.55)
    tube([(0.45, -0.35, 0.05), (0.95, -0.25, 1.15)], 0.035, Wd, poly=True)
    for k in range(3):
        t = k * 0.07
        torus((0.47 + t * 0.45, -0.35 + t * 0.09, 0.09 + t), 0.1 - k * 0.012, 0.035, Hy if k == 1 else Wd,
              rot=(0, R(-25), 0))
    shine((-0.36, -0.42, 0.95), 0.8, rot=(0, R(-20), 0))
    cam(sc, (0.2, 0, 0.7), 2.4, height=1.4)
    return sc


# ------------------------------------------------------------------ planeta Tierra
def globe():
    """La Tierra: océano azul, continentes verdes con algo de desierto, hielo blanco en los polos y nubecitas."""
    sc = setup()
    Oc = mat("ocean6", (40, 120, 235), 0.25)
    Gr = mat("land6", (85, 195, 85), 0.6)
    Ds = mat("desert6", (235, 200, 110), 0.7)
    Ic = mat("ice6", (245, 250, 255), 0.5)
    Cl = mat("cloud6", (255, 255, 255), 0.6, alpha=0.9)
    Rr = 1.0
    sphere((0, 0, 0), (Rr, Rr, Rr), Oc, seg=64)

    def on(lat, lon, rr=1.0):
        la, lo = R(lat), R(lon)
        return (rr * math.cos(la) * math.sin(lo), -rr * math.cos(la) * math.cos(lo), rr * math.sin(la))

    def blob(lat, lon, sx, sz, m, rr=0.985, th=0.06):
        """Mancha apoyada sobre la esfera (elipsoide chato orientado hacia afuera)."""
        p = Vector(on(lat, lon, rr))
        o = sphere(tuple(p), (sx, th, sz), m)
        q = Vector((0, -1, 0)).rotation_difference(p.normalized())
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = q
        return o

    # continentes (vista de América: frente a la cámara)
    land = [(48, -25, 0.32, 0.22), (35, -15, 0.25, 0.2), (58, -5, 0.2, 0.12), (20, -8, 0.12, 0.14),
            (8, 5, 0.1, 0.1), (-8, 15, 0.22, 0.2), (-25, 12, 0.18, 0.2), (-42, 5, 0.1, 0.18), (-55, 2, 0.05, 0.08),
            (15, 65, 0.25, 0.3), (-10, 70, 0.22, 0.25), (40, 70, 0.3, 0.15), (68, 30, 0.2, 0.1),
            (-25, -60, 0.18, 0.12), (60, -55, 0.15, 0.1)]
    for lat, lon, sx, sz in land:
        blob(lat, lon, sx, sz, Gr)
    for lat, lon, sx, sz in [(-15, 20, 0.08, 0.08), (25, 62, 0.12, 0.1), (38, -18, 0.08, 0.06)]:
        blob(lat, lon, sx, sz, Ds, rr=1.02, th=0.04)
    sphere((0, 0, 0.93), (0.42, 0.42, 0.12), Ic)  # polos
    sphere((0, 0, -0.93), (0.42, 0.42, 0.12), Ic)
    for lat, lon, sx, sz in [(25, 25, 0.16, 0.05), (-35, -20, 0.2, 0.05), (5, -40, 0.14, 0.04), (45, 40, 0.12, 0.04)]:
        blob(lat, lon, sx, sz, Cl, rr=1.05, th=0.04)
    shine((-0.45, -0.85, 0.45), 2.0, rot=(0, R(-40), R(-25)))
    cam(sc, (0, 0, 0), 2.4, height=0.6)
    return sc


# ------------------------------------------------------------------ edificio
def building():
    """Edificio de departamentos de 6 pisos: paredes celestes, ventanas amarillas y celestes con marco blanco,
    balconcitos con plantas, puerta de entrada y tanque de agua en la terraza."""
    sc = setup()
    Wl = mat("bwall6", (130, 175, 245), 0.6)
    Ws = mat("bwalls6", (100, 145, 220), 0.6)
    Fr = mat("bframe6", (255, 255, 255), 0.4)
    Wy = mat("bwiny6", (255, 225, 110), 0.2, emis=0.5)
    Wb = mat("bwinb6", (185, 230, 255), 0.1)
    Wd, Dp, H = 1.5, 1.1, 3.4
    box((0, 0, H / 2), (Wd, Dp, H), Wl, 0.05)
    box((0, 0, H + 0.05), (Wd + 0.12, Dp + 0.12, 0.12), Ws, 0.03)  # cornisa
    box((0, 0, 0.15), (Wd + 0.06, Dp + 0.06, 0.3), Ws, 0.03)  # zócalo
    random.seed(6)
    floors = 6
    for f in range(1, floors):
        z = 0.32 + f * 0.5
        for j, x in enumerate((-0.48, 0.0, 0.48)):
            lit = random.random() < 0.45
            box((x, -Dp / 2 - 0.01, z), (0.3, 0.04, 0.32), Wy if lit else Wb, 0.03)
            box((x, -Dp / 2 - 0.035, z), (0.035, 0.03, 0.32), Fr, 0.01)
            box((x, -Dp / 2 - 0.035, z - 0.18), (0.36, 0.06, 0.04), Fr, 0.01)
        # ventanas del costado (se ven de 3/4)
        for y in (-0.25, 0.25):
            box((Wd / 2 + 0.01, y, z), (0.04, 0.26, 0.3), Wy if random.random() < 0.4 else Wb, 0.03)
        if f in (2, 4):  # balcón con baranda y macetita
            box((0.48, -Dp / 2 - 0.15, z - 0.2), (0.44, 0.28, 0.04), Fr, 0.01)
            for k in range(5):
                cyl((0.28 + k * 0.1, -Dp / 2 - 0.28, z - 0.1), 0.012, 0.18, Fr)
            box((0.48, -Dp / 2 - 0.28, z - 0.01), (0.44, 0.025, 0.025), Fr, 0.01)
            sphere((0.32, -Dp / 2 - 0.2, z - 0.08), (0.07, 0.07, 0.07), mat("bplant6", (80, 190, 80), 0.6))
            sphere((0.32, -Dp / 2 - 0.24, z - 0.04), (0.025, 0.02, 0.025), mat("flower", (255, 120, 180), 0.4))
    # entrada: puerta roja con toldo
    box((0, -Dp / 2 - 0.02, 0.33), (0.38, 0.05, 0.56), mat("bdoor6", (235, 80, 80), 0.4), 0.05)
    box((0, -Dp / 2 - 0.04, 0.33), (0.02, 0.03, 0.5), mat("bdoor6b", (200, 60, 60), 0.4), 0.01)
    box((0, -Dp / 2 - 0.12, 0.7), (0.6, 0.24, 0.05), mat("bawn6", (255, 200, 60), 0.5), 0.02, rot=(R(-12), 0, 0))
    # terraza: tanque de agua y antena
    cyl((-0.35, 0.1, H + 0.35), 0.18, 0.5, mat("btank6", (230, 235, 245), 0.4))
    sphere((-0.35, 0.1, H + 0.6), (0.18, 0.18, 0.06), mat("btank6", (230, 235, 245), 0.4))
    cyl((0.4, 0.15, H + 0.35), 0.02, 0.6, mat("bant6", (120, 120, 140), 0.4))
    sphere((0.4, 0.15, H + 0.66), (0.04, 0.04, 0.04), mat("bantl6", (255, 70, 70), 0.3, emis=1.0))
    for x in (-0.55, 0.55):  # arbustitos en la vereda
        sphere((x, -Dp / 2 - 0.2, 0.12), (0.16, 0.13, 0.13), mat("bush", (80, 190, 80), 0.6))
    cam(sc, (0, 0, 1.9), 4.0, height=2.2)
    return sc


# ------------------------------------------------------------------ colectivo escolar
def bus():
    """Colectivo escolar amarillo de frente-perfil: trompa corta, fila de ventanas, franja negra, ruedas grandes,
    faros, cartelito rojo de PARE plegado y paragolpes."""
    sc = setup()
    Yl = mat("busy6", (255, 200, 30), 0.3)
    Bk = mat("busk6", (50, 45, 55), 0.5)
    Gl = mat("busgl6", (170, 225, 255), 0.05)
    L, Wd = 3.0, 1.05
    box((-0.25, 0, 0.95), (L, Wd, 1.2), Yl, 0.16)  # caja de pasajeros
    box((1.45, 0, 0.7), (0.6, Wd - 0.06, 0.7), Yl, 0.16)  # trompa
    box((1.7, 0, 0.55), (0.18, Wd - 0.2, 0.36), mat("grill6", (230, 230, 240), 0.3, metal=0.4), 0.05)  # parrilla
    box((1.78, 0, 0.32), (0.08, Wd + 0.05, 0.12), Bk, 0.04)  # paragolpes
    box((-1.79, 0, 0.42), (0.06, Wd + 0.05, 0.12), Bk, 0.04)
    for z in (0.62, 0.82):  # franjas negras a lo largo
        box((-0.25, -Wd / 2 - 0.005, z), (L - 0.1, 0.02, 0.05), Bk, 0.01)
    # fila de ventanas con marco negro
    for k in range(6):
        x = -1.45 + k * 0.42
        box((x, -Wd / 2 - 0.01, 1.22), (0.34, 0.03, 0.36), Gl, 0.05)
        box((x, -Wd / 2 - 0.02, 1.03), (0.38, 0.02, 0.03), Bk, 0.01)
    # parabrisas y puerta
    box((1.12, -0.0, 1.25), (0.04, Wd - 0.2, 0.4), Gl, 0.05)
    box((0.98, -Wd / 2 - 0.01, 0.95), (0.3, 0.03, 0.85), Gl, 0.05)
    box((0.98, -Wd / 2 - 0.02, 0.95), (0.03, 0.02, 0.85), Bk, 0.01)
    # cartel rojo de PARE (octógono) al costado
    oct_ = rounded([(0.15 * math.cos(R(22.5 + 45 * k)), 0.15 * math.sin(R(22.5 + 45 * k))) for k in range(8)], 0.01)
    shape(oct_, mat("stop6", (235, 40, 50), 0.4), depth=0.015, bevel=0.01, loc=(0.6, -Wd / 2 - 0.04, 0.95))
    torus((0.6, -Wd / 2 - 0.07, 0.95), 0.11, 0.012, mat("stopw6", (255, 255, 255), 0.4), rot=(R(90), 0, 0))
    # faros y luces
    for y in (-0.33, 0.33):
        sphere((1.76, y, 0.75), (0.04, 0.09, 0.09), mat("hlight", (255, 240, 150), 0.1, emis=2.0))
    for x in (-1.5, -0.3, 0.9):
        sphere((x, -Wd / 2 - 0.02, 1.62), (0.06, 0.03, 0.04), mat("busl6", (255, 120, 40), 0.2, emis=1.0))
    # ruedas grandes
    for x in (-1.0, 1.2):
        for y in (-Wd / 2 - 0.02, Wd / 2 + 0.02):
            cyl((x, y, 0.3), 0.3, 0.2, mat("tire", (45, 45, 55), 0.7), rot=(R(90), 0, 0))
        cyl((x, -Wd / 2 - 0.13, 0.3), 0.15, 0.04, mat("hub", (230, 230, 240), 0.25, metal=0.5), rot=(R(90), 0, 0))
        sphere((x, -Wd / 2 - 0.155, 0.3), (0.05, 0.02, 0.05), mat("hubc", (255, 200, 40), 0.3))
    # espejo retrovisor
    cyl((1.25, -Wd / 2 - 0.1, 1.1), 0.015, 0.3, Bk)
    box((1.25, -Wd / 2 - 0.12, 1.28), (0.06, 0.04, 0.14), Bk, 0.02)
    shine((-1.1, -Wd / 2 - 0.02, 1.48), 1.4)
    cam(sc, (0, 0, 0.8), 3.8, height=1.5)
    return sc


OBJS = dict(snowman=snowman, sled=sled, mug=mug, scarf=scarf, honey=honey, globe=globe, building=building, bus=bus)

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
