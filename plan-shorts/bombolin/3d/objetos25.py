"""Objetos 3D del día 25 («¡Lula le tiene miedo a Papá Noel!»):
  sleigh25        trineo de Papá Noel (rojo con filete dorado, patines dorados enrulados, asiento verde y bolsa
                  de regalos atrás), derecho
  sleigh25_crash  el mismo trineo caído de punta en un montón de nieve, con regalos desparramados
  sleigh25_vuelo  el trineo volando: Ramito adelante tirando de las riendas y Papá Noel sentado saludando
  sack25          la bolsa de regalos sola
  bell25          campanita dorada con moño rojo y hojitas (el regalo de Papá Noel para Lula)
Uso: python3 objetos25.py CARPETA_SALIDA [objeto ...]   (no pisa archivos que ya existan)
"""
import math
import os

import bpy  # noqa: F401
from mathutils import Vector  # noqa: F401

from objetos import cam, setup
from objetos4 import group, fit, R, box, tube, shine
from modelos import mat, sphere, cyl, torus, cone
import modelos as M

ROJO = (210, 35, 45)
DORADO = (245, 195, 60)
VERDE = (40, 140, 80)
NIEVE = (245, 250, 255)
REGALOS = [((60, 120, 240), (255, 220, 70)), ((70, 190, 90), (230, 45, 55)), ((255, 205, 40), (60, 120, 240)),
           ((230, 45, 55), (250, 250, 250))]


def _nuevos(antes):
    """Piezas nuevas de nivel superior (las que ya están dentro de un grupo se mueven con su grupo)."""
    return [o for o in bpy.data.objects if o.name not in antes and o.parent is None
            and o.type in ("MESH", "CURVE", "META", "EMPTY")]


def _regalo(loc, s, cols, rot=0.0):
    a = set(o.name for o in bpy.data.objects)
    box((0, 0, 0), (s, s, s * 0.9), mat(f"gift{cols[0]}", cols[0], 0.45), 0.04 * s / 0.3)
    box((0, 0, 0), (s * 1.02, s * 0.22, s * 0.92), mat(f"rib{cols[1]}", cols[1], 0.35), 0.02)
    box((0, 0, 0), (s * 0.22, s * 1.02, s * 0.92), mat(f"rib{cols[1]}", cols[1], 0.35), 0.02)
    for sx in (-1, 1):
        b = sphere((sx * s * 0.16, 0, s * 0.5), (s * 0.17, s * 0.08, s * 0.1), mat(f"rib{cols[1]}", cols[1], 0.35))
        b.rotation_euler = (0, sx * R(25), 0)
    group(_nuevos(a), loc, (0, 0, rot))


def _bolsa(loc, s=1.0):
    a = set(o.name for o in bpy.data.objects)
    Sk = mat("sack25", (175, 120, 70), 0.85)
    sphere((0, 0, 0.45), (0.55, 0.45, 0.5), Sk, name="sack")
    sphere((0, 0, 0.92), (0.3, 0.26, 0.12), Sk, name="sack")
    torus((0, 0, 0.88), 0.24, 0.04, mat("rope25", (230, 40, 50), 0.5))
    _regalo((-0.12, 0.0, 1.05), 0.28, REGALOS[0], R(15))
    _regalo((0.16, 0.05, 1.0), 0.24, REGALOS[1], R(-20))
    sphere((0.05, -0.05, 1.2), (0.09, 0.09, 0.09), mat("pomp25", (255, 220, 70), 0.4))
    group(_nuevos(a), loc, (0, 0, 0), s)


def _trineo():
    """Trineo (largo en X: frente a la derecha), con el asiento libre para Papá Noel. Devuelve la lista de piezas."""
    a = set(o.name for o in bpy.data.objects)
    Rd = mat("sleighred", ROJO, 0.4)
    Go = mat("sleighgold", DORADO, 0.3, metal=0.5)
    Gr = mat("sleighseat", VERDE, 0.6)
    # caja del trineo: fondo, laterales altos con curva, respaldo alto atrás y frente que se enrula
    box((-0.1, 0, 0.62), (1.9, 1.05, 0.2), Rd, 0.08)
    for sy in (-1, 1):
        box((-0.15, sy * 0.5, 0.92), (1.75, 0.1, 0.45), Rd, 0.06)
        tube([(-1.0, sy * 0.56, 1.14), (0.0, sy * 0.56, 1.1), (0.7, sy * 0.56, 1.0)], 0.035, Go)  # filete
    box((-0.98, 0, 1.15), (0.2, 1.05, 1.0), Rd, 0.1)        # respaldo
    tube([(-1.0, -0.56, 1.66), (-1.0, 0.0, 1.7), (-1.0, 0.56, 1.66)], 0.045, Go)
    tube([(0.7, -0.5, 0.75), (1.05, -0.5, 0.9), (1.15, -0.5, 1.2), (0.95, -0.5, 1.3), (0.88, -0.5, 1.12)], 0.09, Rd)
    tube([(0.7, 0.5, 0.75), (1.05, 0.5, 0.9), (1.15, 0.5, 1.2), (0.95, 0.5, 1.3), (0.88, 0.5, 1.12)], 0.09, Rd)
    box((0.85, 0, 0.88), (0.3, 1.0, 0.4), Rd, 0.08)
    box((-0.6, 0, 0.8), (0.6, 0.9, 0.22), Gr, 0.08)          # asiento
    # patines dorados enrulados adelante
    for sy in (-1, 1):
        y = sy * 0.48
        tube([(-1.15, y, 0.2), (-1.3, y, 0.12), (-1.0, y, 0.05), (0.6, y, 0.05), (1.25, y, 0.12), (1.5, y, 0.4),
              (1.45, y, 0.7), (1.25, y, 0.72), (1.22, y, 0.55)], 0.055, Go)
        for px in (-0.75, 0.0, 0.65):
            cyl((px, y, 0.32), 0.04, 0.5, Go)
    # estrellita dorada en el costado
    sphere((0.1, -0.57, 0.92), (0.11, 0.03, 0.11), Go)
    shine((-0.4, -0.58, 1.0), 1.4)
    return _nuevos(a)


def sleigh25():
    sc = setup()
    _trineo()
    _bolsa((-0.55, 0.0, 0.85), 0.8)
    group(_nuevos(set()), (0, 0, 0), (0, 0, R(-28)))
    cam(sc, (0, 0, 0.8), 3.2, height=2.6)
    return sc


def sleigh25_crash():
    sc = setup()
    tr = _trineo()
    bols = set(o.name for o in bpy.data.objects)
    _bolsa((-0.55, 0.0, 0.85), 0.8)
    piezas = tr + _nuevos(bols)
    # de punta en la nieve: girado hacia adelante y un poco de costado
    group(piezas, (0.0, 0.0, 0.35), (R(8), R(24), R(-28)))
    Sn = mat("snow25", NIEVE, 0.7)
    for (x, y, z, r) in [(0.9, 0.0, 0.1, 0.75), (1.4, 0.3, 0.05, 0.55), (0.5, -0.6, 0.05, 0.45), (1.3, -0.5, 0.1, 0.5),
                         (0.2, 0.4, 0.0, 0.4)]:
        sphere((x, y, z), (r, r * 0.9, r * 0.55), Sn)
    for k, (x, y, rot) in enumerate([(-1.7, -0.9, 20), (-0.6, -1.25, -15), (1.9, -0.9, 35), (-1.9, 0.4, -30)]):
        _regalo((x, y, 0.13), 0.3, REGALOS[k], R(rot))
    cam(sc, (0, 0, 0.6), 4.2, height=2.6)
    return sc


def sleigh25_vuelo():
    """Ramito adelante (tira de las riendas) y Papá Noel sentado en el trineo, saludando."""
    sc = setup()
    import invitados as I
    tr = _trineo()
    b0 = set(o.name for o in bpy.data.objects)
    _bolsa((-0.85, 0.45, 0.95), 0.55)
    bolsa = _nuevos(b0)
    n0 = set(o.name for o in bpy.data.objects)
    I._noel_geo(0, saluda=True)
    noel = _nuevos(n0)
    # Papá Noel sentado: se esconde la parte de abajo dentro de la caja, mirando hacia adelante-cámara
    group(noel, (-0.4, 0.0, 0.4), (0, 0, R(15)), 0.72)
    r0 = set(o.name for o in bpy.data.objects)
    I._reno_geo(0)
    reno = _nuevos(r0)
    group(reno, (2.7, 0.0, 0.55), (0, 0, R(55)), 0.72)
    Rp = mat("reins25", (120, 70, 40), 0.7)
    tube([(0.8, -0.3, 1.05), (1.6, -0.2, 1.0), (2.3, -0.15, 0.85)], 0.02, Rp)
    tube([(0.8, 0.3, 1.05), (1.6, 0.2, 1.0), (2.3, 0.15, 0.85)], 0.02, Rp)
    group(_nuevos(set()), (0, 0, 0), (0, 0, R(-22)))
    cam(sc, (0.6, 0, 0.9), 4.6, height=2.4)
    return sc


def sack25():
    sc = setup()
    _bolsa((0, 0, 0), 1.0)
    cam(sc, (0, 0, 0.6), 1.8, height=1.6)
    return sc


def bell25():
    sc = setup()
    Go = mat("bellgold", DORADO, 0.25, metal=0.6)
    # campana: perfil girado (cono redondeado + borde)
    # campana torneada (perfil girado): copa redonda arriba, cintura y boca abierta hacia afuera
    prof = [(0.001, 1.08), (0.16, 1.06), (0.25, 1.0), (0.29, 0.9), (0.3, 0.75), (0.32, 0.6), (0.37, 0.45),
            (0.46, 0.32), (0.54, 0.24), (0.56, 0.2), (0.5, 0.2), (0.42, 0.26)]
    me = bpy.data.meshes.new("bell25")
    n = 64
    vs, fs = [], []
    for i in range(n):
        a = 2 * math.pi * i / n
        for (r, z) in prof:
            vs.append((r * math.cos(a), r * math.sin(a), z))
    k = len(prof)
    for i in range(n):
        j = (i + 1) % n
        for q in range(k - 1):
            fs.append((i * k + q, j * k + q, j * k + q + 1, i * k + q + 1))
    me.from_pydata(vs, [], fs)
    me.update()
    for f_ in me.polygons:
        f_.use_smooth = True
    ob = bpy.data.objects.new("bell25", me)
    bpy.context.scene.collection.objects.link(ob)
    ob.data.materials.append(Go)
    sol = ob.modifiers.new("sol", "SOLIDIFY")
    sol.thickness = 0.03
    sphere((0, 0, 0.12), (0.12, 0.12, 0.12), mat("clapper25", (200, 150, 40), 0.3, metal=0.5))
    Rd = mat("bow25", (220, 35, 45), 0.45)
    for sx in (-1, 1):
        b = sphere((sx * 0.22, -0.05, 1.18), (0.22, 0.09, 0.13), Rd)
        b.rotation_euler = (0, sx * R(18), 0)
        t = sphere((sx * 0.14, -0.08, 0.98), (0.06, 0.04, 0.2), Rd)
        t.rotation_euler = (0, sx * R(-20), 0)
    sphere((0, -0.08, 1.16), (0.09, 0.08, 0.09), Rd)
    Hl = mat("holly25", (40, 150, 70), 0.5)
    for sx in (-1, 1):
        h = sphere((sx * 0.38, 0.05, 1.12), (0.2, 0.04, 0.09), Hl)
        h.rotation_euler = (0, sx * R(-25), 0)
    for dx in (-0.06, 0.06, 0.0):
        sphere((dx, -0.02, 1.3 + (0.05 if dx == 0 else 0)), (0.05, 0.05, 0.05), mat("berry25", (230, 30, 40), 0.3))
    cam(sc, (0, 0, 0.7), 1.8, height=1.5)
    return sc


OBJS = dict(sleigh25=sleigh25, sleigh25_crash=sleigh25_crash, sleigh25_vuelo=sleigh25_vuelo, sack25=sack25,
            bell25=bell25)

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
