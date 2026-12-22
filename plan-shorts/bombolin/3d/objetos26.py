"""Objetos 3D del día 26 («¡Papá Noel se enfermó!»):
  thermo26        termómetro gigante de juguete con la columna roja bien alta (fiebre) y una carita de sol arriba
  thermo26_ok     el mismo con la columna baja (sin fiebre)
  steto26         estetoscopio (para colgar del cuello de Bombolín)
  pot26           olla roja con dos asas; pot26_sopa: con la sopa de estrellitas y vapor
  soup26          plato hondo con sopa de estrellitas humeante y cuchara
  potato26        papa            pepper26  pimentero          pepperpile26  nube de pimienta derramada
  tissue26        pañuelo hecho un bollito       tissuebox26  caja de pañuelos       trash26  tachito de basura
  germ26 / germ26b  los bichitos (gérmenes) de peluche, verde y violeta, con cara traviesa
  cobija26        cobija de cuadros sobre el que duerme en la cama (se pone delante)
Uso: python3 objetos26.py CARPETA_SALIDA [objeto ...]   (no pisa archivos que ya existan)
"""
import math
import os
import random

import bpy  # noqa: F401

from objetos import cam, setup
from objetos4 import fit, R, box, tube, shine, shape, star_pts
from modelos import mat, sphere, cyl, torus, cone, eye, mouth
import modelos as M

ROJO = (225, 40, 50)


def _termo(alto):
    sc = setup()
    Wh = mat("t_body", (250, 250, 252), 0.35)
    Bl = mat("t_blue", (70, 150, 240), 0.4)
    Rd = mat("t_red", ROJO, 0.3)
    Gr = mat("t_groove", (205, 215, 232), 0.5)
    box((0, 0, 1.75), (0.72, 0.34, 2.9), Bl, 0.34)
    box((0, -0.08, 1.75), (0.56, 0.34, 2.7), Wh, 0.27)
    sphere((0, 0, 0.32), (0.52, 0.36, 0.5), Bl)
    sphere((0, -0.14, 0.32), (0.4, 0.32, 0.38), Rd)
    shine((-0.15, -0.46, 0.45), 1.4)
    box((0, -0.25, 1.7), (0.17, 0.06, 2.3), Gr, 0.08)
    top = 0.55 + alto * 2.25
    box((0, -0.28, (0.5 + top) / 2), (0.17, 0.08, top - 0.5), Rd, 0.08)
    sphere((0, -0.28, top), (0.085, 0.045, 0.085), Rd)
    Nk = mat("t_ink", (60, 70, 100), 0.6)
    for k in range(8):
        z = 0.85 + k * 0.27
        largo = 0.15 if k % 2 == 0 else 0.09
        box((0.12 + largo / 2, -0.26, z), (largo, 0.03, 0.035), Nk, 0.012)
    return sc


def thermo26():
    sc = _termo(0.97)
    cam(sc, (0, 0, 1.5), 3.6, height=1.7)
    return sc


def thermo26_ok():
    sc = _termo(0.34)
    cam(sc, (0, 0, 1.5), 3.6, height=1.7)
    return sc


def steto26():
    sc = setup()
    Tu = mat("st_tube", (45, 95, 200), 0.4)
    Me = mat("st_metal", (225, 230, 238), 0.2, metal=0.5)
    # collar abierto arriba (cuelga del cuello) y campana grande sobre la panza
    tube([(-0.62, 0.1, 1.55), (-0.66, -0.12, 1.2), (-0.42, -0.3, 0.78), (0, -0.36, 0.62), (0.42, -0.3, 0.78),
          (0.66, -0.12, 1.2), (0.62, 0.1, 1.55)], 0.065, Tu)
    tube([(0, -0.36, 0.62), (0.03, -0.4, 0.4), (0.16, -0.42, 0.24), (0.3, -0.42, 0.16)], 0.06, Tu)
    c = cyl((0.36, -0.46, 0.12), 0.24, 0.12, Me)
    c.rotation_euler = (R(90), 0, 0)
    d = cyl((0.36, -0.54, 0.12), 0.17, 0.05, mat("st_red", ROJO, 0.4))
    d.rotation_euler = (R(90), 0, 0)
    shine((0.29, -0.59, 0.2), 1.0)
    for s in (-1, 1):
        sphere((s * 0.62, 0.1, 1.58), (0.09, 0.09, 0.09), Me)
    cam(sc, (0, 0, 0.8), 2.0, height=1.0)
    return sc


def _estrellitas(n, r, z, semilla=3):
    St = mat("pasta", (255, 235, 130), 0.5)
    random.seed(semilla)
    for k in range(n):
        a, q = random.random() * 6.28, r * math.sqrt(random.random())
        shape(star_pts(5, 0.085, 0.045, random.random()), St, depth=0.03, bevel=0.012,
              loc=(q * math.cos(a), q * math.sin(a), z), rot=(0, 0, 0))
    for k in range(5):
        a, q = random.random() * 6.28, r * math.sqrt(random.random())
        cyl((q * math.cos(a), q * math.sin(a), z), 0.07, 0.04, mat("zana", (255, 130, 40), 0.5))


def _vapor(z, ancho=0.3):
    V = mat("vapor", (255, 255, 255), 0.9, emis=0.25, alpha=0.62)
    for k in (-1, 0, 1):
        x = k * ancho
        tube([(x, 0, z), (x + 0.1, 0, z + 0.22), (x - 0.08, 0, z + 0.44), (x + 0.05, 0, z + 0.68)], 0.05, V,
             radii=[0.5, 1.0, 0.9, 0.2])


def _olla(sopa):
    sc = setup()
    Rd = mat("olla", (230, 60, 60), 0.3)
    Me = mat("olla_m", (240, 240, 245), 0.25, metal=0.3)
    cyl((0, 0, 0.42), 0.72, 0.8, Rd)
    torus((0, 0, 0.82), 0.72, 0.06, Me)
    for s in (-1, 1):
        t = torus((s * 0.8, 0, 0.6), 0.16, 0.055, Me)
        t.rotation_euler = (R(90), 0, 0)
    cyl((0, 0, 0.76), 0.68, 0.06, mat("caldo", (255, 190, 80), 0.25) if sopa else mat("agua", (150, 215, 250), 0.15))
    if sopa:
        _estrellitas(18, 0.55, 0.81)
        _vapor(0.95, 0.32)
    shine((-0.35, -0.68, 0.55), 2.0)
    cam(sc, (0, 0, 0.6), 2.4, height=2.4)
    return sc


def soup26():
    sc = setup()
    Bw = mat("plato", (80, 165, 245), 0.3)
    W = mat("plato2", (255, 255, 255), 0.3)
    b = sphere((0, 0, 0.42), (0.75, 0.75, 0.44), Bw)
    bpy.context.view_layer.objects.active = b
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.bisect(plane_co=(0, 0, 0.42), plane_no=(0, 0, 1), clear_outer=True)
    bpy.ops.object.mode_set(mode="OBJECT")
    torus((0, 0, 0.42), 0.75, 0.05, W)
    cyl((0, 0, 0.03), 0.36, 0.08, W)
    cyl((0, 0, 0.38), 0.7, 0.05, mat("caldo", (255, 190, 80), 0.25))
    _estrellitas(16, 0.55, 0.42)
    _vapor(0.55, 0.3)
    Me = mat("cuch", (225, 230, 238), 0.2, metal=0.5)
    tube([(0.3, 0.1, 0.45), (0.65, 0.12, 0.72), (0.98, 0.12, 0.98)], 0.045, Me)
    cam(sc, (0, 0, 0.55), 2.2, height=2.4)
    return sc


def potato26():
    sc = setup()
    P = mat("papa", (214, 170, 105), 0.8)
    o = sphere((0, 0, 0.5), (0.68, 0.5, 0.48), P, seg=64)
    o.rotation_euler = (0, R(-14), 0)
    sphere((0.32, 0, 0.62), (0.36, 0.38, 0.34), P)
    D = mat("papa2", (160, 115, 65), 0.8)
    for x, z in ((-0.35, 0.6), (-0.05, 0.38), (0.2, 0.75), (0.42, 0.5), (-0.2, 0.78)):
        sphere((x, -0.47 + abs(x) * 0.1, z), (0.05, 0.03, 0.035), D)
    cam(sc, (0, 0, 0.5), 1.6, height=1.2)
    return sc


def pepper26():
    sc = setup()
    G = mat("pim_g", (235, 245, 250), 0.1, alpha=0.75)
    cyl((0, 0, 0.5), 0.34, 0.9, G)
    cyl((0, 0, 0.4), 0.29, 0.66, mat("pim", (70, 55, 50), 0.9))
    cyl((0, 0, 1.02), 0.37, 0.2, mat("pim_t", (60, 65, 80), 0.3))
    sphere((0, 0, 1.12), (0.37, 0.37, 0.18), mat("pim_t", (60, 65, 80), 0.3))
    box((0, -0.34, 0.5), (0.44, 0.04, 0.34), mat("etiq", (255, 225, 90), 0.5), 0.02)
    for dx, dz in ((-0.1, 0.04), (0.08, 0.08), (0.02, -0.08)):
        sphere((dx, -0.37, 0.5 + dz), (0.035, 0.015, 0.035), mat("pim", (70, 55, 50), 0.9))
    for a in range(6):
        sphere((0.17 * math.cos(a * 1.05), 0.17 * math.sin(a * 1.05) - 0.08, 1.27), (0.025, 0.025, 0.015),
               mat("ag", (20, 20, 25), 0.5))
    cam(sc, (0, 0, 0.65), 1.6, height=1.7)
    return sc


def pepperpile26():
    """Montoncito de pimienta en el piso: loma baja de granitos oscuros y granitos sueltos alrededor."""
    sc = setup()
    random.seed(7)
    N = mat("pimlom", (96, 74, 62), 0.95)
    P, P2 = mat("pim", (48, 36, 34), 0.9), mat("pim2", (150, 118, 92), 0.9)
    sphere((0, 0, 0.0), (0.7, 0.5, 0.26), N, seg=48)
    for k in range(190):
        a, q = random.random() * 6.28, random.random() ** 0.5 * (1.0 if k < 140 else 1.55)
        z = 0.26 * math.sqrt(max(0.0, 1 - q * q))
        r = 0.022 + random.random() * 0.016
        sphere((0.7 * q * math.cos(a), 0.5 * q * math.sin(a), z + 0.01), (r, r, r), P if k % 4 else P2, seg=8)
    cam(sc, (0, 0, 0.2), 2.4, height=1.3)
    return sc


def tissue26():
    sc = setup()
    W = mat("pan", (252, 252, 255), 0.9)
    random.seed(11)
    for k in range(22):
        a, b = random.random() * 6.28, random.random() * 3.14
        o = sphere((0.24 * math.cos(a) * math.sin(b), 0.24 * math.sin(a) * math.sin(b), 0.4 + 0.24 * math.cos(b)),
                   (0.26, 0.09, 0.2), W, seg=20)
        o.rotation_euler = (random.random() * 3, random.random() * 3, random.random() * 3)
    cam(sc, (0, 0, 0.4), 1.3, height=0.9)
    return sc


def tissuebox26():
    sc = setup()
    box((0, 0, 0.36), (1.15, 0.75, 0.7), mat("cajap", (255, 120, 170), 0.5), 0.08)
    for x, z in ((-0.36, 0.5), (0.0, 0.3), (0.36, 0.5), (-0.3, 0.17), (0.32, 0.17)):
        sphere((x, -0.38, z), (0.08, 0.02, 0.08), mat("cajap2", (255, 245, 250), 0.5))
    W = mat("pan", (252, 252, 255), 0.9)
    cone((0, 0, 0.95), 0.3, 0.05, 0.6, W)
    for a in range(5):
        cone((0.12 * math.cos(a * 1.25), 0.08 * math.sin(a * 1.25), 0.92), 0.17, 0.02, 0.5, W,
             rot=(0.35 * math.sin(a * 1.25), 0.45 * math.cos(a * 1.25), 0))
    cam(sc, (0, 0, 0.6), 1.7, height=1.6)
    return sc


def trash26():
    """Papelera: cesto derecho con paredes que se abren un poquito, tres aros en relieve, borde grueso y un papel."""
    sc = setup()
    B, B2 = mat("bote", (70, 185, 120), 0.4), mat("bote2", (45, 145, 92), 0.4)
    for k in range(23):  # pared: aros apretados (sin cono con subdivisión, que terminaba en punta)
        z = 0.05 + k * 0.05
        cyl((0, 0, z), 0.42 + 0.13 * k / 22, 0.056, B)
    torus((0, 0, 0.05), 0.40, 0.05, B2)
    for z, r in ((0.42, 0.468), (0.78, 0.51)):
        torus((0, 0, z), r, 0.028, B2)
    torus((0, 0, 1.18), 0.56, 0.065, B2)
    cyl((0, 0, 1.15), 0.51, 0.04, mat("bote3", (30, 80, 55), 0.9))
    W = mat("bl", (252, 252, 255), 0.8)
    random.seed(4)
    for k in range(9):  # bollito de papel que asoma
        sphere((-0.14 + random.random() * 0.24, -0.08 + random.random() * 0.12, 1.2 + random.random() * 0.12),
               (0.12, 0.11, 0.1), W, seg=16)
    cam(sc, (0, 0, 0.6), 1.9, height=1.8)
    return sc


def _germen(col, iris):
    sc = setup()
    G = mat("germ", col, 0.7, sss=0.1)
    sphere((0, 0, 0.7), (0.5, 0.45, 0.48), G, seg=64)
    n = 26
    for k in range(n):
        z = 1 - 2 * (k + 0.5) / n
        a = k * 2.4
        q = math.sqrt(1 - z * z)
        d = (q * math.cos(a), q * math.sin(a), z)
        if d[1] < -0.55:
            continue
        c = (d[0] * 0.56, d[1] * 0.5, 0.7 + d[2] * 0.54)
        sphere(c, (0.1, 0.1, 0.1), G, seg=20)
        sphere((c[0] * 1.16, c[1] * 1.16, 0.7 + (c[2] - 0.7) * 1.16), (0.075, 0.075, 0.075), G, seg=20)
    for x in (-0.18, 0.18):
        eye(x, -0.36, 0.8, 0.13, iris, False, G)
    mouth(0, -0.47, 0.55, 0.22, 1, tooth=True)
    cam(sc, (0, 0, 0.7), 1.6, height=1.0)
    return sc


def cobija26():
    """Cobija de cuadros abultada: tapa del pecho para abajo al que está en la cama (va delante de él)."""
    sc = setup()
    cols = [(230, 60, 70), (250, 245, 235), (60, 150, 90)]
    nx, nz = 8, 5
    for i in range(nx):
        for j in range(nz):
            u, v = (i + 0.5) / nx * 2 - 1, (j + 0.5) / nz
            y = -0.75 * math.cos(u * 1.35) * math.sin(math.pi * min(1.0, 0.18 + v * 0.75))
            z = 1.05 * v * (1 - 0.35 * u * u) + 0.12
            o = box((u * 1.35, y, z), (0.36, 0.22, 0.27), mat(f"cob{(i + j) % 3}", cols[(i + j) % 3], 0.9), 0.1)
            o.rotation_euler = (R(-28 * v), 0, R(38 * u))
    t = [(u / 10 * 1.45, -0.62 * math.cos(u / 10 * 1.35), 1.2 * (1 - 0.35 * (u / 10) ** 2) + 0.02) for u in range(-10, 11)]
    tube(t, 0.13, mat("cob_b", (252, 250, 245), 0.9))
    cam(sc, (0, 0, 0.6), 3.2, height=1.2)
    return sc


def spoon22():
    """Cuchara de madera para revolver la olla (la pide trabajos.py: «mezclar»)."""
    sc = setup()
    Wd = mat("sp_wood", (222, 160, 92), 0.55)
    Dk = mat("sp_wood2", (190, 122, 62), 0.6)
    tube([(0, 0, 0.75), (0, -0.02, 1.6), (0, 0, 2.6)], 0.085, Wd)
    sphere((0, 0, 2.62), (0.11, 0.1, 0.11), Wd)
    sphere((0, 0, 0.42), (0.34, 0.15, 0.46), Wd)
    sphere((0, -0.1, 0.42), (0.25, 0.08, 0.36), Dk)
    cam(sc, (0, 0, 1.35), 3.2, height=1.6)
    return sc


def lavabo26():
    """Palangana con agua, espuma y un jabón rosa sobre un banquito de madera (lavarse las manos)."""
    sc = setup()
    Wd, Wd2 = mat("ban", (225, 165, 100), 0.55), mat("ban2", (195, 130, 72), 0.6)
    for x in (-0.36, 0.36):
        for y in (-0.22, 0.22):
            cyl((x, y, 0.24), 0.07, 0.48, Wd2)
    box((0, 0, 0.52), (1.0, 0.72, 0.12), Wd, 0.05)
    Az, Wh = mat("pal", (70, 160, 240), 0.35), mat("pal2", (250, 250, 252), 0.35)
    for k in range(15):
        z = 0.6 + k * 0.03
        cyl((0, 0, z), 0.44 + 0.2 * (k / 14) ** 0.7, 0.036, Az)
    torus((0, 0, 1.03), 0.64, 0.05, Wh)
    cyl((0, 0, 1.0), 0.61, 0.03, mat("agua", (150, 215, 250), 0.1))
    Es = mat("espu", (252, 253, 255), 0.5)
    random.seed(3)
    for k in range(34):
        a, q = random.random() * 6.28, 0.52 * random.random() ** 0.5
        r = 0.07 + random.random() * 0.09
        sphere((q * math.cos(a), q * math.sin(a), 1.03 + r * 0.45), (r, r, r), Es, seg=20)
    box((0.3, -0.36, 1.13), (0.32, 0.18, 0.13), mat("jab", (255, 130, 175), 0.35), 0.06)
    cam(sc, (0, 0, 0.6), 1.9, height=2.0)
    return sc


OBJS = dict(lavabo26=lavabo26, spoon22=spoon22, thermo26=thermo26, thermo26_ok=thermo26_ok, steto26=steto26, pot26=lambda: _olla(False),
            pot26_sopa=lambda: _olla(True), soup26=soup26, potato26=potato26, pepper26=pepper26,
            pepperpile26=pepperpile26, tissue26=tissue26, tissuebox26=tissuebox26, trash26=trash26,
            germ26=lambda: _germen((120, 215, 70), (120, 40, 150)),
            germ26b=lambda: _germen((180, 110, 235), (40, 130, 80)), cobija26=cobija26)

if __name__ == "__main__":
    prueba = bool(os.environ.get("PRUEBA"))
    for name, fn in OBJS.items():
        if M.ONLY and name not in M.ONLY:
            continue
        p = os.path.join(M.OUT, name + ".png")
        if os.path.exists(p):
            continue
        if name == "pot26":  # la misma cámara que pot26_sopa (si no, la olla salta al aparecer la sopa)
            sc = _olla(True)
            fit(sc, 0.05)
            c_ = sc.camera
            guarda = (c_.matrix_world.copy(), c_.data.ortho_scale, c_.data.shift_x, c_.data.shift_y)
            M._mats.clear()
            sc = fn()
            c_ = sc.camera
            c_.matrix_world, c_.data.ortho_scale, c_.data.shift_x, c_.data.shift_y = guarda
        else:
            sc = fn()
            fit(sc, 0.05)
        if prueba:
            sc.render.resolution_x = sc.render.resolution_y = 360
            sc.eevee.taa_render_samples = 8
        M.render(sc, p)
        print("OK", name, flush=True)
