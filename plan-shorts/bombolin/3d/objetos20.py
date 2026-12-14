"""Objetos 3D del día 20 («¡Toto quiere TODOS los regalos!», Navidad):
  letter20 = la carta para Papá Noel (sobre cremita con la solapa marcada y un sello de cera rojo con estrella)
  letter20_long = la carta larguísima de Toto (hoja altísima con renglones de garabatos y un rollito en el piso)
  mailbox20 = el buzón de Papá Noel (rojo, techito redondeado con nieve, ranura y estrella doradas, poste de bastón
              de caramelo)
  gift_blue / gift_green / gift_yellow = cajas de regalo como «gift» (objetos7.py) en otros colores
  gift_pile20 = una torre bamboleante de 5 regalos torcidos (cuando Toto quiere llevarse TODOS)
Uso: python3 objetos20.py CARPETA_SALIDA [objeto ...]   (no pisa archivos que ya existan)
"""
import math
import os

import bpy  # noqa: F401
from mathutils import Vector

from objetos import cam, setup
from objetos4 import fit, R, box, shape, tube, group, since, star_pts, meta
from modelos import mat, sphere, cyl, torus
import modelos as M

ORO = (250, 195, 45)
BLANCO = (255, 255, 255)


# ------------------------------------------------------------------ regalos
def _regalo(caja, cinta, lunar, W=1.2, H=0.95, mono="arriba", tag="20"):
    """La caja de regalo de objetos7.gift() con colores y medidas a elección: caja con lunares, tapa, cinta cruzada
    y moño (mono = "arriba", "frente" o None). Apoyada en z=0, centrada en x=y=0."""
    Bx = mat("giftbox" + tag, caja, 0.35)
    Rb = mat("ribbon" + tag, cinta, 0.25)
    Dt = mat("giftdot" + tag, lunar, 0.4)
    S = W
    box((0, 0, H / 2), (S, S, H), Bx, 0.05)
    box((0, 0, H + 0.1), (S + 0.1, S + 0.1, 0.22), Bx, 0.05)  # tapa
    for (sx, sy) in [(0.2, S + 0.03), (S + 0.03, 0.2)]:
        box((0, 0, H / 2), (sx, sy, H), Rb, 0.02)
    for (sx, sy) in [(0.21, S + 0.13), (S + 0.13, 0.21)]:
        box((0, 0, H + 0.1), (sx, sy, 0.23), Rb, 0.02)
    # lunares en el frente y en el costado (escalados al ancho de la caja)
    d = 0.32 * S
    zs = [H * 0.27, H * 0.73]
    for x in (-d, d):
        for z in zs:
            sphere((x, -S / 2 - 0.005, z), (0.075, 0.02, 0.075), Dt, seg=24)
            sphere((S / 2 + 0.005, x, z), (0.02, 0.075, 0.075), Dt, seg=24)
    for (x, y) in [(-d, -d), (d, -d), (-d, d), (d, d)]:
        sphere((x, y, H + 0.215), (0.075, 0.075, 0.02), Dt, seg=24)
    zt = H + 0.22
    if mono == "arriba":  # dos lazos, nudo y dos colitas
        for sx in (-1, 1):
            o = torus((sx * 0.26, -0.02, zt + 0.2), 0.22, 0.07, Rb, rot=(R(90), R(sx * 35), 0))
            o.scale = (1.0, 0.75, 1.0)
        sphere((0, -0.02, zt + 0.1), (0.13, 0.12, 0.11), Rb)
        for sx in (-1, 1):
            box((sx * 0.17, -0.25, zt + 0.0), (0.16, 0.36, 0.03), Rb, 0.01, rot=(R(10), 0, R(sx * 25)))
    elif mono == "frente":  # moño en 3D sobre el frente: lazos que salen hacia adelante, nudo y colitas
        zf = H * 0.58
        y = -S / 2 - 0.02
        for sx in (-1, 1):
            o = torus((sx * 0.17, y - 0.1, zf + 0.05), 0.15, 0.055, Rb, rot=(R(130), R(sx * 30), 0))
            o.scale = (1.0, 0.8, 1.0)
        sphere((0, y - 0.07, zf), (0.1, 0.09, 0.09), Rb)
        for sx in (-1, 1):
            box((sx * 0.1, y - 0.07, zf - 0.16), (0.1, 0.03, 0.26), Rb, 0.01, rot=(R(-20), R(sx * 25), 0))


def _gift_solo(caja, cinta, lunar, tag):
    sc = setup()
    _regalo(caja, cinta, lunar, tag=tag)
    cam(sc, (0, 0, 0.7), 2.6, height=2.2)
    return sc


def gift_blue():
    """caja azul con lunares blancos y moño amarillo"""
    return _gift_solo((40, 110, 240), (255, 215, 40), BLANCO, "20b")


def gift_green():
    """caja verde con lunares blancos y moño rojo"""
    return _gift_solo((40, 190, 90), (235, 40, 55), BLANCO, "20g")


def gift_yellow():
    """caja amarilla con lunares blancos y moño violeta"""
    return _gift_solo((255, 205, 30), (150, 60, 210), BLANCO, "20y")


def gift_pile20():
    """torre bamboleante de 5 regalos de colores, cada uno un poco corrido y girado: graciosa y a punto de caerse"""
    sc = setup()
    cajas = [  # (caja, cinta, ancho, alto, x, giro z, inclinación y)
        ((235, 50, 70), (255, 215, 40), 1.4, 0.85, 0.0, 8, 0),
        ((40, 110, 240), (255, 215, 40), 1.15, 0.7, 0.22, -14, 8),
        ((40, 190, 90), (235, 40, 55), 1.0, 0.65, -0.12, 18, -9),
        ((255, 205, 30), (150, 60, 210), 0.85, 0.6, 0.2, -10, 11),
        ((240, 70, 160), (60, 200, 230), 0.7, 0.55, 0.42, 25, 16),
    ]
    z = 0.0
    for i, (c, r, W, H, x, rz, ry) in enumerate(cajas):
        ultimo = i == len(cajas) - 1
        objs = since(lambda: _regalo(c, r, BLANCO, W=W, H=H, mono="arriba" if ultimo else "frente", tag=f"p{i}"))
        g = group(objs, loc=(x, 0, z), rot=(0, R(ry), R(rz)))
        g.scale = (1, 1, 1)
        # la tapa termina en H + 0.21; con la inclinación sube un poquito el borde alto
        z += H + 0.21 + 0.5 * W * math.sin(R(abs(ry))) * 0.5
    cam(sc, (0, 0, z / 2), 3.4, height=2.2)
    return sc


# ------------------------------------------------------------------ carta
def letter20():
    """sobre blanco cremita un poco grueso, con la solapa marcada y un sello de cera rojo con una estrella"""
    sc = setup()
    Cr = mat("envelope20", (252, 242, 218), 0.6)
    Fl = mat("envflap20", (240, 224, 190), 0.6)
    Ln = mat("envline20", (200, 170, 125), 0.6)
    Wx = mat("wax20", (205, 25, 40), 0.3)
    Ws = mat("waxstar20", (255, 215, 60), 0.3)
    W, H, D = 1.6, 1.05, 0.1
    objs = since(lambda: box((0, 0, H / 2), (W, D, H), Cr, 0.035))
    yf = -D / 2
    # solapa en «V» apenas levantada, con su borde oscuro
    vt = 0.38  # altura de la punta de la V
    pts = [(-W / 2 + 0.04, H - 0.04), (W / 2 - 0.04, H - 0.04), (0, vt)]
    objs.append(shape(pts, Fl, depth=0.006, bevel=0.008, loc=(0, yf - 0.012, 0)))
    objs.append(tube([(-W / 2 + 0.05, yf - 0.026, H - 0.05), (0, yf - 0.026, vt), (W / 2 - 0.05, yf - 0.026,
                                                                                    H - 0.05)], 0.014, Ln, poly=True))
    # pliegues de abajo, más suaves
    for sx in (-1, 1):
        objs.append(tube([(sx * (W / 2 - 0.06), yf - 0.004, 0.06), (sx * 0.22, yf - 0.004, 0.42)], 0.008, Ln,
                         poly=True))
    # sello de cera: disco gordito con el borde irregular y una estrella dorada en relieve
    ys = yf - 0.06
    zs = vt + 0.02
    objs.append(cyl((0, ys, zs), 0.19, 0.06, Wx, rot=(R(90), 0, 0)))
    for k in range(7):  # el borde de cera chorreado (lobulitos chatos y pegados, desparejos)
        a = R(k * 51 + 10)
        rr = 0.165 + 0.012 * ((k * 5) % 3)
        objs.append(sphere((rr * math.cos(a), ys + 0.012, zs + rr * math.sin(a)), (0.075, 0.022, 0.065), Wx,
                           seg=20))
    objs.append(torus((0, ys - 0.03, zs), 0.135, 0.016, mat("waxring20", (170, 15, 30), 0.35), rot=(R(90), 0, 0)))
    objs.append(shape(star_pts(5, 0.105, 0.045), Ws, depth=0.012, bevel=0.01, loc=(0, ys - 0.045, zs)))
    group(objs, rot=(R(-10), R(-7), R(4)))
    cam(sc, (0, 0, H / 2), 2.0, height=1.2)
    return sc


def _y_hoja(z):
    """perfil de la hoja larga (y según la altura): un poco ondulada y apenas echada hacia atrás"""
    return 0.06 * math.sin(z * 2.3) + 0.04 * (z - 0.5)


def letter20_long():
    """la carta larguísima de Toto: hoja altísima (1:3) con renglones de garabatos de colores, que abajo se dobla
    hacia adelante, sigue por el piso y termina en un rollito"""
    sc = setup()
    Pp = mat("paper20", (255, 250, 238), 0.65)
    Wd, Top = 1.1, 3.3
    # camino del perfil de la hoja (y, z): de arriba hacia abajo, curva al piso, por el piso y el rollito
    prof = []
    z = Top
    while z > 0.35:
        prof.append((_y_hoja(z), z))
        z -= 0.05
    y0 = _y_hoja(0.35)
    yc = y0 - 0.35
    for k in range(1, 9):  # cuarto de círculo que baja al piso (centro en (yc, 0.35))
        a = R(k * 90 / 8)
        prof.append((yc + 0.35 * math.cos(a), 0.35 - 0.35 * math.sin(a) + 0.012 * (k == 8)))
    for k in range(1, 6):  # por el piso hacia la cámara
        prof.append((yc - k * 0.08, 0.012))
    yr, r0 = yc - 0.4, 0.2
    a = -90.0
    while a > -90 - 860:  # rollito: espiral que sigue hacia la cámara, sube y se enrolla
        t = (-90 - a) / 860
        r = r0 * (1 - 0.6 * t)
        prof.append((yr + r * math.cos(R(a)), r0 + r * math.sin(R(a)) + 0.012 * (1 - t)))
        a -= 20
    verts, faces = [], []
    for i, (y, zz) in enumerate(prof):
        verts += [(-Wd / 2, y, zz), (Wd / 2, y, zz)]
        if i:
            faces.append([2 * i - 2, 2 * i - 1, 2 * i + 1, 2 * i])
    me = bpy.data.meshes.new("hoja20")
    me.from_pydata(verts, [], faces)
    me.materials.append(Pp)
    o = bpy.data.objects.new("hoja20", me)
    bpy.context.scene.collection.objects.link(o)
    sol = o.modifiers.new("sol", "SOLIDIFY")
    sol.thickness = 0.025
    sol.offset = 0
    for f in me.polygons:
        f.use_smooth = True
    # renglones de garabatos de colores (sin letras): ondas y rulitos de largo distinto
    cols = [(235, 50, 60), (40, 110, 240), (40, 170, 80), (255, 150, 30), (150, 60, 210)]
    z = Top - 0.25
    i = 0
    while z > 0.55:
        m = mat(f"scrib20_{i % 5}", cols[i % 5], 0.5)
        x0 = -Wd / 2 + 0.12 + (0.12 if i == 0 else 0)
        largo = (Wd - 0.24) * (0.55 + 0.45 * ((i * 37) % 10) / 10)
        n = int(largo / 0.035)
        pts = []
        for k in range(n + 1):
            x = x0 + largo * k / n
            dz = 0.04 * math.sin(k * 1.9 + i) + 0.02 * math.sin(k * 0.7 + 2 * i)
            pts.append((x, _y_hoja(z + dz) - 0.03, z + dz))
        tube(pts, 0.019, m, poly=True)
        z -= 0.2
        i += 1
    # un corazoncito y una estrellita garabateados al final
    sphere((0.3, _y_hoja(0.62) - 0.03, 0.62), (0.06, 0.012, 0.06), mat("scrib20_0", cols[0], 0.5))
    cam(sc, (0, 0, Top / 2), 4.0, height=1.8)
    return sc


# ------------------------------------------------------------------ buzón
def mailbox20():
    """buzón de Papá Noel: caja roja brillante con techito redondeado nevado, ranura y estrella doradas, sobre un
    poste de bastón de caramelo con un montoncito de nieve al pie"""
    sc = setup()
    Rd = mat("mailred20", (225, 30, 45), 0.22)
    Au = mat("mailgold20", ORO, 0.25, metal=0.6)
    Wt = mat("canewht20", (255, 252, 248), 0.35)
    Cr = mat("canered20", (230, 35, 50), 0.3)
    Sn = mat("snow20", (245, 250, 255), 0.55)
    P = 1.05  # alto del poste
    # poste: cilindro blanco con rayas rojas en espiral
    cyl((0, 0, P / 2), 0.075, P, Wt)
    for k in range(3):
        pts = []
        for j in range(41):
            t = j / 40
            a = R(k * 120) + t * 2 * math.pi * 3
            pts.append((0.077 * math.cos(a), 0.077 * math.sin(a), 0.02 + t * (P - 0.04)))
        tube(pts, 0.022, Cr, poly=True, res=4)
    # montoncito de nieve al pie
    meta("nievepie20", Sn, [((0, 0, 0.0), (0.38, 0.32, 0.12)), ((0.15, -0.1, 0.04), (0.2, 0.18, 0.1)),
                            ((-0.18, 0.05, 0.03), (0.22, 0.2, 0.09))])
    # caja: cuerpo, techito redondeado (medio cilindro a lo largo de la profundidad)
    Wb, Db, Hb = 0.62, 0.7, 0.42
    zb = P + Hb / 2
    box((0, 0, zb), (Wb, Db, Hb), Rd, 0.04)
    # (más corto que la caja: la mitad de abajo queda escondida adentro y su tapa no toca la cara de adelante)
    roof = cyl((0, 0, P + Hb), Wb / 2 - 0.01, Db - 0.05, Rd, rot=(R(90), 0, 0))
    roof.scale = (1.0, 0.75, 1.0)  # techito un poco más bajo que un medio círculo
    box((0, 0, P - 0.02), (Wb + 0.08, Db + 0.08, 0.06), Au, 0.02)  # base dorada
    # frente: marco dorado, ranura y estrella
    yf = -Db / 2 - 0.005
    for (x, z, sx, sz) in [(0, P + Hb + 0.02, Wb + 0.02, 0.04)]:
        box((x, yf, z), (sx, 0.03, sz), Au, 0.012)
    box((0, yf - 0.01, P + Hb - 0.02), (0.36, 0.04, 0.07), Au, 0.02)  # marco de la ranura
    box((0, yf - 0.03, P + Hb - 0.02), (0.29, 0.02, 0.025), mat("slot20", (40, 20, 25), 0.8), 0.006)
    shape(star_pts(5, 0.15, 0.065), Au, depth=0.02, bevel=0.012, loc=(0, yf - 0.02, P + 0.17))
    # nieve sobre el techito: capa redondeada que cae un poco por los costados
    elems = []
    for k in range(9):
        a = R(15 + k * 18.75)
        x = (Wb / 2) * math.cos(a)
        z = P + Hb + (Wb / 2) * 0.75 * math.sin(a)
        elems.append(((x, 0, z + 0.03), (0.11, Db / 2 + 0.02, 0.08)))
    elems.append(((-0.32, -0.12, P + Hb - 0.02), (0.06, 0.08, 0.1)))  # gotita que cuelga
    elems.append(((0.31, 0.15, P + Hb - 0.01), (0.05, 0.07, 0.08)))
    meta("nievetecho20", Sn, elems, res=0.015)
    cam(sc, (0, 0, 0.8), 2.2, height=1.4)
    return sc


OBJS = dict(letter20=letter20, letter20_long=letter20_long, mailbox20=mailbox20, gift_blue=gift_blue,
            gift_green=gift_green, gift_yellow=gift_yellow, gift_pile20=gift_pile20)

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
