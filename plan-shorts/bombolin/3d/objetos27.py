"""Objetos 3D de la recopilación de Nochebuena (canción «¡Navidad, Navidad!»):
  drum27     tambor de juguete rojo con soga dorada en zigzag y dos palillos encima
  trumpet27  trompeta dorada con moño rojo, de perfil (la campana a la derecha)
Día 27 («Hay un MONSTRUO en el regalo»):
  gift27, gift27_ojos, gift27_open  el regalo gigante violeta (cerrado / tapa entreabierta con los ojos de Rugi /
             sin tapa). Los tres salen con la MISMA cámara, escala y lienzo (los fija _marco27)
  lid27 bow27 ribbon27 paper27 hat27 tag27 shield27 glitter27
Geometría reutilizable, sin escena ni cámara: _regalo27(estado), _tapa27(), _mono27(), _escudo27(), _gorro27()…
Uso: python3 objetos27.py CARPETA_SALIDA [objeto ...]   (no pisa archivos que ya existan)
"""
import math
import os
import random

import bpy

from objetos import cam, setup
from objetos4 import fit, R, box, tube, shape, star_pts, rounded, link, group, since
from modelos import mat, sphere, cyl, cone, torus
import modelos as M

DORADO = (250, 190, 40)


def _torno(prof, m, nombre, n=64):
    """Pieza torneada: perfil [(radio, x)] girado sobre el eje X."""
    k, vs, fs = len(prof), [], []
    for i in range(n):
        a = 2 * math.pi * i / n
        vs += [(x, r * math.cos(a), r * math.sin(a)) for r, x in prof]
    for i in range(n):
        j = (i + 1) % n
        fs += [(i * k + q, j * k + q, j * k + q + 1, i * k + q + 1) for q in range(k - 1)]
    me = bpy.data.meshes.new(nombre)
    me.from_pydata(vs, [], fs)
    me.update()
    for f in me.polygons:
        f.use_smooth = True
    ob = bpy.data.objects.new(nombre, me)
    bpy.context.scene.collection.objects.link(ob)
    ob.data.materials.append(m)
    s = ob.modifiers.new("sol", "SOLIDIFY")
    s.thickness = 0.025
    return ob


def drum27():
    sc = setup()
    Ro, Do = mat("drumr27", (225, 40, 50), 0.4), mat("drumg27", DORADO, 0.3)
    Bl, Ma = mat("drumw27", (255, 248, 232), 0.6), mat("drumst27", (190, 120, 60), 0.5)
    cyl((0, 0, 0.45), 0.62, 0.72, Ro)
    cyl((0, 0, 0.83), 0.6, 0.06, Bl)
    for z in (0.1, 0.82):
        torus((0, 0, z), 0.63, 0.055, Do)
    n = 7
    for i in range(n * 2):  # la soga en zigzag
        a, b = math.pi * i / n, math.pi * (i + 1) / n
        z0, z1 = (0.16, 0.76) if i % 2 else (0.76, 0.16)
        r = 0.655
        tube([(r * math.cos(a), r * math.sin(a), z0), (r * math.cos((a + b) / 2) * 1.02, r * math.sin((a + b) / 2) * 1.02,
             (z0 + z1) / 2), (r * math.cos(b), r * math.sin(b), z1)], 0.022, Bl)
    for sx in (-1, 1):  # palillos cruzados sobre el parche
        tube([(sx * 0.62, -0.28, 1.12), (0, -0.1, 0.98), (-sx * 0.2, 0.0, 0.93)], 0.036, Ma)
        sphere((-sx * 0.22, 0.0, 0.94), (0.075, 0.075, 0.075), Bl)
    cam(sc, (0, 0, 0.6), 1.9, height=2.4)
    return sc


def trumpet27():
    sc = setup()
    Go = mat("trump27", DORADO, 0.28)
    Os = mat("trumpd27", (215, 140, 20), 0.35)
    Rd = mat("trumpb27", (225, 35, 45), 0.45)
    _torno([(0.05, 0.25), (0.06, 0.5), (0.09, 0.7), (0.16, 0.86), (0.28, 0.98), (0.4, 1.04), (0.42, 1.05)], Go, "campana27")
    tube([(-1.05, 0, 0), (-0.4, 0, 0), (0.28, 0, 0)], 0.055, Go)
    _torno([(0.05, -1.0), (0.06, -1.08), (0.12, -1.16), (0.13, -1.2)], Os, "boquilla27")
    tube([(-0.62, 0, 0.0), (-0.72, 0, -0.08), (-0.74, 0, -0.2), (-0.66, 0, -0.32), (-0.5, 0, -0.36), (0.3, 0, -0.36),
          (0.45, 0, -0.32), (0.53, 0, -0.2), (0.5, 0, -0.08), (0.42, 0, 0)], 0.05, Go)
    for i, x in enumerate((-0.3, -0.08, 0.14)):  # los tres pistones
        cyl((x, 0, -0.17), 0.085, 0.5, Go)
        cyl((x, 0, 0.16), 0.03, 0.18, Os)
        sphere((x, 0, 0.27), (0.075, 0.075, 0.045), Os)
    for s in (-1, 1):  # moño
        b = sphere((-0.1 + s * 0.17, -0.12, -0.42), (0.17, 0.07, 0.1), Rd)
        b.rotation_euler = (0, s * R(-18), 0)
        t = sphere((-0.1 + s * 0.1, -0.12, -0.6), (0.05, 0.035, 0.17), Rd)
        t.rotation_euler = (0, s * R(-20), 0)
    sphere((-0.1, -0.15, -0.43), (0.075, 0.07, 0.08), Rd)
    cam(sc, (0, 0, -0.1), 2.6, height=0.7)
    return sc


# ================================================================== día 27: el regalo que gruñe
VIOLETA, LILA, AMARILLO = (138, 62, 214), (196, 150, 245), (255, 205, 40)
GW, GH = 1.5, 1.5        # ancho (y fondo) y alto de la caja, sin la tapa
LW, LH = 1.68, 0.34      # ancho y alto de la tapa


def _mats27():
    return dict(V=mat("g27v", VIOLETA, 0.6), V2=mat("g27v2", (120, 48, 196), 0.6), L=mat("g27l", LILA, 0.6),
                Y=mat("g27y", AMARILLO, 0.5), D=mat("g27d", (38, 14, 62), 0.95))


def _cuadro(w, r, z, n=8):
    h = w / 2
    return [(x, y, z) for x, y in rounded([(-h, -h), (h, -h), (h, h), (-h, h)], r, n)]


def _aros(aros, mats, cual, nombre, tapas=(None, None)):
    """Superficie entre anillos de igual cantidad de puntos; cual[i] = material entre el anillo i y el i+1."""
    n = len(aros[0])
    vs = [v for a in aros for v in a]
    fs, mi = [], []
    for i in range(len(aros) - 1):
        for k in range(n):
            j = (k + 1) % n
            fs.append((i * n + k, i * n + j, (i + 1) * n + j, (i + 1) * n + k))
            mi.append(cual[i])
    if tapas[0] is not None:
        fs.append(tuple(range(n))[::-1])
        mi.append(tapas[0])
    if tapas[1] is not None:
        fs.append(tuple(range((len(aros) - 1) * n, len(aros) * n)))
        mi.append(tapas[1])
    me = bpy.data.meshes.new(nombre)
    me.from_pydata(vs, [], fs)
    me.update()
    ob = link(bpy.data.objects.new(nombre, me))
    for m in mats:
        me.materials.append(m)
    for f, q in zip(me.polygons, mi):
        f.material_index = q
        f.use_smooth = True
    ob.modifiers.new("wn", "WEIGHTED_NORMAL").weight = 90
    return ob


def _plano(c):
    for f in c.data.polygons:  # lunar liso, no una bolita
        f.use_smooth = False
    return c


def _lunares(ancho, alto, z0, pts, m, r=0.085):
    """Lunares lisos (discos finitos) en las cuatro caras de una caja: pts = [(u, z)] en unidades de la caja."""
    for k in range(4):
        a = k * math.pi / 2
        for i, (u, z) in enumerate(pts):
            u = u if k % 2 == 0 else -u
            y = -ancho / 2
            c = cyl((u * math.cos(a) - y * math.sin(a), u * math.sin(a) + y * math.cos(a), z0 + z), r, 0.024, m)
            c.rotation_euler = (R(90), 0, a)
            _plano(c)


def _petalo(m, largo, alto, ancho, ang, giro):
    """Una oreja del moño: cinta ancha doblada en gota, con el hueco a la vista. Sale del origen hacia +X."""
    cu = bpy.data.curves.new("petalo", "CURVE")
    cu.dimensions, cu.fill_mode = "2D", "NONE"
    cu.extrude, cu.bevel_depth, cu.bevel_resolution, cu.resolution_u = ancho / 2, 0.035, 4, 20
    sp = cu.splines.new("BEZIER")
    pts = [(0, 0.0), (largo * 0.6, alto * 0.5), (largo, 0.0), (largo * 0.6, -alto * 0.5)]
    sp.bezier_points.add(3)
    for p, (x, y) in zip(sp.bezier_points, pts):
        p.co = (x, y, 0)
        p.handle_left_type = p.handle_right_type = "AUTO"
    sp.bezier_points[0].handle_left_type = sp.bezier_points[0].handle_right_type = "VECTOR"
    sp.use_cyclic_u = True
    cu.materials.append(m)
    o = link(bpy.data.objects.new("petalo", cu))
    from mathutils import Matrix
    o.matrix_world = (Matrix.Rotation(giro, 4, "Z") @ Matrix.Rotation(-ang, 4, "Y") @ Matrix.Rotation(R(90), 4, "X"))
    return o


def _cinta(pts, ancho, m, lado=(0, 1, 0), grosor=0.035, pasos=14):
    """Cinta plana por una curva suave de puntos 3D; lado = dirección del ancho (una sola o una por punto)."""
    from mathutils import Vector
    P = [Vector(p) for p in pts]
    Ls = [Vector(q) for q in lado] if isinstance(lado[0], (tuple, list)) else [Vector(lado)] * len(P)
    vs, fs = [], []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for k in range(pasos + (i == len(P) - 2)):
            t = k / pasos
            q = 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
            w = (Ls[i].lerp(Ls[i + 1], t)).normalized() * ancho / 2
            vs += [q - w, q + w]
    for i in range(len(vs) // 2 - 1):
        fs.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
    me = bpy.data.meshes.new("cinta")
    me.from_pydata([tuple(v) for v in vs], [], fs)
    me.update()
    for f in me.polygons:
        f.use_smooth = True
    me.materials.append(m)
    o = link(bpy.data.objects.new("cinta", me))
    s = o.modifiers.new("sol", "SOLIDIFY")
    s.thickness, s.offset = grosor, 0
    b = o.modifiers.new("bev", "BEVEL")
    b.width, b.segments = grosor * 0.4, 3
    return o


def _mono27(k=1.0, colas=True):
    """Moño amarillo grande (cuatro orejas y nudo) apoyado en z = 0. Devuelve el grupo (se mueve con .location)."""
    Y = mat("g27y", AMARILLO, 0.5)
    Y2 = mat("g27y2", (245, 170, 20), 0.5)

    def geo():
        for g in (-20, 200):  # las dos orejas grandes, un poco hacia adelante
            _petalo(Y, 0.74, 0.5, 0.32, R(20), R(g))
        for g in (38, 142):  # y dos más paradas, atrás: moño lleno también de costado
            _petalo(Y, 0.62, 0.42, 0.3, R(46), R(g))
        sphere((0, -0.04, 0.17), (0.17, 0.18, 0.16), Y2)
        if colas:
            for s in (-1, 1):
                _cinta([(s * 0.04, -0.08, 0.1), (s * 0.16, -0.32, 0.13), (s * 0.3, -0.58, 0.04)], 0.2, Y,
                       lado=(1, s * 0.5, 0))
    e = group(since(geo))
    e.scale = (k, k, k)
    return e


def _tapa27(mono=True):
    """La tapa con reborde, cinta en cruz, lunares y moño; el origen queda en el centro de su borde de abajo."""
    def geo():
        m = _mats27()
        q = [_cuadro(LW - 0.14, 0.1, 0.05), _cuadro(LW - 0.14, 0.1, 0.0), _cuadro(LW - 0.03, 0.13, 0.0),
             _cuadro(LW, 0.14, 0.03), _cuadro(LW, 0.14, LH - 0.06), _cuadro(LW - 0.035, 0.13, LH - 0.018),
             _cuadro(LW - 0.12, 0.1, LH)]
        _aros(q, [m["V"], m["D"], m["V2"]], [2, 2, 0, 0, 0, 0], "tapa27", tapas=(1, 0))
        for rot in (0, R(90)):
            b = box((0, 0, LH / 2 + 0.005), (0.3, LW + 0.05, LH + 0.035), m["Y"], 0.03, rot=(0, 0, rot))
            b.name = "cintatapa"
        _lunares(LW, LH, 0, [(-0.64, 0.17), (-0.32, 0.17), (0.32, 0.17), (0.64, 0.17)], m["L"], 0.075)
        for sx in (-1, 1):
            for sy in (-1, 1):
                for x, y in ((0.36, 0.36), (0.62, 0.55)):
                    _plano(cyl((sx * x, sy * y, LH + 0.003), 0.085, 0.024, m["L"]))
        if mono:
            _mono27(0.95).location = (0, 0, LH + 0.02)
    ob = since(geo)
    return group([o for o in ob if o.parent is None])


def _caja27(cinta=True):
    m = _mats27()
    b = 0.05
    q = [_cuadro(GW - 0.1, 0.09, 0.0), _cuadro(GW - 0.02, 0.12, 0.02), _cuadro(GW, 0.13, 0.07), _cuadro(GW, 0.13, GH - 0.03),
         _cuadro(GW - 0.03, 0.12, GH), _cuadro(GW - 2 * b, 0.1, GH), _cuadro(GW - 2 * b - 0.03, 0.1, GH - 0.03),
         _cuadro(GW - 2 * b - 0.04, 0.1, 0.12)]
    _aros(q, [m["V"], m["D"], m["L"]], [0, 0, 0, 2, 2, 1, 1], "caja27", tapas=(0, 1))
    _lunares(GW, GH, 0, [(-0.56, 0.24), (-0.32, 0.5), (-0.58, 0.77), (-0.32, 1.04), (-0.56, 1.28),
                         (0.32, 0.24), (0.57, 0.5), (0.32, 0.77), (0.57, 1.04), (0.32, 1.28)], m["L"])
    if cinta:
        for k in range(4):
            a = k * math.pi / 2
            c = box((GW / 2 * math.sin(a), -GW / 2 * math.cos(a), GH / 2), (0.3, 0.05, GH - 0.01), m["Y"], 0.02,
                    rot=(0, 0, a))
            c.name = "cintacaja"


def _ojos27():
    """Lo que se asoma: hueco oscuro, dos ojos de Rugi que brillan y sus manitos turquesas agarradas al borde."""
    m = _mats27()
    # cuña oscura que llena el hueco entre la caja y la tapa levantada (se ve oscura desde cualquier lado)
    x, y0, y1, a = 0.66, -0.4, 0.62, math.tan(ABRE27)
    z0, h = GH - 0.3, lambda y: GH + (LW / 2 - y) * a
    vs = [(s * x, y, z) for s in (-1, 1) for y, z in ((y0, z0), (y1, z0), (y1, h(y1)), (y0, h(y0)))]
    me = bpy.data.meshes.new("hueco")
    me.from_pydata(vs, [], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 3, 7, 4), (1, 5, 6, 2), (3, 2, 6, 7), (0, 4, 5, 1)])
    me.materials.append(m["D"])
    link(bpy.data.objects.new("hueco", me))
    from invitados import RUGI_IRIS, RUGI_MANO
    for s in (-1, 1):
        r = 0.25
        for o in M.eye(s * 0.29, -0.45, GH + 0.23, r, RUGI_IRIS, False, None):
            if o.name.startswith("eyew"):
                o.data.materials[0] = mat("ojobrilla", (255, 252, 225), 0.2, emis=0.55)
            elif o.name.startswith("iris"):
                o.data.materials[0] = mat("irisbrilla", RUGI_IRIS, 0.3, emis=0.35)
        T = mat("rugimano", RUGI_MANO, 0.5)
        for k in range(3):  # deditos redondos por encima del borde
            d = sphere((s * 0.55 + (k - 1) * 0.125, -GW / 2 - 0.02, GH - 0.03), (0.075, 0.09, 0.14), T)
            d.rotation_euler = (R(-12), 0, 0)


ABRE27 = R(30)  # cuánto se levanta la tapa en gift27_ojos


def _regalo27(estado="cerrado"):
    """El regalo gigante sin escena ni cámara, apoyado en z = 0 y mirando a -Y (1,68 de ancho; 2,3 de alto cerrado).
    estado: "cerrado", "ojos" (tapa entreabierta con los ojos de Rugi) o "abierto" (sin tapa, cinta caída)."""
    def geo():
        _caja27(cinta=estado != "abierto")
        if estado == "cerrado":
            _tapa27().location = (0, 0, GH - 0.07)
        elif estado == "ojos":
            t = _tapa27()
            y = LW / 2  # bisagra en el borde de atrás
            t.rotation_euler = (-ABRE27, R(3), 0)
            t.location = (0, y - y * math.cos(ABRE27), GH - 0.02 + y * math.sin(ABRE27))
            _ojos27()
        else:  # la cinta cuelga del borde y queda suelta en el piso
            Y = mat("g27y", AMARILLO, 0.5)
            f = -GW / 2
            _cinta([(0.1, f + 0.16, GH - 0.35), (0.08, f + 0.05, GH - 0.02), (0.06, f - 0.02, GH + 0.035),
                    (0.03, f - 0.07, GH - 0.06), (-0.03, f - 0.07, 0.9), (0.02, f - 0.08, 0.4), (0.0, f - 0.12, 0.1),
                    (-0.03, f - 0.3, 0.035), (-0.2, f - 0.48, 0.035)], 0.28, Y, lado=(1, 0, 0))
            _cinta([(GW / 2 - 0.16, 0.12, GH - 0.35), (GW / 2 - 0.04, 0.1, GH), (GW / 2 + 0.03, 0.09, GH + 0.03),
                    (GW / 2 + 0.07, 0.08, GH - 0.1), (GW / 2 + 0.07, 0.0, 0.85), (GW / 2 + 0.12, -0.03, 0.55)], 0.28, Y,
                   lado=(0, 1, 0))
    ob = since(geo)
    return group([o for o in ob if o.parent is None])


def _marco27():
    """Puntos invisibles que fijan el mismo encuadre para los tres estados (fit y girar.py miran las mallas)."""
    me = bpy.data.meshes.new("marco27")
    q = 0.88
    me.from_pydata([(x, y, z) for x in (-q, q) for y in (-q, q) for z in (0, 2.62)], [], [])
    return link(bpy.data.objects.new("marco27", me))


def _gift(estado):
    def fn():
        sc = setup()
        _regalo27(estado)
        _marco27()
        sc.render.resolution_x = sc.render.resolution_y = 1200  # es gigante: ocupa media pantalla
        cam(sc, (0, 0, 1.1), 3.2, height=2.5)
        return sc
    return fn


def lid27():
    sc = setup()
    _tapa27()
    cam(sc, (0, 0, 0.4), 2.4, height=2.6)
    return sc


def bow27():
    sc = setup()
    _mono27(1.0)
    cam(sc, (0, 0, 0.25), 2.0, height=2.0)
    return sc


def ribbon27():
    """Cinta amarilla larga, ondulada en el piso, con un rulo en cada punta."""
    sc = setup()
    Y = mat("g27y", AMARILLO, 0.5)
    pts = []
    for i in range(90):  # rulos que avanzan (cicloide): cinta enrulada
        a = i / 89 * 2 * math.pi * 3.5
        pts.append((-1.25 + 2.5 * i / 89 - 0.3 * math.sin(a), 0.0, 0.33 - 0.3 * math.cos(a)))
    pts = [(-1.7, 0, 0.1), (-1.5, 0, 0.03)] + pts + [(1.55, 0, 0.7), (1.8, 0, 0.55)]
    _cinta(pts, 0.42, Y, lado=(0.25, 1, 0), pasos=3)
    cam(sc, (0, 0, 0.2), 3.6, height=2.6)
    return sc


def paper27():
    """Bollo de papel de regalo arrugado: facetas quebradas, con el revés claro y lunares cortados."""
    sc = setup()
    V, V2, L = _mats27()["V"], mat("pap27", (165, 95, 232), 0.75), _mats27()["L"]
    from mathutils import Vector, noise
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=0.6, location=(0, 0, 0.55))
    o = bpy.context.object
    for v in o.data.vertices:  # pliegues largos (ruido en cresta) más arruguitas
        d = v.co.normalized()
        k = 0.86 + 0.34 * abs(noise.noise(d * 2.3 + Vector((3, 1, 7)))) * 2 + 0.1 * abs(noise.noise(d * 6.0)) * 2
        v.co = Vector((d.x * 1.12, d.y, d.z * 0.88)) * 0.6 * (2.0 - k)
    dec = o.modifiers.new("dec", "DECIMATE")
    dec.ratio = 0.3  # facetas grandes y desparejas, como papel
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.modifier_apply(modifier="dec")
    for m in (V, V2, L):
        o.data.materials.append(m)
    for f in o.data.polygons:
        f.use_smooth = False
        d = f.center.normalized()
        f.material_index = 2 if noise.noise(d * 2.0 + Vector((9, 4, 2))) > 0.27 else (1 if noise.noise(d * 3.1) > 0.15 else 0)
    cam(sc, (0, 0, 0.55), 1.6, height=1.6)
    return sc


def _gorro27():
    """Gorro cónico de papel de regalo rojo con estrellas amarillas; el borde de abajo en z = 0."""
    from mathutils import Vector
    Ro, St = mat("gor27", (228, 40, 58), 0.65), mat("gor27s", (255, 215, 60), 0.5)
    Wh, h, r = mat("gor27w", (255, 246, 230), 0.7), 1.35, 0.62

    def geo():
        c = cone((0, 0, h / 2), r, 0.015, h, Ro)
        c.modifiers.clear()
        torus((0, 0, 0.03), r - 0.01, 0.05, Wh)
        sphere((0, 0, h), (0.13, 0.13, 0.13), Wh)
        tube([(r * (1 - t) * math.cos(1.0 - t) * 1.01, -r * (1 - t) * math.sin(1.0 - t) * 1.01, h * t)
              for t in (0.03, 0.25, 0.5, 0.75, 0.95)], 0.014, mat("gor27p", (185, 22, 42), 0.7))  # el pliegue del papel
        for fila, (t, n, tam) in enumerate(((0.2, 6, 0.14), (0.46, 5, 0.115), (0.68, 3, 0.09))):
            for i in range(n):
                a = 2 * math.pi * (i + 0.5 * (fila % 2)) / n - R(90)
                rr = r * (1 - t) + 0.006
                nrm = Vector((math.cos(a) * h, math.sin(a) * h, r)).normalized()
                s = shape(star_pts(5, tam, tam * 0.48), St, depth=0.006, bevel=0.008,
                          loc=(rr * math.cos(a), rr * math.sin(a), h * t))
                s.rotation_mode = "QUATERNION"
                s.rotation_quaternion = nrm.to_track_quat("Z", "Y")
    return group(since(geo))


def hat27():
    sc = setup()
    _gorro27()
    cam(sc, (0, 0, 0.7), 1.9, height=1.2)
    return sc


def tag27():
    """Etiqueta color crema con un corazón rojo y su cordelito dorado (sin letras)."""
    sc = setup()
    Cr, Bo = mat("tag27", (255, 246, 220), 0.7, emis=0.12), mat("tag27b", (240, 200, 130), 0.7)
    pts = rounded([(-0.8, -0.5), (0.8, -0.5), (0.8, 0.5), (-0.8, 0.5), (-1.12, 0.2), (-1.12, -0.2)], 0.12)
    shape(pts, Cr, depth=0.03, bevel=0.025)
    shape([(x * 1.05 + 0.005, y * 1.09) for x, y in pts], Bo, depth=0.02, bevel=0.02, loc=(0, 0.035, 0))
    co = []
    for i in range(72):
        t = 2 * math.pi * i / 72
        if abs(math.sin(t)) ** 3 < 0.07:
            if i == 36:
                co.append((0.12, 0.0215 * -16.6 + 0.03))  # la punta de abajo, una sola
            continue  # en las puntas del corazón el bisel hacía una espina
        co.append((0.0215 * 16 * math.sin(t) ** 3 + 0.12,
                   0.0215 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) + 0.03))
    shape(co, mat("tag27c", (235, 45, 70), 0.45), depth=0.03, bevel=0.03, loc=(0, -0.07, 0))
    torus((-0.88, -0.06, 0), 0.09, 0.032, mat("tag27o", DORADO, 0.35), rot=(R(90), 0, 0))
    tube([(-0.88, -0.09, -0.02), (-1.08, -0.16, 0.1), (-1.38, -0.1, 0.32), (-1.62, 0, 0.62), (-1.4, 0.06, 0.78),
          (-1.2, 0.08, 0.5), (-1.02, 0.1, 0.2), (-0.88, 0.08, 0.02)], 0.032, mat("tag27k", (225, 150, 40), 0.7))
    cam(sc, (0, 0, 0), 2.6, height=0.4)
    return sc


def _escudo27():
    """Bandeja plateada redonda, parada como un escudo (cara a -Y), con reflejos suaves y manija atrás. z de 0 a 1,6."""
    def geo():
        Pl, Bo = mat("esc27", (196, 208, 224), 0.42, metal=0.25), mat("esc27b", (232, 238, 246), 0.35, metal=0.25)
        Cl = mat("esc27c", (240, 247, 253), 0.5)
        c = cyl((0, 0, 0.8), 0.7, 0.07, Pl, rot=(R(90), 0, 0))
        c.name = "plato"
        torus((0, -0.01, 0.8), 0.72, 0.085, Bo, rot=(R(90), 0, 0))
        torus((0, -0.045, 0.8), 0.52, 0.016, mat("esc27l", (165, 178, 200), 0.45), rot=(R(90), 0, 0))
        for d, w in ((-0.13, 0.13), (0.1, 0.05)):  # reflejo suave en diagonal, dentro del aro
            u = R(45)
            q = []
            for s in (1, -1):
                y = [d - w / 2, d + w / 2][s > 0]
                t = math.sqrt(0.46 ** 2 - y * y)
                q += [(x * math.cos(u) - y * math.sin(u), x * math.sin(u) + y * math.cos(u)) for x in (-s * t, s * t)]
            shape(rounded(q, 0.04), Cl, depth=0.002, bevel=0.003, loc=(0, -0.038, 0.8))
        tube([(-0.32, 0.03, 0.8), (-0.24, 0.17, 0.8), (0.24, 0.17, 0.8), (0.32, 0.03, 0.8)], 0.05, Bo)
    return group(since(geo))


def shield27():
    sc = setup()
    _escudo27()
    cam(sc, (0, 0, 0.8), 1.9, height=1.2)
    return sc


def glitter27():
    """Caminito de brillitos dorados en el piso, bajo y ancho, en perspectiva (acostado y con curvas)."""
    sc = setup()
    random.seed(7)
    G = [mat("bri27", (250, 180, 20), 0.35, emis=0.25), mat("bri27b", (255, 218, 80), 0.3, emis=0.3),
         mat("bri27c", (245, 160, 25), 0.4, emis=0.2)]
    for i in range(120):
        t = random.random()
        x = -2.1 + 4.2 * t
        d = random.gauss(0, 0.17)
        y = 0.38 * math.sin(t * 7.5) + d
        r = random.uniform(0.03, 0.065)
        sphere((x, y, r * 0.5), (r, r, r * 0.6), random.choice(G), seg=16)
    for i in range(17):  # estrellitas gordas: lo que se lee de lejos
        t = (i + 0.5) / 17
        x = -2.1 + 4.2 * t
        y = 0.38 * math.sin(t * 7.5) + (0.13 if i % 2 else -0.13)
        k = 0.2 if i % 3 == 0 else 0.15
        shape(star_pts(5, k, k * 0.5, random.random() * 6), G[i % 2], depth=0.02, bevel=0.02, loc=(x, y, 0.05),
              rot=(R(28), 0, 0))
    cam(sc, (0, 0, 0), 4.4, height=2.7)
    return sc


OBJS = dict(drum27=drum27, trumpet27=trumpet27, gift27=_gift("cerrado"), gift27_ojos=_gift("ojos"),
            gift27_open=_gift("abierto"), lid27=lid27, bow27=bow27, ribbon27=ribbon27, paper27=paper27, hat27=hat27,
            tag27=tag27, shield27=shield27, glitter27=glitter27)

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
