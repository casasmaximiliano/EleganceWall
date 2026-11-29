"""Más objetos 3D para los bloques de la biblioteca (mismo estilo que objetos4.py).

Uso: python3 objetos5.py CARPETA_SALIDA [objeto ...]
No pisa archivos que ya existan en la carpeta.
"""
import math
import os

import bpy  # noqa: F401  (carga mathutils)
from mathutils import Vector

from objetos import cam, setup
from objetos4 import meta, group, fit, R, box, deform, shine
from modelos import mat, sphere, cyl, torus, cone
import modelos as M


_N = 0


def _seahorse(s=1.0, loc=(0, 0, 0), body=(255, 170, 50), belly=(255, 230, 150), fin=(255, 120, 160), baby=False):
    """Caballito de mar de juguete: cabeza con hocico, panza redonda, cola enrulada, aleta y crestita."""
    B = mat("sh_b%s" % (body,), body, 0.35)
    L = mat("sh_l%s" % (belly,), belly, 0.4)
    F = mat("sh_f%s" % (fin,), fin, 0.3, alpha=0.9)
    global _N
    _N += 1
    tag = f"sh{_N}x"  # los metaballs con el mismo nombre base se funden entre sí: cada caballito con el suyo
    el = []
    # cuerpo: cabeza arriba, cuello curvo hacia atrás (+x), panza redonda adelante y cola fina que se enrula
    spine = [(0.0, 1.58, 0.22), (0.1, 1.42, 0.17), (0.16, 1.26, 0.15), (0.1, 1.08, 0.2), (0.0, 0.88, 0.25),
             (0.02, 0.66, 0.23), (0.1, 0.46, 0.16), (0.16, 0.3, 0.12), (0.18, 0.16, 0.1)]
    for x, z, r in spine:
        el.append(((x, 0, z), (r, r * 0.8, r)))
    # cola enrulada hacia adelante (espiral que se achica)
    cx, cz = 0.04, 0.02
    for k in range(11):
        a = R(10 - k * 36)
        rr = 0.15 * (1 - k / 16)
        el.append(((cx + rr * math.cos(a), 0, cz + rr * math.sin(a)), (0.075 - k * 0.004,) * 3))
    # hocico: tubito largo hacia la izquierda con la puntita ensanchada
    el.append(((-0.24, -0.02, 1.52), (0.2, 0.07, 0.065), (0, R(12), 0)))
    el.append(((-0.44, -0.02, 1.48), (0.055, 0.075, 0.075)))
    parts = [meta(tag + "b", B, el)]
    # panza clara con anillitos
    parts.append(meta(tag + "l", L, [((-0.1, -0.06, z), (0.17, 0.17, 0.17)) for z in (0.95, 0.78, 0.6)]))
    Ld = mat("sh_d%s" % (belly,), tuple(int(c * 0.85) for c in belly), 0.45)
    if not baby:
        # borde de la bolsita: un labio grueso y suave del color de la panza, apenas más oscuro
        parts.append(meta(tag + "p", Ld, [((-0.13, -0.1, 1.08), (0.16, 0.1, 0.035), (R(-10), 0, R(-5)))]))
        # un bebé asomando de la bolsita (cabecita, ojitos y cresta): «el papá lleva a los bebés»
        BB = mat("sh_bb", (120, 200, 255), 0.35)
        parts.append(meta(tag + "k", BB, [((-0.14, -0.12, 1.15), (0.075, 0.065, 0.07)),
                                           ((-0.23, -0.13, 1.16), (0.06, 0.03, 0.028), (0, R(10), 0))]))
        for sx in (-1, 1):
            parts += M.eye(-0.13 + sx * 0.035, -0.18, 1.17, 0.03, (60, 40, 30), False, BB)
        for k, x in enumerate((-0.15, -0.11)):
            parts.append(sphere((x, -0.1, 1.23 - k * 0.01), (0.018, 0.015, 0.03), mat("sh_bf", (150, 120, 255), 0.3)))
    # aleta del lomo: un abanico con nervaduras suaves
    parts.append(sphere((0.33, 0.02, 0.8), (0.13, 0.022, 0.2), F))
    for k in range(5):
        a = R(-50 + k * 25)
        o = sphere((0.29 + 0.09 * math.cos(a), 0.0, 0.8 + 0.12 * math.sin(a)), (0.11, 0.03, 0.013),
                   mat("sh_r%s" % (fin,), tuple(int(c * 0.82) for c in fin), 0.3))
        o.rotation_euler = (0, -a, 0)
        parts.append(o)
    for k, (x, z) in enumerate([(0.02, 1.8), (0.13, 1.76), (0.21, 1.66)]):
        parts.append(sphere((x, 0, z), (0.06, 0.05, 0.1 - k * 0.015), F))
    # carita de frente (ojo grande y sonrisa); la cámara lo ve de 3/4
    for sx in (-1, 1):
        parts += M.eye(-0.04 + sx * 0.11, -0.17, 1.63, 0.095, (60, 40, 30), False, B)
    parts.append(M.mouth(-0.06, -0.2, 1.47, 0.09, False))  # sonrisita corta al pie del hocico
    for sx in (-1, 1):
        parts.append(sphere((-0.04 + sx * 0.19, -0.18, 1.52), (0.045, 0.02, 0.03), mat("cheek", (255, 140, 160), 0.6)))
    return group(parts, loc, (0, 0, R(-18)), s)


def seahorse():
    """El papá caballito de mar con su bolsita y dos bebés que salen nadando."""
    sc = setup()
    _seahorse(1.0, (0, 0, 0))
    _seahorse(0.4, (-0.75, -0.1, 1.05), body=(120, 200, 255), belly=(220, 245, 255), fin=(150, 120, 255), baby=True)
    _seahorse(0.34, (-0.6, -0.1, 0.35), body=(255, 140, 190), belly=(255, 225, 240), fin=(255, 190, 80), baby=True)
    for (x, z, r) in [(-0.45, 1.8, 0.045), (-0.35, 1.98, 0.03), (-0.95, 1.85, 0.035)]:  # burbujitas
        sphere((x, -0.1, z), (r, r, r), mat("bub", (200, 235, 255), 0.05, alpha=0.6))
    cam(sc, (0, 0, 0.9), 2.6, height=1.0)
    return sc


# ------------------------------------------------------------------ día 5: ventana, huellas, reloj de arena, lupa, sombrero
def _tag(base):
    """Nombre único por pieza de metaball (los que comparten nombre base se funden entre sí)."""
    global _N
    _N += 1
    return f"{base}{_N}x"


def window():
    """Ventana de madera con cuatro vidrios celestes, cortinas rosadas atadas y alféizar con una macetita."""
    sc = setup()
    Wd = mat("winwood", (205, 130, 75), 0.5)
    Wd2 = mat("winwood2", (175, 105, 60), 0.5)
    G = mat("winglass", (165, 215, 255), 0.08)
    G2 = mat("winglass2", (205, 235, 255), 0.08)
    cz, w, h = 0.95, 1.3, 1.4
    box((0, 0.03, cz), (w, 0.04, h), G)
    box((0, 0.02, cz + h * 0.22), (w, 0.03, h * 0.5), G2)  # el cielo más claro arriba
    for x in (-w / 2, w / 2):  # marco
        box((x, -0.02, cz), (0.14, 0.14, h + 0.14), Wd, 0.04)
    for z in (cz - h / 2, cz + h / 2):
        box((0, -0.02, z), (w + 0.14, 0.14, 0.14), Wd, 0.04)
    box((0, -0.04, cz), (0.08, 0.08, h), Wd2, 0.03)  # cruz del medio
    box((0, -0.04, cz), (w, 0.08, 0.08), Wd2, 0.03)
    for px, pz in [(-1, 1), (1, 1), (-1, -1), (1, -1)]:  # brillos en diagonal en cada vidrio
        x0, z0 = px * w / 4, cz + pz * h / 4
        box((x0 - 0.08, -0.01, z0 + 0.05), (0.06, 0.01, 0.34), mat("winshine", (255, 255, 255), 0.1, emis=0.6, alpha=0.8), 0.02, rot=(0, R(35), 0))
        box((x0 + 0.04, -0.01, z0 + 0.1), (0.03, 0.01, 0.18), mat("winshine", (255, 255, 255), 0.1, emis=0.6, alpha=0.8), 0.01, rot=(0, R(35), 0))
    box((0, -0.16, cz - h / 2 - 0.1), (w + 0.4, 0.38, 0.1), Wd, 0.04)  # alféizar
    # macetita con una flor
    cyl((0.38, -0.2, cz - h / 2 - 0.0), 0.11, 0.18, mat("pot", (230, 110, 70), 0.5))
    torus((0.38, -0.2, cz - h / 2 + 0.09), 0.11, 0.025, mat("pot", (230, 110, 70), 0.5))
    cyl((0.38, -0.2, cz - h / 2 + 0.2), 0.012, 0.22, mat("stem", (70, 170, 70), 0.5))
    for k in range(5):
        a = k / 5 * 2 * math.pi
        sphere((0.38 + 0.06 * math.cos(a), -0.24, cz - h / 2 + 0.33 + 0.06 * math.sin(a)), (0.05, 0.02, 0.05), mat("petal", (255, 220, 60), 0.4))
    sphere((0.38, -0.26, cz - h / 2 + 0.33), (0.035, 0.02, 0.035), mat("fcenter", (240, 120, 50), 0.4))
    # barral y cortinas con pliegues, atadas a media altura
    Pk = mat("curtain", (255, 135, 175), 0.6)
    top = cz + h / 2 + 0.17
    cyl((0, -0.14, top), 0.03, w + 0.75, mat("rod", (240, 190, 60), 0.3, metal=0.5), rot=(0, R(90), 0))
    for s in (-1, 1):
        sphere((s * (w / 2 + 0.38), -0.14, top), (0.06, 0.06, 0.06), mat("rod", (240, 190, 60), 0.3, metal=0.5))
        el = []
        for k in range(16):
            t = k / 15
            z = top - 0.05 - t * (h + 0.2)
            wid = 0.26 * (1 - 0.65 * math.exp(-((t - 0.55) / 0.12) ** 2))  # cintura donde va el lazo
            x = s * (w / 2 + 0.12 - 0.1 * math.exp(-((t - 0.55) / 0.2) ** 2))
            for j in (-1, 0, 1):  # tres pliegues
                el.append(((x + j * wid * 0.6, -0.16 + abs(j) * 0.03, z), (wid * 0.45, 0.07, 0.1)))
        meta(_tag("curt"), Pk, el, res=0.025)
        tie = torus((s * (w / 2 + 0.02), -0.15, top - 0.05 - 0.55 * (h + 0.2)), 0.11, 0.035, mat("tie", (255, 210, 70), 0.4))
        tie.scale = (1.0, 0.75, 1.0)  # lazo horizontal que abraza la cortina
    cam(sc, (0, 0, cz), 2.4, height=1.3)
    return sc


def _foot(m, mirror=1, th=0.05, k=1.0):
    """Huella de pie de nene: planta con talón y empeine (metaball) y cinco deditos. th = grosor, k = escala."""
    el = [((0.0, 0, -0.3 * k), (0.16 * k, th, 0.19 * k)), ((0.03 * mirror * k, 0, 0.0), (0.15 * k, th, 0.2 * k)),
          ((0.05 * mirror * k, 0, 0.18 * k), (0.22 * k, th, 0.17 * k))]
    parts = [meta(_tag("foot"), m, el)]
    toes = [(-0.17, 0.42, 0.085), (-0.04, 0.46, 0.07), (0.07, 0.44, 0.06), (0.16, 0.39, 0.052), (0.23, 0.32, 0.045)]
    for x, z, r in toes:
        parts.append(sphere((x * mirror * k, 0, z * k), (r * k, th, r * 1.1 * k), m))
    return parts


def footprints():
    """Rastro de cuatro huellas de pie (izquierda, derecha, izquierda, derecha) marcadas en el barro, que se alejan.
    Cada huella es una marca chata oscura con un bordecito de arena más clara alrededor, vista desde unos 45°."""
    sc = setup()
    Md = mat("footmud", (105, 68, 42), 0.75)
    Rim = mat("footrim", (200, 150, 95), 0.8)
    for n in range(4):
        mirror = -1 if n % 2 == 0 else 1  # izquierdo, derecho, izquierdo...
        x = -0.28 if mirror == -1 else 0.28
        yaw = R(6) if mirror == -1 else R(-6)
        loc = (x, n * 1.05, 0.0)
        group(_foot(Md, mirror, th=0.025), loc, (R(-90), 0, yaw))
        group(_foot(Rim, mirror, th=0.018, k=1.13), (x + 0.0, n * 1.05 - 0.015, -0.02), (R(-90), 0, yaw))
    cam(sc, (0, 1.6, 0), 4.5, height=6.2)  # cámara a ~45° desde arriba
    return sc


def hourglass():
    """Reloj de arena: tapas y columnas de madera, vidrio transparente y arena amarilla que cae."""
    sc = setup()
    Wd = mat("hgwood", (205, 125, 70), 0.45)
    Wd2 = mat("hgwood2", (170, 100, 55), 0.45)
    G = mat("hgglass", (200, 235, 255), 0.05, alpha=0.18)
    Sd = mat("hgsand", (255, 175, 25), 0.55)
    for z in (0.09, 1.71):
        cyl((0, 0, z), 0.58, 0.14, Wd)
        for dz in (-0.07, 0.07):
            torus((0, 0, z + dz), 0.56, 0.035, Wd)
    for k in range(3):
        a = R(-90 + k * 120 + 30)
        x, y = 0.47 * math.cos(a), 0.47 * math.sin(a)
        cyl((x, y, 0.9), 0.04, 1.5, Wd2)
        for z in (0.35, 0.9, 1.45):
            sphere((x, y, z), (0.065, 0.065, 0.065), Wd2)
    meta(_tag("hgG"), G, [((0, 0, 0.52), (0.38, 0.38, 0.38)), ((0, 0, 1.28), (0.38, 0.38, 0.38)),
                          ((0, 0, 0.9), (0.07, 0.07, 0.16))], res=0.02)
    # arena: montañita abajo, embudo arriba y el chorrito
    meta(_tag("hgSb"), Sd, [((0, 0, 0.27), (0.33, 0.33, 0.13)), ((0, 0, 0.36), (0.16, 0.16, 0.13))])
    meta(_tag("hgSt"), Sd, [((0, 0, 1.12), (0.29, 0.29, 0.13)), ((0, 0, 1.0), (0.12, 0.12, 0.1))])
    cyl((0, 0, 0.7), 0.017, 0.56, Sd)
    shine((-0.2, -0.33, 0.62), 1.0, rot=(0, R(-60), 0))
    shine((-0.2, -0.33, 1.38), 1.0, rot=(0, R(-60), 0))
    cam(sc, (0, 0, 0.9), 2.0, height=1.2)
    return sc


def magnifier():
    """Lupa de juguete: aro dorado, vidrio celeste con brillo y mango rojo con la puntita redonda."""
    sc = setup()
    Rm = mat("lupa_rim", (255, 195, 50), 0.25, metal=0.4)
    Hd = mat("lupa_handle", (235, 65, 75), 0.35)
    G = mat("lupa_glass", (175, 222, 255), 0.03, alpha=0.5)
    parts = [torus((0, 0, 0), 0.5, 0.075, Rm, rot=(R(90), 0, 0))]
    parts.append(sphere((0, 0, 0), (0.47, 0.05, 0.47), G))
    parts.append(cyl((0, 0, -0.62), 0.07, 0.2, Rm))
    parts.append(torus((0, 0, -0.72), 0.075, 0.025, Rm))
    parts.append(cyl((0, 0, -1.05), 0.09, 0.6, Hd))
    parts.append(sphere((0, 0, -1.36), (0.11, 0.11, 0.09), Hd))
    for z in (-0.88, -1.2):
        parts.append(torus((0, 0, z), 0.09, 0.02, mat("lupa_band", (255, 255, 255), 0.4)))
    parts.append(shine((-0.2, -0.08, 0.22), 1.6, rot=(0, R(-45), 0)))
    parts.append(shine((-0.05, -0.08, 0.32), 0.7, rot=(0, R(-45), 0)))
    group(parts, (0, 0, 0.9), (0, R(-35), 0))
    cam(sc, (0, 0, 0.8), 2.2, height=1.1)
    return sc


def sunhat():
    """Sombrero de paja para el sol: ala ancha y ondulada, cinta rosada con moño y una florcita."""
    sc = setup()
    St = mat("straw", (250, 210, 110), 0.65)
    St2 = mat("straw2", (220, 175, 80), 0.65)
    Rb = mat("ribbon", (255, 105, 160), 0.4)
    brim = sphere((0, 0, 0.3), (1.05, 1.05, 0.05), St, seg=64)
    bpy.ops.object.transform_apply(scale=True)

    def droop(v):
        rr = math.hypot(v.x, v.y)
        v.z -= 0.6 * max(0.0, rr - 0.45) ** 2 - 0.12 * math.sin(5 * math.atan2(v.y, v.x) + 0.6) * max(0.0, rr - 0.6)
        return v
    deform(brim, droop)
    for rr in (0.52, 0.58):  # trenzado de la paja junto a la copa (donde el ala todavía no ondula)
        torus((0, 0, 0.34 - 0.6 * (rr - 0.45) ** 2), rr, 0.012, St2)
    crown = sphere((0, 0, 0.42), (0.44, 0.44, 0.44), St)  # copa, con la base plana escondida bajo el ala
    deform(crown, lambda v: Vector((v.x, v.y, max(v.z, -0.3))))
    cyl((0, 0, 0.44), 0.45, 0.14, Rb)
    # moño al costado (hacia la cámara)
    bx, by, bz = 0.22, -0.4, 0.46
    for s in (-1, 1):
        o = sphere((bx + s * 0.13, by, bz + 0.03), (0.13, 0.05, 0.08), Rb)
        o.rotation_euler = (0, R(s * 20), 0)
        o = sphere((bx + s * 0.07, by - 0.02, bz - 0.13), (0.035, 0.03, 0.12), Rb)
        o.rotation_euler = (0, R(s * 25), 0)
    sphere((bx, by - 0.03, bz), (0.05, 0.04, 0.05), mat("ribbon2", (230, 70, 130), 0.4))
    # florcita blanca del otro lado de la cinta
    fx, fy = -0.27, -0.37
    for k in range(5):
        a = k / 5 * 2 * math.pi
        sphere((fx + 0.07 * math.cos(a), fy, 0.46 + 0.07 * math.sin(a)), (0.055, 0.025, 0.055), mat("hpetal", (255, 255, 255), 0.4))
    sphere((fx, fy - 0.02, 0.46), (0.04, 0.025, 0.04), mat("hcenter", (255, 200, 40), 0.4))
    shine((-0.15, -0.3, 0.68), 0.9, rot=(0, R(-40), 0))
    cam(sc, (0, 0, 0.4), 2.4, height=2.2)
    return sc


OBJS = dict(seahorse=seahorse, window=window, footprints=footprints, hourglass=hourglass, magnifier=magnifier,
            sunhat=sunhat)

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
