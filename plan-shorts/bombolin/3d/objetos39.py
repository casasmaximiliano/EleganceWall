"""Objetos de los capítulos de Reyes (4 y 5/1). Uso: python3 objetos39.py CARPETA [objeto ...]
bolsa39 (bolsa grande de los Reyes, granate, abierta y llena) · bolsa39_vacia (arrugada) · monton39 (pila de regalos, ninguno celeste) ·
corona39 (la de Camilo) · etiqueta39_pies, _pestanas y _jorobas (pistas: huellas de camello, ojo con pestañas, dos jorobas) · bolsa39_rota (con un agujero por el que se cae el regalo celeste) · regalo39 (el
regalo que se pierde: celeste, moño amarillo y estrella) · regalo39_chico (el mismo, para llevar en la mano) · regalo39_abierto ·
zapatos39 (tres pares en fila, para la víspera) · zapatito39 (un par) · balde39 (con agua) · balde39_vacio · pasto39 (montón) ·
pasto39_poco (lo que queda) · soga39 (con borla, en ondas como una serpiente) · coco39 · zapato39 (zapatote rojo de la T-Rex) · pizza39 (gigante, del espejismo) · soga39_larga (estirada, para tirar) · estrella39 (la estrella grande que brilla) · melena39 (aro de tela con orejitas, centro hueco) · espina39 · cactus39."""
import math
import os
import random

import bpy
from mathutils import Vector

import modelos as M
import reyes as R
from modelos import mat
from objetos import box, cam, setup
from objetos4 import fit
from objetos37 import _forma
from reyes import cordon, curva, esf, malla, oro, torno

ORO39 = (255, 196, 48)
CEL, AMA, EST = (92, 200, 255), (255, 206, 40), (255, 226, 80)


def _vector(c, g):
    """Punto local -> mundo: centro c y giro g (grados, eje vertical)."""
    a = math.radians(g)
    return lambda x, y, z: Vector((c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a), c[2] + z))


def regalo(c, s, col, cinta, g=0.0, estrella=False, inc=(0, 0), mono=1.0, lunares=None):
    """Caja de regalo con cinta cruzada y moño. c = centro de la base, s = (ancho, fondo, alto)."""
    antes = set(bpy.context.scene.objects)
    a, b, h = s
    p = _vector((0, 0, 0), 0)
    k = min(a, b, h)
    Ca, Ci = mat("caja%s" % (col,), col, 0.38), mat("cinta%s" % (cinta,), cinta, 0.32)
    box((0, 0, h * 0.42), (a, b, h * 0.84), Ca, 0.06 * k)
    box((0, 0, h * 0.86), (a * 1.07, b * 1.07, h * 0.26), Ca, 0.06 * k)
    w = 0.19 * k
    for q in ((w, b * 1.02), (a * 1.02, w)):
        box((0, 0, h * 0.42), (q[0], q[1], h * 0.83), Ci, 0.02 * k)
    for q in ((w, b * 1.09), (a * 1.09, w)):
        box((0, 0, h * 0.865), (q[0], q[1], h * 0.28), Ci, 0.03 * k)
    if lunares:
        L = mat("lun%s" % (lunares,), lunares, 0.4)
        for x in (-0.33, 0.33):
            for z in (0.18, 0.55):
                esf((x * a, -b / 2, z * h), (0.05 * k, 0.012 * k, 0.05 * k), L, "l", 20)
                esf((a / 2, x * b, z * h), (0.012 * k, 0.05 * k, 0.05 * k), L, "l", 20)
    z = h * 1.0
    m = mono * k
    for s_ in (-1, 1):   # dos orejas gorditas del moño y dos puntas
        o = curva([p(0, 0, z + 0.03 * m), p(s_ * 0.22 * m, -0.06 * m, z + 0.25 * m), p(s_ * 0.47 * m, -0.04 * m, z + 0.27 * m), p(s_ * 0.46 * m, 0.0, z + 0.08 * m), p(s_ * 0.20 * m, 0.02 * m, z + 0.03 * m), p(0, 0, z + 0.03 * m)], 40)
        cordon(o, lambda t: m * (0.035 + 0.055 * math.sin(math.pi * t)), Ci, "mono")
        o = curva([p(0, 0, z + 0.04 * m), p(s_ * 0.16 * m, -0.20 * m, z + 0.06 * m), p(s_ * 0.25 * m, -0.40 * m, z + 0.03 * m)], 20)
        cordon(o, lambda t: m * (0.03 + 0.035 * t), Ci, "mono")
    if estrella:
        E = mat("estre39", EST, 0.25, emis=0.25)
        es = _forma("estrella", 0, h * 0.44, 0.27 * k, -b / 2 - 0.045 * k, E)
        es.scale = (1, 1.6, 1)
    if True:
        esf((0, -0.02 * m, z + 0.07 * m), 0.10 * m, Ci, "mono", 24)
    bpy.context.view_layer.update()
    from mathutils import Matrix
    T = Matrix.Translation(c) @ Matrix.Rotation(math.radians(g), 4, "Z") @ Matrix.Rotation(math.radians(inc[0]), 4, "X") @ Matrix.Rotation(math.radians(inc[1]), 4, "Y")
    for o in [q for q in bpy.context.scene.objects if q not in antes]:
        o.matrix_world = T @ o.matrix_world
    bpy.context.view_layer.update()


def _regalo39(k=1.0, c=(0, 0, 0), g=-16, inc=(0, 0), mono=1.0):
    regalo(c, (0.95 * k, 0.95 * k, 0.78 * k), CEL, AMA, g, True, inc, mono, (255, 255, 255))


def regalo39():
    sc = setup()
    _regalo39()
    cam(sc, (0, 0, 0.55), 1.9, height=1.3)
    return sc


def regalo39_chico():
    sc = setup()
    regalo((0, 0, 0), (0.95, 0.95, 0.72), CEL, AMA, -10, True, (0, 0), 1.35)
    cam(sc, (0, 0, 0.55), 1.9, height=1.2)
    return sc


def regalo39_abierto():
    sc = setup()
    Ca, Ci, B = mat("cajaA", CEL, 0.38), mat("cintaA", AMA, 0.32), mat("adentro", (255, 246, 210), 0.6, emis=0.35)
    box((0, 0, 0.33), (0.95, 0.95, 0.66), Ca, 0.05)
    box((0, 0, 0.655), (0.85, 0.85, 0.03), B, 0.01)
    for q in ((0.15, 0.97), (0.97, 0.15)):
        box((0, 0, 0.32), (q[0], q[1], 0.65), Ci, 0.01)
    Lz = mat("luz39", (255, 232, 120), 0.5, emis=1.1)
    esf((0, 0, 0.665), (0.36, 0.36, 0.05), Lz, "luz", 40)
    for x, y, z, r in ((-0.20, -0.05, 0.92, 0.10), (0.12, 0.0, 1.10, 0.13), (-0.10, 0.05, 1.30, 0.075), (0.27, -0.08, 0.86, 0.065)):   # brillitos que salen
        _forma("estrella", x, z, r, y, mat("bri39", (255, 244, 170), 0.3, emis=0.7))
    _forma("estrella", 0, 0.33, 0.20, -0.52, mat("estre39", EST, 0.25, emis=0.25)).scale = (1, 1.6, 1)
    antes = set(sc.objects)
    box((0, 0, 0.12), (1.04, 1.04, 0.22), Ca, 0.05)
    for q in ((0.15, 1.06), (1.06, 0.15)):
        box((0, 0, 0.125), (q[0], q[1], 0.235), Ci, 0.02)
    es = _forma("estrella", 0, 0.34, 0.17, -0.10, mat("estre39", EST, 0.25, emis=0.25))
    es.scale = (1, 1.6, 1)
    for s_ in (-1, 1):
        cordon(curva([(0, 0, 0.26), (s_ * 0.2, -0.04, 0.44), (s_ * 0.4, -0.03, 0.42), (s_ * 0.38, 0, 0.29), (0, 0, 0.26)], 36), lambda t: 0.03 + 0.045 * math.sin(math.pi * t), Ci, "m")
    from mathutils import Matrix
    bpy.context.view_layer.update()
    T = Matrix.Translation((0.83, -0.12, 0.13)) @ Matrix.Rotation(math.radians(52), 4, "Y")
    for o in [q for q in sc.objects if q not in antes]:
        o.matrix_world = T @ o.matrix_world
    bpy.context.view_layer.update()
    from rosaura import girar
    girar([q for q in sc.objects if q.type in ("MESH", "CURVE")], -14)
    cam(sc, (0.3, 0, 0.5), 2.4, height=1.5)
    return sc


# ------------------------------------------------------------------ bolsa
def bolsa(rota=False):
    sc = setup()
    Te = mat("bolsa39", (150, 22, 52), 0.85)
    G = oro()
    lado = [(0.55, 0.02), (0.84, 0.10), (0.98, 0.42), (0.92, 0.85), (0.70, 1.20), (0.60, 1.34), (0.74, 1.50), (0.82, 1.60)]
    _, p = torno(lado, Te, "bolsa", 0.90, pliegues=(8, 0.03), n=192, nz=60)
    fondo = [p(360 * i / 96, 0) for i in range(96)]
    malla(fondo, [tuple(range(96))], Te, "bolsa")
    cordon([p(360 * i / 160, 1.0) + Vector((0, 0, 0.035 * math.sin(8 * 2 * math.pi * i / 160))) for i in range(160)], 0.055, mat("borde39", ORO39, 0.35), "borde", True, 20)
    torno([(0.50, 1.20), (0.60, 1.42), (0.78, 1.60)], mat("dentro39", (84, 10, 32), 0.9), "adentro", 0.9)
    t_cuello = 0.735
    cordon([p(360 * i / 120, t_cuello, 0.035) for i in range(121)], 0.038, G, "soga")
    cordon([p(360 * i / 120, t_cuello, 0.030) + Vector((0, 0, 0.07)) for i in range(121)], 0.038, G, "soga")
    n = p(262, t_cuello, 0.08)
    for d, l in ((-0.12, 0.34), (0.10, 0.42)):
        q = curva([n, n + Vector((d, -0.06, -l * 0.45)), n + Vector((d * 1.4, -0.08, -l))], 20)
        cordon(q, 0.03, G, "soga")
        esf(q[-1] + Vector((0, 0, -0.05)), (0.055, 0.055, 0.075), mat("borla39", (255, 226, 130), 0.5), "soga", 20)
    esf(n, 0.075, G, "soga", 28)
    # estrellas doradas bordadas
    for a, t, r in ((235, 0.30, 0.12), (292, 0.42, 0.14) if not rota else (322, 0.46, 0.11), (256, 0.50, 0.09), (205, 0.45, 0.11), (338, 0.24, 0.10), (262, 0.16, 0.08) if not rota else (215, 0.16, 0.08)):
        c, q = p(a, t, 0.014), p(a + 1, t, 0.014)
        nr = (q - p(a - 1, t, 0.014)).normalized().cross(p(a, t + 0.02, 0.014) - p(a, t - 0.02, 0.014)).normalized()
        o = _forma("estrella", 0, 0, r, 0, G)
        bpy.context.view_layer.update()
        o.location = c
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = nr.to_track_quat("-Y", "Z") if nr.dot(Vector((math.cos(math.radians(a)), math.sin(math.radians(a)), 0))) > 0 else (-nr).to_track_quat("-Y", "Z")
    # regalos que asoman
    for c, s, col, ci, g, inc in (((-0.34, 0.08, 1.38), (0.52, 0.50, 0.46), (70, 130, 240), (255, 255, 255), 20, (0, -12)), ((0.30, 0.16, 1.42), (0.54, 0.50, 0.50), (70, 190, 110), (255, 214, 70), -24, (0, 12)),
                                  ((0.02, -0.26, 1.36), (0.44, 0.42, 0.36), (255, 160, 60), (110, 60, 190), 8, (14, 0)), ((-0.02, 0.38, 1.52), (0.44, 0.42, 0.44), (240, 120, 190), (255, 240, 160), 30, (0, 0))):
        regalo(c, s, col, ci, g, False, inc)
    if rota:
        a0, t0 = 292, 0.24
        # el agujero: la tela oscura de adentro con el borde deshilachado y el regalo celeste que ya salió a medias
        an = []
        for i in range(56):
            w = 2 * math.pi * i / 56
            q = 1 + 0.10 * math.sin(5 * w + 1) + 0.06 * math.sin(9 * w)
            an.append((19 * q * math.cos(w), 0.145 * q * math.sin(w)))
        cen = p(a0, t0, 0.012)
        malla([cen] + [p(a0 + x, t0 + z, 0.012) for x, z in an], [(0, 1 + i, 1 + (i + 1) % 56) for i in range(56)], mat("hueco39", (50, 8, 22), 0.95), "hueco")
        cordon([p(a0 + x, t0 + z, 0.014) for x, z in an], 0.022, mat("hilo39", (226, 110, 120), 0.9), "hueco", True)
        for i in range(0, 56, 4):
            x, z = an[i]
            f = 1.16 + 0.10 * (i % 3)
            cordon([p(a0 + x, t0 + z, 0.018), p(a0 + x * f, t0 + z * f, 0.045)], 0.009, mat("hilo39", (226, 110, 120), 0.9), "hueco")
        _regalo39(0.46, (0.50, -1.10, 0.04), 18, (20, 14), 1.1)
    cam(sc, (0, 0, 1.0), 2.6, height=1.9)
    return sc


def bolsa_vacia():
    """La misma bolsa sin nada adentro: bajita, caída para un costado y con arrugas."""
    sc = setup()
    Te = mat("bolsa39", (150, 22, 52), 0.85)
    G = oro()
    _, p0 = torno([(0.60, 0.02), (0.88, 0.08), (0.94, 0.22), (0.80, 0.40), (0.60, 0.52), (0.58, 0.62), (0.74, 0.74)], Te, "tmpb", 0.90, pliegues=(7, 0.05), n=24, nz=40)
    for o in [q for q in bpy.context.scene.objects if q.name.startswith("tmpb")]:
        bpy.data.objects.remove(o, do_unlink=True)

    def p(a, t, sale=0.0):
        v = p0(a, t, sale)
        w = math.radians(a)
        ar = math.sin(math.pi * min(1, t * 1.15)) * (0.035 * math.sin(5 * w + 9 * t) + 0.028 * math.sin(11 * w - 13 * t) + 0.018 * math.sin(3 * w + 24 * t))
        v = Vector((v.x * (1 + ar), v.y * (1 + ar), v.z * (1 + 0.5 * ar)))
        caida = max(0.0, (t - 0.72) / 0.28) ** 1.3   # la boca queda floja, con ondas desparejas
        v = v * (1 + caida * (0.10 * math.sin(3 * w + 0.5) + 0.06 * math.sin(5 * w + 2)) * 0.8) + Vector((0, 0, caida * (0.085 * math.sin(2 * w + 1.2) + 0.065 * math.sin(5 * w) + 0.04 * math.sin(7 * w + 1))))
        return v + Vector((0.30 * (v.z / 0.74) ** 2, -0.10 * (v.z / 0.74) ** 2, -0.16 * (v.z / 0.74) ** 2 * (0.5 + 0.5 * math.cos(w - 0.1))))
    n, nz = 220, 70
    vs = [p(360 * i / n, j / nz) for j in range(nz + 1) for i in range(n)]
    fs = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(nz) for i in range(n)]
    malla(vs + [Vector((0, 0, 0.02))], fs + [(nz * 0 + i, (i + 1) % n, len(vs)) for i in range(n)], Te, "bolsa")
    b = [p(360 * i / 160, 1.0) for i in range(160)]
    c = sum(b, Vector()) / 160
    cordon(b, 0.055, mat("borde39", ORO39, 0.35), "borde", True, 20)
    d = [q + Vector((0, 0, -0.10)) for q in b]
    malla(b + d + [c + Vector((0, 0, -0.16))], [(i, (i + 1) % 160, 160 + (i + 1) % 160, 160 + i) for i in range(160)] + [(160 + i, 160 + (i + 1) % 160, 320) for i in range(160)], mat("dentro39", (84, 10, 32), 0.9), "adentro")
    k = curva([p(250, 0.66, 0.05), p(246, 0.5, 0.12), p(240, 0.30, 0.16), Vector((-0.50, -1.02, 0.05)), Vector((-0.15, -1.12, 0.04)), Vector((0.10, -1.00, 0.04))], 50)
    cordon([p(360 * i / 120, 0.66, 0.035) for i in range(121)], 0.038, G, "soga"), cordon(k, 0.032, G, "soga")
    esf(k[-1], (0.085, 0.06, 0.06), mat("borla39", (255, 226, 130), 0.5), "soga", 20)
    _estrella_en(p, 285, 0.24, 0.13, G), _estrella_en(p, 322, 0.20, 0.10, G), _estrella_en(p, 222, 0.26, 0.10, G)
    cam(sc, (0, 0, 0.4), 2.4, height=1.5)
    return sc


def _estrella_en(p, a, t, r, G):
    c = p(a, t, 0.014)
    nr = (p(a + 2, t, 0.014) - p(a - 2, t, 0.014)).cross(p(a, t + 0.03, 0.014) - p(a, t - 0.03, 0.014)).normalized()
    if nr.dot(Vector((math.cos(math.radians(a)), math.sin(math.radians(a)), 0))) < 0:
        nr = -nr
    o = _forma("estrella", 0, 0, r, 0, G)
    bpy.context.view_layer.update()
    o.location, o.rotation_mode = c, "QUATERNION"
    o.rotation_quaternion = nr.to_track_quat("-Y", "Z")


def monton39():
    sc = setup()
    for a in (((-0.62, 0.05, 0), (0.95, 0.90, 0.72), (236, 62, 84), (255, 255, 255), 14, False, (0, 0), 0.8, (255, 190, 200)),
              ((0.50, 0.12, 0), (1.05, 0.95, 0.62), (64, 176, 96), (255, 214, 70), -12, False, (0, 0), 0.8, None),
              ((1.18, -0.42, 0), (0.56, 0.56, 0.50), (150, 92, 226), (255, 176, 220), 24, False, (0, 0), 1.0, None),
              ((-0.12, -0.62, 0), (0.60, 0.56, 0.44), (255, 150, 50), (110, 60, 190), -20, False, (0, 0), 1.0, None),
              ((-0.42, 0.08, 0.77), (0.66, 0.62, 0.52), (255, 206, 60), (236, 62, 84), -18, False, (0, 0), 0.9, (255, 250, 236)),
              ((0.42, 0.14, 0.68), (0.62, 0.60, 0.56), (255, 128, 190), (255, 255, 255), 22, False, (0, 0), 1.1, None)):
        regalo(*a)
    cam(sc, (0.2, 0, 0.7), 2.8, height=1.7)
    return sc


def corona39():
    sc = setup()
    R.corona_rey("Camilo", 0.0, 0.0, 0.38)
    cam(sc, (0, 0, 0.25), 1.2, height=0.75)
    return sc


# ------------------------------------------------------------------ etiquetas con las pistas
def etiqueta(dibujo):
    from objetos37 import _caja
    sc = setup()
    Cr, G, Ti = mat("cart39", (255, 244, 214), 0.8), oro(), mat("tinta39", (74, 40, 28), 0.7)
    _caja(0.86, 0.60, 0.030, 0.13, Cr, (0, 0, 0.60), name="carton")
    an = []
    for cx, cz, a0 in ((0.73, 0.47, 0), (-0.73, 0.47, 90), (-0.73, -0.47, 180), (0.73, -0.47, 270)):
        an += [(cx + 0.13 * math.cos(math.radians(a0 + 90 * k / 14)), 0, 0.60 + cz + 0.13 * math.sin(math.radians(a0 + 90 * k / 14))) for k in range(15)]
    largos = []
    for a, b in zip(an, an[1:] + an[:1]):
        k = max(1, int((Vector(b) - Vector(a)).length / 0.05))
        largos += [Vector(a).lerp(Vector(b), i / k) for i in range(k)]
    cordon(largos, 0.040, G, "borde", True, 16)
    # ojal y cordoncito
    cordon([(0.07 * math.cos(w), -0.034, 1.10 + 0.07 * math.sin(w)) for w in [2 * math.pi * i / 40 for i in range(40)]], 0.020, G, "ojal", True)
    esf((0, -0.030, 1.10), (0.055, 0.008, 0.055), Ti, "ojal", 24)
    Co = mat("cordon39", (214, 44, 66), 0.7)
    cordon(curva([(0, -0.05, 1.10), (-0.08, -0.05, 1.28), (-0.20, 0.0, 1.50), (-0.02, 0.02, 1.62), (0.16, 0.0, 1.50), (0.07, 0.04, 1.28), (0, 0.045, 1.10)], 60), 0.024, Co, "cordon")
    Y = -0.045
    if dibujo == "pies":       # dos huellas: dos dedos gorditos que se juntan en el talón, con sus uñas
        for cx, cz in ((-0.38, 0.42), (0.36, 0.52)):
            for s in (-1, 1):
                esf((cx + s * 0.130, Y, cz + 0.02), (0.128, 0.024, 0.270), Ti, "d", 40, (0, s * 10, 0))
                esf((cx + s * 0.185, Y, cz + 0.325), (0.040, 0.022, 0.052), Ti, "d", 24)
            esf((cx, Y, cz - 0.155), (0.185, 0.024, 0.115), Ti, "d", 40)
    elif dibujo == "pestanas":  # un ojo cerrado: arco grueso y cinco pestañas largas
        ar = [(0.50 * math.cos(w), Y, 0.84 + 0.30 * math.sin(w)) for w in [math.pi * (1.06 + 0.88 * i / 40) for i in range(41)]]
        cordon(ar, 0.046, Ti, "d")
        for g in (-64, -33, 0, 33, 64):
            w = math.radians(-90 + g)
            b = Vector((0.50 * math.cos(w), Y, 0.84 + 0.30 * math.sin(w)))
            d = Vector((math.sin(math.radians(g)) * 0.95, 0, -math.cos(math.radians(g)) * 0.85 - 0.25)).normalized()
            cordon(curva([b, b + d * 0.14, b + d * 0.25 + Vector((0.030 * (g > 0) - 0.030 * (g < 0), 0, 0.022 * (g != 0)))], 14), lambda t: 0.036 - 0.018 * t, Ti, "d")
    else:                       # dos jorobas iguales
        pts = []
        for i in range(161):
            x = -0.66 + 1.32 * i / 160
            z = max(math.sqrt(max(0.0, 1 - ((x - c) / 0.33) ** 2)) for c in (-0.33, 0.33))
            pts.append((x, 0.30 + 0.58 * z))
        n = len(pts)
        vs = [(x, Y - 0.02, z) for x, z in pts] + [(x, Y - 0.02, 0.27) for x, z in pts] + [(x, 0.0, z) for x, z in pts]
        malla(vs, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)] + [(i, i + 1, 2 * n + i + 1, 2 * n + i) for i in range(n - 1)], Ti, "d", suave=False)
        cordon([(x, Y, z) for x, z in pts], 0.026, Ti, "d"), cordon([(-0.68, Y, 0.28), (0, Y, 0.28), (0.68, Y, 0.28)], 0.03, Ti, "d")
    cam(sc, (0, 0, 0.8), 1.9, height=0.95)
    return sc


# ------------------------------------------------------------------ zapatitos
def _zapato(c, col, suela, cordon_, g, s=1.0):
    """Zapatilla redondita: cada una es una sola pieza fundida, con puntera, lengüeta, cordones y boca oscura."""
    from rosaura import fundir, piel, mezcla, smooth
    from mathutils import Matrix
    antes = set(bpy.context.scene.objects)

    def color(p, n):
        c_ = mezcla(col, (255, 250, 240), smooth(-0.30, -0.335, p.y))
        return c_
    b = fundir([((0, -0.20, 0.17), (0.185, 0.25, 0.15), None), ((0, 0.10, 0.20), (0.175, 0.24, 0.18), None), ((0, 0.14, 0.32), (0.155, 0.185, 0.16), None)], color, "zap", piel("zap%s" % (col,), 0.5, 0.0, 20), voxel=0.014, suave=8)
    R._recortar(b, lambda p: p.z > 0.05 and not (p.z > 0.40))
    esf((0, 0.14, 0.385), (0.135, 0.165, 0.035), mat("bocaz", (70, 44, 60), 0.9), "zap", 32)
    cordon([(0.143 * math.cos(w), 0.14 + 0.173 * math.sin(w), 0.402) for w in [2 * math.pi * i / 48 for i in range(48)]], 0.028, mat("ribz%s" % (suela,), suela, 0.6), "zap", True)
    Su = mat("suelaz", (255, 252, 244), 0.5)
    pts = [(0.163 * math.cos(w), -0.055 + 0.345 * math.sin(w)) for w in [2 * math.pi * i / 64 for i in range(64)]]
    cordon([(x, y, 0.055) for x, y in pts], 0.050, Su, "zap", True, 16)
    esf((0, -0.05, 0.05), (0.163, 0.345, 0.045), Su, "zap", 40)
    Co = mat("cordz%s" % (cordon_,), cordon_, 0.5)
    for y, z in ((-0.14, 0.325), (-0.07, 0.365)):
        cordon(curva([(-0.10, y + 0.02, z - 0.045), (0, y, z), (0.10, y + 0.02, z - 0.045)], 12), 0.02, Co, "zap")
    for s_ in (-1, 1):
        cordon(curva([(0, -0.03, 0.40), (s_ * 0.10, -0.07, 0.47), (s_ * 0.16, -0.09, 0.41), (s_ * 0.03, -0.045, 0.39)], 20), 0.019, Co, "zap")
    bpy.context.view_layer.update()
    T = Matrix.Translation(c) @ Matrix.Rotation(math.radians(g), 4, "Z") @ Matrix.Scale(s, 4)
    for o in [q for q in bpy.context.scene.objects if q not in antes]:
        o.matrix_world = T @ o.matrix_world


def _par(x, y, col, su, co, s=1.0, g=-28):
    _zapato((x - 0.24 * s, y, 0), col, su, co, g - 5, s), _zapato((x + 0.24 * s, y + 0.03, 0), col, su, co, g + 6, s)


def zapatos39():
    sc = setup()
    _par(-1.18, 0, (70, 200, 130), (255, 236, 160), (255, 255, 255)), _par(0, 0, (255, 140, 54), (120, 80, 200), (255, 240, 120)), _par(1.18, 0, (236, 70, 100), (255, 236, 160), (255, 255, 255))
    cam(sc, (0, 0, 0.3), 3.6, height=1.6)
    return sc


def zapatito39():
    sc = setup()
    _par(0, 0, (70, 200, 130), (255, 236, 160), (255, 255, 255))
    cam(sc, (0, 0, 0.3), 1.4, height=1.0)
    return sc


# ------------------------------------------------------------------ balde, pasto, soga, estrella
def balde(lleno=True):
    sc = setup()
    Me = mat("balde39", (64, 150, 240), 0.3)
    _, p = torno([(0.40, 0.03), (0.44, 0.10), (0.50, 0.45), (0.565, 0.84)], Me, "balde", 0.96, grosor=0.04)
    malla([p(360 * i / 72, 0) for i in range(72)], [tuple(range(72))], Me, "balde")
    Cl = mat("aro39", (255, 255, 255), 0.35)
    cordon([p(360 * i / 96, 1.0) for i in range(96)], 0.045, Cl, "balde", True)
    cordon([p(360 * i / 96, 0.02) for i in range(96)], 0.035, mat("aro39b", (38, 104, 200), 0.35), "balde", True)
    for i in range(7):   # gotitas blancas pintadas
        a = 360 * i / 7 + 12
        c = p(a, 0.50, 0.012)
        esf(c, (0.075, 0.075, 0.095), Cl, "gota", 24)
    for s_ in (-1, 1):
        esf((s_ * 0.585, 0, 0.74), (0.05, 0.075, 0.075), oro(), "asa", 24)
    cordon(curva([(-0.60, 0, 0.74), (-0.52, 0.10, 1.08), (0, 0.16, 1.30), (0.52, 0.10, 1.08), (0.60, 0, 0.74)], 50), 0.026, oro(), "asa")
    cordon(curva([(-0.16, 0.155, 1.285), (0, 0.16, 1.30), (0.16, 0.155, 1.285)], 16), 0.052, mat("mango39", (232, 70, 80), 0.5), "asa")
    if lleno:
        A = mat("agua39", (120, 214, 255), 0.05, emis=0.18)
        R_ = 0.535
        vs, fs, n = [(0, 0, 0.775)], [], 96
        for k in range(1, 15):
            r = R_ * k / 14
            for i in range(n):
                w = 2 * math.pi * i / n
                vs.append((r * math.cos(w), 0.96 * r * math.sin(w), 0.775 + 0.014 * math.sin(20 * r - 1) + 0.006 * math.sin(3 * w + 5 * r)))
        for i in range(n):
            fs.append((0, 1 + i, 1 + (i + 1) % n))
            for k in range(13):
                a, b = 1 + k * n, 1 + (k + 1) * n
                fs.append((a + i, b + i, b + (i + 1) % n, a + (i + 1) % n))
        malla(vs, fs, A, "agua")
        for x, y, z, r in ((-0.20, -0.22, 0.90, 0.045), (-0.05, -0.10, 0.99, 0.035), (0.22, -0.20, 0.93, 0.05)):
            esf((x, y, z), (r, r, r * 1.25), A, "agua", 24)
    else:
        malla([p(360 * i / 72, 0.03) * 0.97 for i in range(72)], [tuple(range(72))], mat("fondob", (38, 104, 200), 0.5), "balde")
    cam(sc, (0, 0, 0.6), 1.7, height=1.9)
    return sc


def pasto(poco=False):
    sc = setup()
    r = random.Random(39)
    VE = [(104, 196, 72), (76, 168, 58), (146, 218, 92), (186, 226, 104), (232, 214, 110)]
    Rx, Ry, H = (0.95, 0.70, 0.72) if not poco else (0.55, 0.42, 0.16)
    b_ = esf((0, 0, 0.0), (Rx * 0.86, Ry * 0.86, H * 0.86), mat("pasto_b", (66, 146, 52), 0.9), "p", 48)
    b_.data = b_.data.copy()
    R._recortar(b_, lambda p: p.z > -0.01)
    vs, fs = [[] for _ in VE], [[] for _ in VE]
    N = 1700 if not poco else 420
    for k in range(N):   # briznas curvas echadas para todos lados sobre el montón
        a, e = r.uniform(0, 2 * math.pi), math.asin(r.random() ** 0.8)
        n = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
        c = Vector((n.x * Rx * 0.84, n.y * Ry * 0.84, max(0.02, n.z * H * 0.84)))
        t = n.cross(Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1)))).normalized()
        L, w = r.uniform(0.26, 0.46) * (1 if not poco else 0.75), r.uniform(0.013, 0.021)
        sd = t.cross(n).normalized()
        i = min(len(VE) - 1, int(r.random() ** 1.3 * 5))
        b = len(vs[i])
        for q in range(7):
            u = q / 6
            pt = c + t * L * (u - 0.35) + n * (0.03 + 0.34 * L * math.sin(math.pi * (0.15 + 0.8 * u))) + Vector((0, 0, -0.16 * L * u * u))
            pt.z = max(0.012, pt.z)
            g = w * (1 - u ** 2.2) + 0.002
            vs[i] += [pt - sd * g, pt + sd * g, pt + n * g * 0.9]
        for q in range(6):
            o = b + 3 * q
            for x, y in ((0, 1), (1, 2), (2, 0)):
                fs[i].append((o + x, o + y, o + 3 + y, o + 3 + x))
    for i, c in enumerate(VE):
        malla(vs[i], fs[i], mat("brizna%d" % i, c, 0.75), "p")
    for k in range(7 if not poco else 2):   # florcitas
        a = r.uniform(3.5, 6.0)
        e = r.uniform(0.25, 1.1)
        c = Vector((math.cos(a) * math.cos(e) * Rx, math.sin(a) * math.cos(e) * Ry, math.sin(e) * H)) * 1.05 + Vector((0, 0, 0.05))
        for j in range(5):
            w = 2 * math.pi * j / 5
            esf(c + Vector((0.045 * math.cos(w), -0.01, 0.045 * math.sin(w))), (0.032, 0.016, 0.032), mat("petalo", (255, 252, 246), 0.6), "f", 16)
        esf(c + Vector((0, -0.02, 0)), 0.025, mat("polen", (255, 200, 50), 0.5), "f", 16)
    cam(sc, (0, 0, 0.35), 2.2, height=1.3)
    return sc


def _trenza(pts, r, name="soga"):
    """Soga de tres hebras que dan vueltas alrededor de la curva."""
    P = [Vector(p) for p in pts]
    L = [0.0]
    for a, b in zip(P, P[1:]):
        L.append(L[-1] + (b - a).length)
    nor = None
    marco = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()
        nor = t.orthogonal().normalized() if nor is None else (nor - t * nor.dot(t)).normalized()
        marco.append((p, nor.copy(), t.cross(nor)))
    for h in range(3):
        f = [p + (n * math.cos(s / (r * 1.35) + h * 2.094) + b * math.sin(s / (r * 1.35) + h * 2.094)) * r * 0.52 for (p, n, b), s in zip(marco, L)]
        cordon(f, r * 0.60, mat("soga%d" % h, [(226, 176, 104), (206, 150, 82), (240, 196, 126)][h], 0.85), name, seg=12)


def soga39():
    """Soga con borla, acostada en ondas como una serpiente: la punta de adelante levanta la «cabeza»."""
    sc = setup()
    pts = [(-1.5 + 3.0 * i / 300, 0.34 * math.sin(2 * math.pi * 1.75 * i / 300) * (0.55 + 0.45 * math.sin(math.pi * i / 300)), 0.085) for i in range(301)]
    x, y, _ = pts[-1]
    _trenza(pts + [tuple(v) for v in curva([pts[-1], (x + 0.20, y + 0.08, 0.13), (x + 0.36, y + 0.06, 0.34), (x + 0.44, y - 0.02, 0.50)], 50)][1:], 0.085)
    c = Vector((x + 0.47, y - 0.04, 0.55))
    esf(c, (0.115, 0.115, 0.115), mat("nudo39", (232, 70, 80), 0.6), "soga", 32)
    for k in range(13):   # borla de hilos
        w = 2 * math.pi * k / 13
        d = Vector((0.5 + 0.18 * math.cos(w), 0.34 * math.sin(w), 0.10 + 0.30 * math.cos(w)))
        cordon(curva([c, c + d * 0.24, c + d * 0.42 + Vector((0, 0, -0.07))], 12), lambda t: 0.032 - 0.010 * t, mat("borla39r", (255, 120, 110) if k % 2 else (232, 70, 80), 0.8) if k % 2 else mat("nudo39", (232, 70, 80), 0.6), "soga")
    esf((-1.5, pts[0][1], 0.085), (0.07, 0.105, 0.105), mat("nudo39", (232, 70, 80), 0.6), "soga", 28)
    cam(sc, (0.2, 0, 0.3), 3.8, height=1.6)
    return sc


def coco39():
    sc = setup()
    r = random.Random(5)
    c = Vector((0, 0, 0.56))
    esf(c, (0.58, 0.56, 0.56), mat("coco39", (132, 84, 50), 0.9), "coco", 56)
    To = [mat("pelo39%d" % i, q, 0.9) for i, q in enumerate([(112, 70, 42), (164, 110, 68), (190, 136, 88)])]
    for k in range(260):   # pelitos pegados, de arriba abajo
        a, e = r.uniform(0, 2 * math.pi), r.uniform(-1.25, 1.2)
        f = [c + Vector((0.585 * math.cos(a + 0.05 * q) * math.cos(e - 0.09 * q), 0.565 * math.sin(a + 0.05 * q) * math.cos(e - 0.09 * q), 0.565 * math.sin(e - 0.09 * q))) for q in range(5)]
        cordon(f, lambda t: 0.011 - 0.007 * t, To[k % 3], "coco", seg=8)
    for g in (200, 270, 340):   # los tres puntitos del coco, mirando adelante y arriba
        w = math.radians(g)
        n = Vector((0.27 * math.cos(w), -0.80, 0.42 + 0.22 * math.sin(w))).normalized()
        o = esf(c + Vector((n.x * 0.575, n.y * 0.555, n.z * 0.555)), (0.082, 0.082, 0.03), mat("punto39", (66, 38, 26), 0.8), "coco", 28)
        o.rotation_mode, o.rotation_quaternion = "QUATERNION", n.to_track_quat("Z", "Y")
    cam(sc, (0, 0, 0.55), 1.4, height=0.9)
    return sc


def zapato39():
    """El zapatote rojo de la T-Rex: el mismo modelo de los zapatitos, más gordo y ancho, con velcro de estrella."""
    sc = setup()
    _zapato((0, 0, 0), (232, 48, 62), (255, 214, 70), (255, 255, 255), -32, 2.2)
    bpy.context.view_layer.update()
    for o in sc.objects:
        if o.type in ("MESH", "CURVE"):
            from mathutils import Matrix
            o.matrix_world = Matrix.Diagonal((1.14, 1.0, 1.0, 1)) @ o.matrix_world
    cam(sc, (0, 0, 0.5), 2.2, height=1.5)
    return sc


def pizza39():
    """Pizza gigante entera, parada como en un sueño: inclinada hacia el que mira, con queso que chorrea."""
    from mathutils import Matrix
    sc = setup()
    antes = set(sc.objects)
    r = random.Random(7)
    Ma, Qu = mat("masa39", (226, 160, 84), 0.8), mat("queso39", (255, 212, 92), 0.45)
    esf((0, 0, 0.05), (1.16, 1.16, 0.085), Ma, "p", 72)
    cordon([((1.10 + 0.018 * math.sin(7 * w) + 0.012 * math.sin(13 * w)) * math.cos(w), (1.10 + 0.018 * math.sin(7 * w)) * math.sin(w), 0.12) for w in [2 * math.pi * i / 180 for i in range(180)]], 0.125, Ma, "p", True, 24)
    esf((0, 0, 0.11), (1.03, 1.03, 0.055), mat("salsa39", (214, 58, 36), 0.5), "p", 64)
    n, vs, fs = 200, [], []
    for k, (q, z) in enumerate(((0.0, 0.195), (0.5, 0.192), (0.85, 0.18), (0.97, 0.165), (1.0, 0.135))):
        for i in range(n):
            w = 2 * math.pi * i / n
            R_ = 0.95 + 0.030 * math.sin(6 * w) + 0.024 * math.sin(11 * w + 1)
            vs.append((q * R_ * math.cos(w), q * R_ * math.sin(w), z + 0.006 * math.sin(5 * w + 7 * q)))
    for k in range(4):
        fs += [(k * n + i, (k + 1) * n + i, (k + 1) * n + (i + 1) % n, k * n + (i + 1) % n) for i in range(n)]
    malla(vs, fs, Qu, "p")
    for x, y in ((0.0, 0.10), (0.48, 0.34), (-0.46, 0.42), (-0.62, -0.18), (0.62, -0.22), (0.12, -0.58), (-0.28, -0.56), (0.05, 0.68)):
        esf((x, y, 0.205), (0.175, 0.175, 0.032), mat("pepe39", (206, 50, 42), 0.45), "p", 36)
        for j in range(4):
            a = r.uniform(0, 6.28)
            esf((x + 0.09 * math.cos(a), y + 0.09 * math.sin(a), 0.232), (0.022, 0.022, 0.008), mat("pepeb", (240, 120, 100), 0.5), "p", 12)
    for x, y in ((0.28, -0.20), (-0.24, -0.10), (0.33, 0.68), (-0.16, 0.44), (-0.74, 0.18), (0.78, 0.10), (0.42, -0.66)):
        cordon([(x + 0.065 * math.cos(w), y + 0.065 * math.sin(w), 0.222) for w in [2 * math.pi * i / 30 for i in range(30)]], 0.027, mat("aceit39", (58, 62, 48), 0.3), "p", True)
    for k in range(9):
        a, q = r.uniform(0, 6.28), r.uniform(0.2, 0.85)
        o = esf((q * math.cos(a), q * math.sin(a), 0.225), (0.085, 0.042, 0.014), mat("alba39", (70, 168, 74), 0.6), "p", 24)
        o.rotation_euler = (0, 0, r.uniform(0, 3.1))
    C = mat("corte39", (206, 120, 50), 0.7)
    for k in range(4):
        w = math.pi * k / 4 + 0.2
        cordon([(1.02 * math.cos(w) * t, 1.02 * math.sin(w) * t, 0.196) for t in (-1, -0.5, 0, 0.5, 1)], 0.011, C, "p")
    bpy.context.view_layer.update()
    T = Matrix.Translation((0, 0, 1.06)) @ Matrix.Rotation(math.radians(62), 4, "X")
    for o in [q for q in sc.objects if q not in antes]:
        o.matrix_world = T @ o.matrix_world
    bpy.context.view_layer.update()
    cam(sc, (0, 0, 1.06), 2.8, height=1.4)
    return sc


def soga39_larga():
    sc = setup()
    _trenza([(-2.0 + 4.0 * i / 500, 0, 0.10 - 0.05 * math.sin(math.pi * i / 500)) for i in range(501)], 0.062)
    for x in (-2.0, 2.0):
        esf((x, 0, 0.10), (0.06, 0.10, 0.10), mat("nudo39", (232, 70, 80), 0.6), "soga", 28)
    cam(sc, (0, 0, 0.1), 4.4, height=0.3)
    return sc


def melena39():
    """Melena de león de tela: aro de mechones gorditos en tres vueltas, con orejitas y el centro hueco (diámetro del hueco: 0,58 del total)."""
    sc = setup()
    T = [mat("mel39%d" % k, c, 0.9) for k, c in enumerate([(206, 104, 34), (240, 142, 46), (255, 184, 74)])]
    r = random.Random(4)
    cordon([(0.64 * math.cos(w), 0.02, 1.0 + 0.64 * math.sin(w)) for w in [2 * math.pi * i / 120 for i in range(120)]], 0.085, T[1], "melena", True, 20)
    for k, (n, c0, L, y, g) in enumerate(((18, 0.86, 0.36, 0.13, 0.175), (16, 0.81, 0.27, 0.02, 0.165), (14, 0.75, 0.18, -0.09, 0.145))):
        for i in range(n):   # pétalos de tela gorditos, en tres vueltas
            a = 2 * math.pi * (i + 0.5 * (k % 2)) / n
            q = c0 * r.uniform(0.98, 1.02)
            esf((q * math.cos(a), y + 0.02 * (i % 2), 1.0 + q * math.sin(a)), (g, 0.085, L * r.uniform(0.94, 1.06)), T[k], "melena", 40, (0, 90 - math.degrees(a) + 9, 0))
    for s_ in (-1, 1):       # orejitas
        c = Vector((s_ * 0.66, 0.10, 1.95))   # asoman por detrás de la melena, con el centro rosado (2/1: adelante y claras parecían ojos)
        esf(c, (0.215, 0.10, 0.255), T[0], "oreja", 36, (0, s_ * 24, 0))
        esf(c + Vector((s_ * 0.02, -0.075, 0.03)), (0.130, 0.05, 0.170), mat("oreja39r", (236, 128, 128), 0.8), "oreja", 32, (0, s_ * 24, 0))
    cam(sc, (0, 0, 1.0), 2.6, height=1.2)
    return sc


def rueda39():
    """La ruedita del carrito, suelta (azul con centro amarillo, como carrito31)."""
    sc = setup()
    A_, V, C = mat("rueda", (52, 116, 214), 0.4), mat("borde", (255, 206, 72), 0.35), mat("goma", (38, 74, 150), 0.6)
    cordon([(0.80 * math.cos(w), 0, 1.0 + 0.80 * math.sin(w)) for w in [2 * math.pi * i / 96 for i in range(96)]], 0.20, C, "goma", True, 24)
    esf((0, 0, 1.0), (0.72, 0.13, 0.72), A_, "rueda", 48)
    esf((0, -0.12, 1.0), (0.24, 0.12, 0.24), V, "centro", 32)
    for i in range(6):
        a = math.pi * i / 3
        esf((0.46 * math.sin(a), -0.11, 1.0 + 0.46 * math.cos(a)), (0.055, 0.05, 0.20), V, "rayo", 24, (0, math.degrees(a), 0))
    cam(sc, (0, 0, 1.0), 2.3, height=0.7)
    return sc


def espina39():
    """Espinita de cactus gordita, de punta redondeada, apenas curva y con brillo: no da miedo."""
    sc = setup()
    V_, C_ = mat("espi39", (96, 200, 92), 0.35), mat("espi39c", (190, 240, 130), 0.4)
    eje = curva([(0, 0, 0.0), (0.02, 0, 0.40), (0.12, 0, 0.85), (0.32, 0, 1.22)], 60)
    rad = lambda t: (0.27 * (1 - t) ** 0.8 + 0.085) * (1 if t > 0.16 else math.sqrt(max(0.02, 1 - ((0.16 - t) / 0.165) ** 2)))  # noqa: E731
    L_ = len(eje)
    pts, n = [], 72
    for k, c in enumerate(eje):
        d = (eje[min(k + 1, L_ - 1)] - eje[max(k - 1, 0)]).normalized()
        e1 = Vector((0, 1, 0))
        pts += [c + (e1 * math.cos(w) + d.cross(e1) * math.sin(w)) * rad(k / (L_ - 1)) for w in [2 * math.pi * i / n for i in range(n)]]
    malla(pts + [eje[0]], [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(L_ - 1) for i in range(n)] + [(i, (i + 1) % n, L_ * n) for i in range(n)], V_, "espina")
    esf(eje[-1], (0.084,) * 3, V_, "espina", 32)
    for k in (18, 30, 41):   # anillitos claros y gorditos
        cordon(pts[k * n:(k + 1) * n], 0.030, C_, "espina", True, 16)
    cam(sc, (0.1, 0, 0.65), 1.7, height=1.3)
    return sc


def cactus39():
    """Cactus redondito con gajos, pompones suaves en vez de pinches y una flor rosada arriba."""
    sc = setup()
    G1, n, nz, vs, fs = mat("cac39", (84, 186, 92), 0.55), 168, 40, [], []
    for j in range(nz + 1):
        e = -math.pi / 2 + math.pi * j / nz
        for i in range(n):
            w = 2 * math.pi * i / n
            q = 0.62 * (1 + 0.085 * abs(math.cos(6 * w)) ** 0.7 * math.cos(e))
            vs.append((q * math.cos(e) * math.cos(w), q * math.cos(e) * math.sin(w), max(0.0, 0.56 + 0.58 * math.sin(e))))
    fs = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(nz) for i in range(n)]
    malla(vs, fs, G1, "cactus")
    P_ = mat("pomp39", (255, 250, 222), 0.8)
    for g in range(12):
        w = 2 * math.pi * g / 12
        for e in (-0.55, -0.12, 0.32, 0.76):
            q = 0.62 * (1 + 0.085 * math.cos(e))
            c = Vector((q * math.cos(e) * math.cos(w), q * math.cos(e) * math.sin(w), 0.56 + 0.58 * math.sin(e)))
            o = (c - Vector((0, 0, 0.56))).normalized()
            for d in (Vector((0, 0, 0)), Vector((0, 0, 0.035)), Vector((-math.sin(w), math.cos(w), 0)) * 0.03, Vector((math.sin(w), -math.cos(w), 0)) * 0.03):
                esf(c + d + o * 0.008, (0.024, 0.024, 0.024), P_, "cactus", 14)
    Ro, z = mat("flor39", (255, 112, 170), 0.5), 1.15
    for k, (m, L, inc) in enumerate(((8, 0.25, 0.35), (6, 0.17, 0.9))):
        for i in range(m):
            a = 2 * math.pi * (i + 0.5 * k) / m
            u = Vector((math.cos(a) * math.cos(inc), math.sin(a) * math.cos(inc), math.sin(inc)))
            b = Vector((0, 0, z + 0.03 * k))
            cordon([b, b + u * L * 0.5, b + u * L], lambda t: 0.035 + 0.045 * math.sin(math.pi * min(1, 0.15 + 0.75 * t)), Ro if not k else mat("flor39b", (255, 168, 204), 0.5), "flor", seg=16)
    esf((0, 0, z + 0.10), (0.085, 0.085, 0.075), mat("polen39", (255, 210, 70), 0.5), "flor", 24)
    cam(sc, (0, 0, 0.7), 1.8, height=1.5)
    return sc


def estrella39():
    """Estrella de cinco puntas gordita y facetada en suave, con luz propia, borde más claro y rayitos."""
    sc = setup()
    E, B = mat("est39a", (255, 214, 60), 0.3, emis=0.45), mat("est39b", (255, 246, 190), 0.3, emis=0.9)
    n, vs, fs = 200, [], []
    caras = []
    for y, k in ((-0.20, 0.0), (-0.195, 0.18), (-0.17, 0.42), (-0.12, 0.68), (-0.05, 0.90), (0.0, 1.0), (0.05, 0.90), (0.12, 0.6), (0.16, 0.0)):
        fila = len(vs)
        caras.append(fila)
        for i in range(n):
            t = 2 * math.pi * i / n
            f = abs(((t * 5 / (2 * math.pi)) % 1) * 2 - 1)      # 1 en la punta
            r = 0.50 + 0.50 * f ** 1.25
            r = r * k if k > 0.5 else k * (0.55 + 0.45 * r)
            vs.append((r * math.sin(t), y * (1.15 if y < 0 else 1), 1.0 + r * math.cos(t)))
    for a, b in zip(caras, caras[1:]):
        fs += [(a + i, a + (i + 1) % n, b + (i + 1) % n, b + i) for i in range(n)]
    o = malla(vs, fs, E, "estrella")
    w = o.modifiers.new("w", "WELD")
    w.merge_threshold = 0.004
    s = o.modifiers.new("s", "SMOOTH")
    s.factor, s.iterations = 0.5, 3
    cordon([(x * 1.0, 0.0, z) for x, y, z in vs[caras[5]:caras[5] + n]], 0.035, B, "estrella", True)
    for i in range(10):   # rayitos sueltos alrededor
        t = 2 * math.pi * (i + 0.5) / 10 if i % 2 else 2 * math.pi * (i + 0.5) / 10
        r0, r1 = 1.02, 1.20 if i % 2 else 1.28
        cordon([(r0 * math.sin(t), 0, 1.0 + r0 * math.cos(t)), (r1 * math.sin(t), 0, 1.0 + r1 * math.cos(t))], lambda q: 0.034 - 0.018 * q, B, "rayo")
    cam(sc, (0, 0, 1.0), 2.8, height=1.1)
    return sc


OBJS = {"regalo39": regalo39, "etiqueta39_pies": lambda: etiqueta("pies"), "etiqueta39_pestanas": lambda: etiqueta("pestanas"), "etiqueta39_jorobas": lambda: etiqueta("jorobas"),
        "corona39": corona39, "monton39": monton39, "bolsa39_vacia": bolsa_vacia,
        "bolsa39": bolsa, "bolsa39_rota": lambda: bolsa(True), "regalo39_chico": regalo39_chico, "regalo39_abierto": regalo39_abierto,
        "zapatos39": zapatos39, "zapatito39": zapatito39, "balde39": balde, "balde39_vacio": lambda: balde(False), "pasto39": pasto, "pasto39_poco": lambda: pasto(True),
        "soga39": soga39, "coco39": coco39, "zapato39": zapato39, "pizza39": pizza39, "soga39_larga": soga39_larga, "estrella39": estrella39, "melena39": melena39, "espina39": espina39, "rueda39": rueda39, "cactus39": cactus39}

if __name__ == "__main__":
    for name, fn in OBJS.items():
        if M.ONLY and name not in M.ONLY:
            continue
        p = os.path.join(M.OUT, name + ".png")
        if os.path.exists(p):
            continue
        R._UNI.clear()
        sc = fn()
        fit(sc, 0.02)
        if os.environ.get("PRUEBA"):
            sc.render.resolution_percentage = int(os.environ["PRUEBA"])
            sc.eevee.taa_render_samples = 8
        M.render(sc, p)
        print("OK", name, flush=True)
