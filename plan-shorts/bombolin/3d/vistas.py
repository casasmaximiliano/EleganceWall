"""Vistas del mundo 3D de Bombolín: cada escenario renderizado desde varias cámaras, con color + profundidad + JSON.

Contrato: plan-shorts/bombolin/mundo3d.md. Para cada tema y vista escribe en CARPETA:
  <tema>_<vista>.png     color 2560x1440 RGBA (cielo transparente en exteriores)
  <tema>_<vista>_z.png   profundidad 16 bits: d = near + v/65535*(far-near) (z de cámara); cielo = 65535
  <tema>_<vista>.json    cámara, near/far, piso_z, polígono caminable, lugares, alto_personajes y vuelo
y una hoja de control por tema: hoja_<tema>.jpg (vistas, profundidad en falso color, lugares y piso caminable).

Uso: python3 vistas.py CARPETA [tema ...] [--vistas general,izq] [--force] [--samples 20] [--preview] [--hojas]
  --force    vuelve a renderizar aunque los archivos existan (si no, se saltean)
  --preview  render rápido a 640x360 en CARPETA/preview (para encuadrar cámaras)
  --hojas    solo rehace JSON y hojas de control (sin renderizar)
Temas: room cuarto_noche cuarto_navidad pueblo_navidad cocina_navidad cocina bath meadow night show snow pista plaza bosque casaabu playa (cuarto_noche = el cuarto de noche; show = escenario con telón, tarima y foco; pista = pista de carrera recta).

La vista «general» usa exactamente la cámara de escenarios.camera() (loc (0,-10,2.2), lente 32, mirando a (0,6,1.3)).
Lo que se agrega acá (paredes de los costados decoradas, puerta, ropero, inodoro, bañera, lomas alrededor del prado)
queda fuera del cuadro de la vista general, así esa vista sigue igual que hoy.
"""
import glob
import json
import math
import os
import shutil
import sys

import numpy as np

ARGS = sys.argv[1:]
OUT = ARGS[0]
FORCE = "--force" in ARGS
PREVIEW = "--preview" in ARGS
SOLO_HOJAS = "--hojas" in ARGS
SAMPLES = int(ARGS[ARGS.index("--samples") + 1]) if "--samples" in ARGS else 40
VISTAS_PEDIDAS = ARGS[ARGS.index("--vistas") + 1].split(",") if "--vistas" in ARGS else None
_skip = {ARGS.index(a) + 1 for a in ("--samples", "--vistas") if a in ARGS}
TEMAS_PEDIDOS = [a for i, a in enumerate(ARGS[1:], 1) if not a.startswith("--") and i not in _skip]
os.makedirs(OUT, exist_ok=True)

sys.argv = [sys.argv[0], OUT, "__ninguno__"]  # escenarios.py no renderiza nada al importarlo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402
import escenarios as S  # noqa: E402
import calidad as Q  # noqa: E402  (1/1: césped, hojas, corteza, nubes…)
from escenarios import mat, sph, cyl, cone, cube, rod, torus, disc, flat, star, slab, tiles, tree  # noqa: E402

W = 640 if PREVIEW else int(os.environ.get("BOMBOLIN_ANCHO", 2560))  # BOMBOLIN_ANCHO=960: pruebas rápidas
H = W * 9 // 16
LENS, SENSOR = 32.0, 36.0
GENERAL = dict(loc=(0, -10, 2.2), target=(0, 6, 1.3), lens=32)
PROP = {"PIPO": 1.0, "TOTO": 0.9, "LULA": 0.62, "ZUMBI": 0.5, "ABU": 0.75}
LIFT = {"LULA": 0.33, "ZUMBI": 0.30}  # altura de vuelo de hoy (episode.py), en fracción de la altura de la imagen


# ------------------------------------------------------------------ geometría de cámara (sin Blender, igual que el motor)
def rot_matrix(rx, ry, rz):
    """Matriz de rotación de un euler XYZ de Blender (mundo <- cámara)."""
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Rz @ Ry @ Rx


def look_euler(loc, target):
    q = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y")
    e = q.to_euler("XYZ")
    return [e.x, e.y, e.z]


class Cam:
    def __init__(self, loc, rot, lens, w=W, h=H, sensor=SENSOR):
        self.loc = np.array(loc, float)
        self.R = rot_matrix(*rot)
        self.f = lens / sensor * w  # focal en píxeles (sensor ajustado al ancho)
        self.w, self.h = w, h

    def cam_coords(self, P):
        return self.R.T @ (np.array(P, float) - self.loc)

    def project(self, P):
        """Punto del mundo -> (u, v) en píxeles (v hacia abajo) y profundidad (z de vista, positiva)."""
        x, y, z = self.cam_coords(P)
        d = -z
        return self.w / 2 + self.f * x / d, self.h / 2 - self.f * y / d, d

    def halfplane(self, kind, val, height=0.0):
        """Semiplano del piso (a, b, c: a*x + b*y + c >= 0) para puntos P=(x, y, piso + height) que cumplen
        u >= val (kind 'u>='), u <= val, v >= val o v <= val, o profundidad <= val ('d<=')."""
        def lin(fun):
            o = fun(np.array([0.0, 0.0, height]))
            ax = fun(np.array([1.0, 0.0, height])) - o
            ay = fun(np.array([0.0, 1.0, height])) - o
            return ax, ay, o
        Rt = self.R.T
        cx = lambda P: (Rt @ (P - self.loc))[0]  # noqa: E731
        cy = lambda P: (Rt @ (P - self.loc))[1]  # noqa: E731
        dz = lambda P: -(Rt @ (P - self.loc))[2]  # noqa: E731
        if kind in ("u>=", "u<="):  # f*x/d >= (val - w/2)  <=>  f*x - (val-w/2)*d >= 0
            k = val - self.w / 2
            a, b, c = lin(lambda P: self.f * cx(P) - k * dz(P))
        elif kind in ("v>=", "v<="):  # v = h/2 - f*y/d >= val  <=>  (h/2-val)*d - f*y >= 0
            k = self.h / 2 - val
            a, b, c = lin(lambda P: k * dz(P) - self.f * cy(P))
        else:  # d <= val
            a, b, c = lin(lambda P: val - dz(P))
        return (a, b, c) if kind in ("u>=", "v>=", "d<=") else (-a, -b, -c)


def clip(poly, hp):
    """Sutherland-Hodgman: recorta un polígono (lista de (x, y)) con el semiplano a*x+b*y+c >= 0."""
    a, b, c = hp
    out = []
    n = len(poly)
    for i in range(n):
        P, Q = poly[i], poly[(i + 1) % n]
        fp, fq = a * P[0] + b * P[1] + c, a * Q[0] + b * Q[1] + c
        if fp >= 0:
            out.append(P)
        if (fp >= 0) != (fq >= 0):
            t = fp / (fp - fq)
            out.append((P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])))
    return out


def inside(poly, p):
    x, y = p
    r = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            r = not r
    return r


def heights(piso=0.0):
    """Alturas de los personajes en unidades del mundo: en la vista general, Bombolín parado en el centro del piso
    con los pies a 0,97 H mide 0,45 H (como hoy); los demás en proporción. Vuelo: el mismo alto que hoy."""
    g = Cam(GENERAL["loc"], look_euler(GENERAL["loc"], GENERAL["target"]), GENERAL["lens"], 2560, 1440)
    # punto del piso que cae en v = 0,97 H en el centro de la imagen
    lo, hi = -9.0, 30.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if g.project((0, mid, piso))[1] > 0.97 * 1440:
            lo = mid
        else:
            hi = mid
    y0 = (lo + hi) / 2

    def alto(frac):
        lo, hi = 0.0, 10.0
        for _ in range(60):
            mid = (lo + hi) / 2
            if g.project((0, y0, piso))[1] - g.project((0, y0, piso + mid))[1] < frac * 1440:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
    hp = alto(0.45)
    alto_p = {k: round(hp * v, 3) for k, v in PROP.items()}
    vuelo = {k: round(alto(f), 3) for k, f in LIFT.items()}
    return alto_p, vuelo, y0


# ------------------------------------------------------------------ decorado que falta para las vistas nuevas
def door(x, y, facing, col, z=0.0, w=1.9, h=3.7, star_col=(255, 220, 90)):
    """Puerta en una pared lateral (facing=+1: pared izquierda, mira hacia +x; -1: pared derecha)."""
    fx = x + facing * 0.06
    cube((x, y, z + h / 2 + 0.1), (0.12, w / 2 + 0.22, h / 2 + 0.2), mat("doorframe", (255, 255, 255), 0.4), 0.05)
    cube((fx, y, z + h / 2), (0.1, w / 2, h / 2), mat(f"door{col}", col, 0.5), 0.05)
    for dz in (0.9, 2.4):  # tableros en relieve
        cube((fx + facing * 0.08, y, z + dz), (0.04, w / 2 - 0.25, 0.55), mat(f"doorp{col}", tuple(min(255, c + 25) for c in col), 0.5), 0.04)
    s = star((0, 0, 0), 0.32, mat("doorstar", star_col, 0.4), 0.05)
    s.location = (fx + facing * 0.13, y, z + 3.2)
    s.rotation_euler = (0, 0, facing * math.pi / 2)
    sph((fx + facing * 0.16, y - facing * (w / 2 - 0.25), z + 1.75), (0.11,) * 3, mat("knob", (255, 200, 70), 0.25))


def wall_paper_side(xw, facing, y0, y1, wall=True):
    """Friso celeste, moldura y empapelado de lunares y estrellas en una pared lateral del cuarto."""
    xi = xw + facing * 0.22
    cube((xi, (y0 + y1) / 2, 0.9), (0.06, (y1 - y0) / 2, 0.9), mat("wainscot", (150, 210, 245), 0.7), 0.02)
    rod((xi + facing * 0.08, y0, 1.82), (xi + facing * 0.08, y1, 1.82), 0.09, mat("trim", (255, 255, 255), 0.4))
    k = 0
    y = y0 + 0.4
    while y < y1:
        cube((xi + facing * 0.06, y, 0.9), (0.03, 0.03, 0.8), mat("wainline", (130, 195, 235), 0.7), 0.01)
        y += 0.8
    if not wall:
        return
    for row in range(7):
        z = 2.6 + row * 1.0
        yy = y0 + 0.5 + (0.5 if row % 2 else 0)
        while yy < y1:
            k += 1
            if k % 2:
                o = disc((0, 0, 0), 0.12, mat("dot", (255, 255, 255), 0.8, emis=0.25), 0.02)
                o.location = (xi + facing * 0.01, yy, z)
                o.rotation_euler = (math.pi / 2, 0, math.pi / 2)
            else:
                o = star((0, 0, 0), 0.16, mat("wstar", (255, 200, 110), 0.8), 0.02)
                o.location = (xi + facing * 0.01, yy, z)
                o.rotation_euler = (0, 0, facing * math.pi / 2)
            yy += 1.0


def side_flat(o, x, y, z, facing):
    """Gira una figura de escenarios (plana en XZ, mirando a -Y) para que mire hacia el centro desde una pared lateral."""
    o.location = (x, y, z)
    o.rotation_euler = (0, 0, facing * math.pi / 2)
    return o


def room_extra():
    reloj_casita(-4.78, 4.95)  # entre la repisa y el dibujito, sin tapar nada
    # la lámpara de pie se corre hacia la ventana y un poco adelante: queda libre el costado de la cabecera
    for o in bpy.data.objects:
        if o.type == "MESH" and o.material_slots and o.material_slots[0].material and \
                o.material_slots[0].material.name.startswith(("lampstem", "lampshade")):
            o.location.x -= 0.9
            o.location.y -= 0.5
    # pared izquierda: empapelado, puerta, perchero con mochila y regla de altura
    wall_paper_side(-11, 1, -12, 8.8)
    door(-10.72, 1.2, 1, (120, 215, 170))
    for k, c in enumerate([(255, 120, 150), (255, 200, 70), (120, 180, 255)]):  # percheros con gorritos
        sph((-10.6, -1.6 - k * 0.7, 3.2), (0.1,) * 3, mat(f"hook{c}", c, 0.4))
    # mochila colgada: cuerpo redondeado, tapa, bolsillo con estrella y tiras
    cube((-10.5, -2.3, 2.45), (0.22, 0.42, 0.5), mat("backpack", (255, 130, 90), 0.6), 0.18)
    cube((-10.4, -2.3, 2.8), (0.2, 0.44, 0.2), mat("backflap", (255, 95, 80), 0.6), 0.15)
    cube((-10.3, -2.3, 2.25), (0.1, 0.3, 0.22), mat("backpocket", (255, 200, 80), 0.6), 0.08)
    o = star((0, 0, 0), 0.1, mat("wardstar", (255, 255, 255), 0.4), 0.03)
    side_flat(o, -10.2, -2.3, 2.27, 1)
    for dy in (-0.25, 0.25):
        rod((-10.6, -2.3 + dy, 3.2), (-10.6, -2.3 + dy * 1.2, 2.9), 0.03, mat("strap", (200, 90, 70), 0.6), v=8)
    for k, c in enumerate([(255, 110, 110), (255, 180, 80), (255, 230, 90), (130, 210, 120), (110, 180, 255), (180, 140, 255)]):
        cube((-10.72, 3.3, 0.35 + k * 0.6), (0.04, 0.22, 0.3), mat(f"ruler{c}", c, 0.6), 0.02)  # regla de altura arcoíris
    # cuadro con un dinosaurio verde menta en la pared izquierda
    o = cube((-10.72, 5.6, 4.7), (0.06, 1.0, 0.8), mat("pframe3", (255, 170, 90), 0.5), 0.06)
    cube((-10.65, 5.6, 4.7), (0.03, 0.85, 0.65), mat("paper", (255, 255, 250), 0.9), 0.01)
    sph((-10.6, 5.7, 4.5), (0.03, 0.42, 0.3), mat("dino", (140, 225, 190), 0.6), seg=20)
    sph((-10.6, 5.2, 4.85), (0.03, 0.22, 0.22), mat("dino", (140, 225, 190), 0.6), seg=20)
    sph((-10.59, 5.2, 5.0), (0.03, 0.2, 0.09), mat("dinoegg", (255, 255, 255), 0.6), seg=16)
    disc((0, 0, 0), 0.04, mat("eye", (40, 30, 30), 0.3), 0.02).location = (-10.58, 5.12, 4.88)
    # pared derecha: empapelado, ropero con estrellas, repisa con libros y cuadro de luna
    wall_paper_side(11, -1, -12, 8.8)
    RX = 10.0
    RY = -1.4
    cube((RX, RY, 1.9), (0.75, 1.15, 1.9), mat("wardrobe", (255, 175, 200), 0.5), 0.1)
    for s in (-1, 1):
        cube((RX - 0.8, RY + s * 0.56, 2.05), (0.04, 0.5, 1.5), mat("wardpanel", (255, 200, 220), 0.5), 0.05)
        o = star((0, 0, 0), 0.15, mat("wardstar", (255, 220, 90), 0.4), 0.05)
        side_flat(o, RX - 0.86, RY + s * 0.18, 2.1, -1)
    cube((RX, RY, 3.9), (0.85, 1.25, 0.12), mat("wardtop", (255, 140, 180), 0.5), 0.05)
    for k, c in enumerate([(255, 90, 90), (90, 160, 255), (255, 210, 70)]):
        cube((RX, RY - 0.8 + k * 0.45, 4.22), (0.2, 0.2, 0.2), mat(f"blk{k}", c, 0.45), 0.05)
    sph((RX, RY + 0.75, 4.35), (0.33,) * 3, mat("ball2", (120, 210, 140), 0.4))
    # repisa sobre la cama con libros
    cube((10.6, 4.5, 3.6), (0.35, 1.5, 0.06), mat("shelfw", (255, 255, 255), 0.4), 0.03)
    for k, c in enumerate([(255, 100, 100), (100, 170, 255), (120, 210, 120), (255, 220, 90), (190, 140, 255), (255, 150, 200)]):
        cube((10.6, 3.4 + k * 0.32, 3.95 + 0.04 * (k % 2)), (0.25, 0.1, 0.3 + 0.04 * (k % 2)), mat(f"book{k}", c, 0.5), 0.02)
    o = cube((10.72, 1.3, 5.0), (0.06, 0.9, 0.9), mat("pframe4", (150, 120, 230), 0.5), 0.06)
    cube((10.65, 1.3, 5.0), (0.03, 0.75, 0.75), mat("nightsky", (70, 80, 170), 0.8), 0.01)
    sph((10.6, 1.1, 5.15), (0.03, 0.28, 0.28), mat("dmoon", (255, 230, 120), 0.5, emis=0.3), seg=20)
    sph((10.58, 1.0, 5.25), (0.03, 0.22, 0.22), mat("nightsky", (70, 80, 170), 0.8), seg=20)
    for (yy, zz) in [(1.7, 5.4), (1.55, 4.7), (0.8, 4.6)]:
        side_flat(star((0, 0, 0), 0.08, mat("wstar2", (255, 240, 150), 0.5, emis=0.5), 0.02), 10.59, yy, zz, -1)
    # guirnalda de banderines en las paredes laterales
    BC = [(255, 110, 140), (255, 210, 70), (110, 190, 255), (130, 215, 120), (190, 140, 255)]
    for s in (-1, 1):
        for k in range(22):
            t = (k + 0.5) / 22
            yy = -12 + 20.6 * t
            zz = 6.8 - 0.25 * 4 * t * (1 - t)
            f = flat([(-0.19, 0), (0.19, 0), (0, -0.47)], mat(f"flag{k % 5}", BC[k % 5], 0.7), (0, 0, 0), 0.03)
            side_flat(f, s * 10.72, yy, zz - 0.02, -s)
        rod((s * 10.74, -12, 6.8), (s * 10.74, 8.6, 6.8), 0.025, mat("string", (250, 250, 250), 0.6), v=8)
    # mesita baja de dibujo con crayones y un puf (en el medio: los personajes pueden pasar por detrás)
    MXT, MYT = -2.6, 4.6
    cyl((MXT, MYT, 0.62), 0.85, 0.1, mat("ptable", (255, 215, 90), 0.45), v=48)
    torus((MXT, MYT, 0.62), 0.85, 0.06, mat("ptablerim", (255, 170, 70), 0.45))
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        cyl((MXT + 0.55 * math.cos(a), MYT + 0.55 * math.sin(a), 0.29), 0.07, 0.58, mat("ptleg", (255, 255, 255), 0.4))
    cube((MXT - 0.1, MYT - 0.05, 0.69), (0.38, 0.28, 0.01), mat("paper", (255, 255, 250), 0.9), 0.005)
    disc((0, 0, 0), 0.12, mat("dsun", (255, 210, 60), 0.6), 0.01).location = (MXT, MYT, 0.7)
    for k, c in enumerate([(255, 80, 80), (80, 150, 255), (90, 200, 100), (190, 120, 255)]):
        rod((MXT + 0.35, MYT - 0.3 + k * 0.14, 0.71), (MXT + 0.62, MYT - 0.25 + k * 0.14, 0.71), 0.03, mat(f"crayon{k}", c, 0.5), v=8)
    for (dx, dy, c) in [(-1.25, -0.2, (130, 210, 255)), (1.2, -0.25, (170, 230, 140))]:  # banquitos redondos
        cyl((MXT + dx, MYT + dy, 0.2), 0.32, 0.4, mat(f"stool{c}", c, 0.5), v=32)
    PX, PY = -5.8, 2.6
    sph((PX, PY, 0.32), (0.62, 0.62, 0.34), mat("puf", (255, 140, 190), 0.85))
    torus((PX, PY, 0.36), 0.6, 0.05, mat("pufline", (255, 255, 255), 0.8), sc=(1, 1, 0.6))
    sph((PX, PY, 0.66), (0.08,) * 3, mat("pufbtn", (255, 220, 90), 0.4), seg=12)
    # alfombrita de la puerta
    cyl((-9.6, 1.2, 0.02), 0.9, 0.04, mat("doormat", (255, 210, 90), 0.95), v=40).scale = (0.8, 1.2, 1)


def reloj_casita(x, z, y=8.8, col=(255, 150, 90)):
    """Reloj de pared con forma de casita (26/12, mejora 5): cuerpo, techo, cara con números de colores y dos piñitas.
    SIN agujas ni péndulo: los mueve el motor (episodios/hogar.py, RELOJES), siempre en hora y sin gastar renders."""
    W1 = mat("rcuerpo", col, 0.5)
    cube((x, y - 0.16, z - 0.02), (0.6, 0.16, 0.62), W1, 0.07)
    cube((x, y - 0.18, z - 0.66), (0.7, 0.2, 0.06), mat("rmadera", (190, 110, 70), 0.5), 0.04)
    flat([(-0.6, 0), (0.6, 0), (0, 0.5)], W1, (x, y - 0.17, z + 0.58), 0.3)
    for s in (-1, 1):
        o = cube((x + s * 0.36, y - 0.2, z + 0.83), (0.5, 0.24, 0.055), mat("rtecho", (235, 85, 100), 0.45), 0.04)
        o.rotation_euler = (0, s * math.atan2(0.5, 0.6), 0)
    star((x, y - 0.38, z + 0.73), 0.14, mat("restrella", (255, 225, 90), 0.4), 0.05)
    torus((x, y - 0.33, z), 0.47, 0.055, mat("raro", (255, 215, 90), 0.35), rot=(math.pi / 2, 0, 0))
    disc((x, y - 0.33, z), 0.47, mat("rcara", (255, 253, 245), 0.5), 0.03, v=48)
    CC = [(235, 85, 100), (255, 170, 60), (90, 180, 110), (90, 150, 235)]
    for k in range(12):
        a = k * math.pi / 6
        sph((x + 0.37 * math.sin(a), y - 0.36, z + 0.37 * math.cos(a)), (0.045 if k % 3 == 0 else 0.024,) * 3,
            mat(f"rpunto{k % 4 if k % 3 == 0 else 9}", CC[(k // 3) % 4] if k % 3 == 0 else (150, 140, 150), 0.4), seg=12)


def ventana_jardin(WX=3.2):
    """La ventana del cuarto de día da a un jardín 3D de verdad (26/12): hueco en la pared, marco y árboles afuera.
    El cielo queda liso: las nubes y los pajaritos los pone el motor (episodios/hogar.py)."""
    import cocina as K
    for o in list(bpy.data.objects):
        if o.type != "MESH" or not o.material_slots or not o.material_slots[0].material:
            continue
        n, (x, y, z) = o.material_slots[0].material.name, o.location
        fuera = n.startswith(("glass", "wcloud")) or (n == "wall" and y > 8) or (n == "frame" and 8.6 < y < 8.8) or \
            (n.startswith(("dot", "wstar")) and y > 8 and abs(x - WX) < 1.9 and 2.8 < z < 5.8)
        if fuera:
            bpy.data.objects.remove(o, do_unlink=True)
    x0, x1, z0, z1 = WX - 1.66, WX + 1.66, 3.0, 5.6
    m, F = mat("wall", (255, 236, 150), 0.9), mat("frame", (255, 255, 255), 0.4)
    for (a, b, c, d) in [(-20, x0, -1, 17), (x1, 20, -1, 17), (x0, x1, -1, z0), (x0, x1, z1, 17)]:
        cube(((a + b) / 2, 9, (c + d) / 2), ((b - a) / 2, 0.2, (d - c) / 2), m, 0.0)
    for (a, b, c, d) in [(x0 - 0.24, x0, z0 - 0.2, z1 + 0.2), (x1, x1 + 0.24, z0 - 0.2, z1 + 0.2),
                         (x0 - 0.1, x1 + 0.1, z0 - 0.2, z0), (x0 - 0.1, x1 + 0.1, z1, z1 + 0.2)]:
        cube(((a + b) / 2, 8.75, (c + d) / 2), ((b - a) / 2, 0.2, (d - c) / 2), F, 0.04)
    K._jardin_verde(WX, alto=1.3)


def bath_extra():
    # el canasto de la ropa se corre hacia adentro para que no quede cortado
    for o in bpy.data.objects:
        if o.type == "MESH" and o.material_slots and o.material_slots[0].material and \
                o.material_slots[0].material.name.startswith(("basket", "laundry")):
            o.location.x -= 0.5
            o.location.y -= 0.4
    # alfombra de baño ovalada en el centro y juguetes en el piso (patito, barquito y pelota)
    o = cyl((0, 2.4, 0.03), 1.0, 0.05, mat("cmat", (255, 170, 205), 0.95), v=64)
    o.scale = (2.3, 1.4, 1)
    torus((0, 2.4, 0.06), 1.0, 0.07, mat("cmatrim", (255, 255, 255), 0.95), sc=(2.3, 1.4, 0.5))
    for k in range(9):
        a = k * 2 * math.pi / 9
        sph((1.3 * math.cos(a), 2.4 + 0.75 * math.sin(a), 0.07), (0.16, 0.16, 0.04), mat("cmatdot", (255, 235, 245), 0.9), seg=12)
    S.rubber_duck(-2.4, 0.5, 0.0, 0.9)
    o = cube((-1.5, 2.6, 0.17), (0.42, 0.18, 0.15), mat("boat", (90, 160, 255), 0.4), 0.1)
    o.rotation_euler = (0, 0, 0.4)
    rod((-1.5, 2.6, 0.3), (-1.5, 2.6, 0.85), 0.03, mat("mast", (255, 255, 255), 0.5), v=8)
    f = flat([(0, 0), (0.36, 0), (0, 0.45)], mat("sail", (255, 90, 90), 0.6), (-1.48, 2.6, 0.36), 0.02)
    f.rotation_euler = (0, 0, 0.4)
    sph((-1.1, 3.9, 0.32), (0.32,) * 3, mat("bball", (120, 200, 255), 0.4))
    for k in range(3):
        rod((-1.1 + 0.32 * math.cos(k * 2.1), 3.9, 0.0), (-1.1 + 0.32 * math.cos(k * 2.1 + 1), 3.9, 0.64), 0.03,
            mat("ballstripe2", (255, 230, 90)), v=6)
    # pared izquierda: puerta, inodoro con tapa, portarrollos y percha con bata
    door(-10.72, -0.6, 1, (255, 200, 120))
    TX, TY = -10.05, 4.0
    P = mat("porcelain", (255, 255, 255), 0.25)
    cube((-10.5, TY, 1.45), (0.28, 0.72, 0.45), P, 0.15)  # mochila del inodoro, apoyada atrás de la taza
    cube((-10.5, TY, 1.93), (0.32, 0.78, 0.06), mat("toiletlid", (150, 215, 255), 0.4), 0.04)
    sph((-10.5, TY, 2.02), (0.11, 0.11, 0.06), mat("chrome", (220, 230, 240), 0.1), seg=16)
    cone((TX + 0.25, TY, 0.35), 0.34, 0.46, 0.7, P)
    o = cyl((TX + 0.4, TY, 0.85), 0.6, 0.3, P, v=48)
    o.scale = (1.0, 0.8, 1)
    o = cyl((TX + 0.4, TY, 1.03), 0.62, 0.07, mat("toiletlid", (150, 215, 255), 0.4), v=48)
    o.scale = (1.0, 0.82, 1)
    cyl((-10.7, TY - 1.2, 1.5), 0.2, 0.42, mat("tpaper", (255, 255, 255), 0.9), rot=(math.pi / 2, 0, 0))
    rod((-10.85, TY - 1.2, 1.5), (-10.55, TY - 1.2, 1.5), 0.03, mat("chrome", (220, 230, 240), 0.1), v=8)
    # perchero con tres toallitas de colores al lado de la puerta
    cube((-10.75, -3.1, 3.6), (0.06, 0.95, 0.1), mat("hookboard", (255, 255, 255), 0.4), 0.04)
    for k, c in enumerate([(255, 140, 180), (130, 200, 255), (255, 215, 90)]):
        yy = -3.75 + k * 0.65
        sph((-10.65, yy, 3.55), (0.08,) * 3, mat("hook", (255, 200, 70), 0.3), seg=12)
        cube((-10.6, yy, 2.95), (0.05, 0.26, 0.55), mat(f"htowel{c}", c, 0.9), 0.06)
        cube((-10.55, yy, 2.55), (0.05, 0.26, 0.05), mat("htowelst", (255, 255, 255), 0.9), 0.02)
    # banquito para lavarse los dientes, delante del lavatorio
    cube((-5.2, 6.6, 0.45), (0.7, 0.4, 0.08), mat("stool", (255, 205, 80), 0.5), 0.05)
    for s in (-1, 1):
        cube((-5.2 + s * 0.55, 6.6, 0.2), (0.08, 0.36, 0.2), mat("stool", (255, 205, 80), 0.5), 0.03)
    # taburete bajo con un barquito de juguete en el medio (se puede pasar por detrás)
    TBX, TBY = 2.4, 4.6
    cyl((TBX, TBY, 0.27), 0.55, 0.5, mat("pouf2", (255, 170, 200), 0.7), v=40)
    torus((TBX, TBY, 0.52), 0.5, 0.08, mat("pouf2rim", (255, 255, 255), 0.6))
    cyl((TBX, TBY, 0.56), 0.5, 0.06, mat("pouf2top", (255, 200, 220), 0.7), v=40)
    o = cube((TBX, TBY, 0.72), (0.32, 0.14, 0.1), mat("boat", (90, 160, 255), 0.4), 0.08)
    rod((TBX, TBY, 0.8), (TBX, TBY, 1.2), 0.025, mat("mast", (255, 255, 255), 0.5), v=8)
    flat([(0, 0), (0.28, 0), (0, 0.34)], mat("sail", (255, 90, 90), 0.6), (TBX + 0.02, TBY, 0.84), 0.02)
    # pared derecha: bañera con espuma, patitos, grifo y ducha
    BX, BY = 9.25, -1.0
    tub = mat("tub", (255, 255, 255), 0.2)
    cube((BX, BY, 0.6), (1.55, 2.6, 0.55), tub, 0.3)
    cube((BX, BY, 0.62), (1.57, 2.62, 0.1), mat("tubband", (255, 150, 190), 0.4), 0.08)  # franja rosa
    cube((BX, BY, 1.1), (1.3, 2.35, 0.06), mat("tubwater", (150, 215, 250), 0.1), 0.05)
    rr = __import__("random").Random(5)
    for k in range(26):  # espuma
        sph((BX + rr.uniform(-1.1, 1.1), BY + rr.uniform(-2.1, 2.1), 1.2), (rr.uniform(0.18, 0.36),) * 3,
            mat("foam", (250, 252, 255), 0.6), seg=16)
    S.rubber_duck(BX - 0.4, BY - 1.0, 1.3, 0.7)
    S.rubber_duck(BX + 0.3, BY + 0.9, 1.25, 0.55)
    for s in (-1, 1):
        sph((BX - 1.0, BY + s * 2.2, 0.1), (0.18, 0.18, 0.14), mat("tubfoot", (255, 200, 70), 0.3), seg=16)
        sph((BX + 1.0, BY + s * 2.2, 0.1), (0.18, 0.18, 0.14), mat("tubfoot", (255, 200, 70), 0.3), seg=16)
    rod((10.8, BY, 1.9), (10.4, BY, 1.9), 0.06, mat("chrome", (220, 230, 240), 0.1))
    rod((10.4, BY, 1.9), (10.4, BY, 1.65), 0.05, mat("chrome", (220, 230, 240), 0.1))
    rod((10.8, BY, 4.3), (10.3, BY, 4.3), 0.04, mat("chrome", (220, 230, 240), 0.1))  # ducha
    cone((10.25, BY, 4.15), 0.12, 0.3, 0.3, mat("chrome", (220, 230, 240), 0.1))
    # azulejos detrás de la bañera más altos (salpica) y estante de esquina con esponja
    cube((10.55, BY + 1.5, 3.0), (0.3, 0.45, 0.05), mat("shelfb", (255, 255, 255), 0.4), 0.03)
    sph((10.55, BY + 1.5, 3.2), (0.2, 0.3, 0.14), mat("sponge", (255, 230, 90), 0.9), seg=16)
    cube((10.55, BY + 1.15, 3.35), (0.12, 0.12, 0.3), mat("bottle0", (255, 120, 170), 0.3), 0.06)
    # alfombrita de la bañera
    cube((7.0, BY, 0.04), (0.6, 1.2, 0.04), mat("bmat2", (150, 215, 255), 0.95), 0.03)


def meadow_extra(night=False):
    def C(c):
        return c if not night else tuple(int(v * 0.38 + k) for v, k in zip(c, (22, 34, 70)))
    # sin mariposas fijas: el motor agrega mariposas animadas
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.material_slots and o.material_slots[0].material and \
                o.material_slots[0].material.name.startswith(("bfly", "bbody")):
            bpy.data.objects.remove(o, do_unlink=True)
    # piso grande debajo (para que en las vistas de costado nunca se vea el borde del mundo)
    cyl((0, 0, -0.35), 160, 0.5, mat("grass", C((165, 225, 85)), 0.9), v=96)
    # lomas a los costados y atrás de la cámara de costado (más azuladas lejos)
    for (x, y, sx, sz, c) in [(-46, 20, 16, 9, (150, 205, 170)), (-44, -2, 14, 7, (140, 200, 165)),
                              (-40, -22, 14, 6, (150, 205, 170)), (-34, 8, 10, 4.5, (125, 210, 115)),
                              (-30, -10, 9, 3.5, (110, 200, 105)), (46, 20, 16, 9, (140, 195, 175)),
                              (44, -2, 14, 7, (150, 205, 170)), (40, -22, 14, 6, (140, 200, 165)),
                              (-30, 46, 20, 8, (150, 205, 170)), (30, 46, 20, 8, (150, 205, 170))]:
        # las lomas de la derecha quedan a contraluz: un poco de brillo propio para que no se vean negras
        m = mat("hill" + str(c) + ("r" if x > 0 else ""), C(c), 0.9, emis=0.35 if x > 0 else 0.0)
        sph((x, y, -1), (6, sx, sz) if abs(x) > abs(y) else (sx, 6, sz), m, seg=48)
    # árboles y arbustos a los costados (fuera de la vista general)
    for (x, y, s, col, fr) in [(-17, 3, 1.2, (80, 190, 80), True), (-21, 11, 1.4, (65, 180, 90), False),
                               (-16, -5, 1.0, (100, 200, 75), False), (-25, -2, 1.3, (70, 185, 85), False),
                               (17, 2, 1.1, (90, 200, 75), False), (21, 10, 1.4, (70, 180, 95), True),
                               (16, -6, 1.0, (85, 195, 80), False), (25, -1, 1.3, (95, 200, 70), False),
                               (-30, 20, 1.5, (75, 180, 90), False), (30, 18, 1.5, (80, 190, 80), False)]:
        tree(x, y, s, col=C(col), fruit=C((255, 80, 80)) if fr else None)
    import random as _r
    rr = _r.Random(77)
    for (x, y, r) in [(-14, -2, 1.0), (-12.5, 6, 0.9), (14, -1, 1.0), (13, 4.5, 0.8), (-19, 6, 1.1), (19, 5, 1.1)]:
        sph((x, y, 0.3), (r, 0.85 * r, 0.65 * r), mat("bush", C((95, 195, 70)), 0.85))
        sph((x + 0.5 * r, y - 0.2, 0.25), (0.6 * r, 0.55 * r, 0.5 * r), mat("bush2", C((115, 205, 75)), 0.85))
    cols = [(255, 120, 160), (255, 220, 70), (255, 255, 255), (185, 140, 255), (255, 150, 60), (120, 190, 255)]
    for (cx, cy, n) in [(-11, -3, 8), (-13, 1.5, 7), (11.5, -3.5, 8), (12.5, 1, 7), (-15, 9, 6), (15, 8, 6)]:
        for _ in range(n):
            S.big_flower(cx + rr.uniform(-0.9, 0.9), cy + rr.uniform(-0.6, 0.6), rr.uniform(0.35, 0.65),
                         C(cols[rr.randint(0, 5)]), C, rr)
    S.flowers(50, ((-20, -10), (-6, 12)), seed=21, C=C)
    S.flowers(50, ((10, 20), (-6, 12)), seed=22, C=C)
    if not night:  # nubes también a los costados
        S.clouds(seed=9, z=8)
        mb = [o for o in bpy.data.objects if o.type == "META"][-1]
        mb.location = (0, 0, 0)
        mb.rotation_euler = (0, 0, math.radians(70))
        S.clouds(seed=10, z=8)
        mb = [o for o in bpy.data.objects if o.type == "META"][-1]
        mb.rotation_euler = (0, 0, math.radians(-70))


def show_extra():
    """Paredes de los costados del escenario (terciopelo violeta con bombitas y estrellas), telones laterales y
    utilería entre bastidores, para que las vistas de costado no muestren el vacío."""
    # telones del frente más cortos (empiezan en |x| = 9): queda un paso de ~1,7 m entre el telón y la tarima
    for o in list(bpy.data.objects):
        if o.type != "MESH" or not o.material_slots or not o.material_slots[0].material:
            continue
        n, (x, y, z) = o.material_slots[0].material.name, o.location
        if n.startswith("curt") and 9.5 < y < 11 and abs(x) < 9.0:
            bpy.data.objects.remove(o, do_unlink=True)
        elif n.startswith("goldtrim") and 9.7 < y < 10.3 and abs(x) > 7 and (abs(z - 3.2) < 0.3 or abs(z - 0.25) < 0.1):
            bpy.data.objects.remove(o, do_unlink=True)
        elif n.startswith("goldt") and not n.startswith("goldtrim") and abs(abs(x) - 7.75) < 0.1 and z < 4:
            bpy.data.objects.remove(o, do_unlink=True)
    G = mat("goldtrim", (255, 200, 60), 0.25, emis=0.4)
    for sg in (-1, 1):
        rod((sg * 9.0, 10.1, 0.25), (sg * 13.2, 10.1, 0.25), 0.12, G)
        rod((sg * 9.1, 9.85, 3.1), (sg * 10.4, 9.85, 3.35), 0.1, G)
        sph((sg * 9.1, 9.8, 3.1), (0.18,) * 3, G, seg=16)
        S.tassel(sg * 9.1, 9.75, 2.85, 1.5)
    # escalones para subir a la tarima (dos, de 0,2 y 0,4; la tarima mide 0,6)
    STEP = mat("step", (140, 75, 200), 0.5)
    cube((0, 4.8, 0.1), (1.8, 0.25, 0.1), STEP, 0.04)
    cube((0, 5.525, 0.2), (1.8, 0.475, 0.2), STEP, 0.04)
    for (yy, zz) in ((4.55, 0.2), (5.05, 0.4)):
        rod((-1.8, yy, zz), (1.8, yy, zz), 0.04, G)
        for k in range(10):
            S.nomix(sph((-1.58 + k * 0.35, yy - 0.02, zz - 0.1), (0.05, 0.03, 0.05),
                        mat("foot", (255, 230, 150), 0.3, emis=5.0), seg=8))
    W = mat("sidewall", (70, 55, 170), 0.85)
    for s in (-1, 1):
        cube((s * 14.2, 1.5, 8), (0.2, 12.5, 9), W, 0.01)
        xi = s * 13.95
        # marco dorado con bombitas, como el de los camarines
        for (y0, y1) in [(-6.5, -1.0), (1.5, 7.0)]:
            yc, hw = (y0 + y1) / 2, (y1 - y0) / 2
            cube((xi, yc, 3.6), (0.05, hw, 2.2), mat("sideframe", (255, 200, 60), 0.25, emis=0.4), 0.05)
            cube((xi - s * 0.04, yc, 3.6), (0.05, hw - 0.25, 1.95), mat("sideposter", (110, 80, 200), 0.6), 0.03)
            for k in range(int(hw * 2 / 0.7) + 1):
                yy = y0 + 0.2 + k * 0.7
                if yy > y1 - 0.1:
                    break
                for zz in (1.45, 5.75):
                    S.nomix(sph((xi - s * 0.1, yy, zz), (0.1,) * 3, mat("sbulb", (255, 250, 220), 0.3, emis=6.0), seg=10))
            o = star((0, 0, 0), 1.1, mat("bstar", (255, 215, 70), 0.35, emis=1.2), 0.12)
            side_flat(o, xi - s * 0.12, yc, 3.6, -s)
        rnd = __import__("random").Random(7 + s)
        SP = [(255, 230, 120), (255, 255, 255), (255, 150, 220), (140, 220, 255)]
        for k in range(40):
            yy, zz = rnd.uniform(-9, 12.5), rnd.uniform(6.5, 14)
            o = disc((0, 0, 0), rnd.uniform(0.05, 0.1), mat(f"spk{SP[k % 4]}", SP[k % 4], 0.3, emis=2.5), 0.02, v=12)
            o.location = (xi - s * 0.02, yy, zz)
            o.rotation_euler = (math.pi / 2, 0, math.pi / 2)
        # telón lateral recogido junto a la pared, adelante
        for k in range(6):
            col = [(215, 40, 75), (185, 30, 65)][k % 2]
            o = cyl((s * (13.6 - 0.05 * (k % 2)), -8.6 + k * 0.55, 7), 0.36, 14, mat(f"curt{col}", col, 0.75), v=20)
            o.scale = (0.7, 1, 1)
        # utilería entre bastidores: cajas de colores y un baúl de disfraces
        for k, (yy, c) in enumerate([(11.3, (255, 120, 150)), (12.1, (120, 200, 255))]):
            cube((s * 11.0, yy, 0.45), (0.5, 0.4, 0.45), mat(f"bxp{k}", c, 0.5), 0.06)
        cube((s * 12.3, 11.8, 0.55), (0.8, 0.55, 0.55), mat("trunkbox", (170, 100, 220), 0.5), 0.08)
        rod((s * 11.5, 11.25, 1.12), (s * 13.1, 11.25, 1.12), 0.05, mat("goldtrim", (255, 200, 60), 0.25, emis=0.4))


LOMA = dict(c=(7.8, 6.6), alto=1.6, sigma=1.8)  # loma para tirarse en trineo (campana de Gauss)


def loma_z(x, y):
    (cx, cy), h, sg = LOMA["c"], LOMA["alto"], LOMA["sigma"]
    return h * math.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * sg * sg))


def snow_extra():
    """Nieve para el mundo 3D: saca el muñeco ya armado (la historia lo arma), los copos fijos (el motor los anima)
    y el montón que queda debajo de la loma; agrega la loma de trineo con huellas y banderita, y decorado a los
    costados (pinos, lomas, montañas, piso grande y nubes) para las vistas izq y der."""
    for o in list(bpy.data.objects):
        if o.type not in ("MESH",) or not o.material_slots or not o.material_slots[0].material:
            continue
        n, (x, y, z) = o.material_slots[0].material.name, o.location
        if math.hypot(x - 4.4, y - 3.8) < 1.7 and z < 4.2:  # muñeco de nieve
            bpy.data.objects.remove(o, do_unlink=True)
        elif n.startswith("flake"):
            bpy.data.objects.remove(o, do_unlink=True)
        elif n.startswith("snowpile") and math.hypot(x - 9.8, y - 5.5) < 1.2:
            bpy.data.objects.remove(o, do_unlink=True)
    W = mat("snowg", (236, 243, 255), 0.65)
    # la loma: malla con forma de campana, apenas hundida en los bordes para que se funda con el piso
    (cx, cy) = LOMA["c"]
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=90, y_subdivisions=90, size=14, location=(cx, cy, 0))
    g = bpy.context.object
    for v in g.data.vertices:
        x, y = v.co.x + cx, v.co.y + cy
        v.co.z = loma_z(x, y) - 0.25 * min(1.0, max(0.0, (math.hypot(x - cx, y - cy) - 4.5) / 2.5))
    bpy.ops.object.shade_smooth()
    g.data.materials.append(W)
    # el piso con menos relieve (los pies del motor van a z = 0: con bultos de ±17 cm se hundían o flotaban)
    for o in bpy.data.objects:
        for md in getattr(o, "modifiers", []):
            if md.type == "DISPLACE" and md.strength > 0.3:
                md.strength = 0.14
    # huellas de trineo bajando hacia abajo_loma: dos cintas lisas apoyadas sobre la loma (antes eran bolitas)
    TR = mat("sledtrack", (200, 218, 250), 0.6)
    (bx, by) = (5.2, 3.2)
    for off in (-0.32, 0.32):
        verts, faces, n = [], [], 60
        for k in range(n):
            t = k / (n - 1)
            x = cx + (bx - cx) * t + off * 0.78
            y = cy + (by - cy) * t - off * 0.62
            for s in (-1, 1):
                px, py = x + s * 0.07 * 0.78, y - s * 0.07 * 0.62
                verts.append((px, py, loma_z(px, py) + 0.012))
            if k:
                faces.append([2 * k - 2, 2 * k - 1, 2 * k + 1, 2 * k])
        me = bpy.data.meshes.new("sledtrack")
        me.from_pydata(verts, [], faces)
        o = bpy.data.objects.new("sledtrack", me)
        bpy.context.scene.collection.objects.link(o)
        o.data.materials.append(TR)
    # banderita roja arriba de la loma
    fx, fy = cx + 0.9, cy + 0.8
    fz = loma_z(fx, fy)
    cyl((fx, fy, fz + 0.8), 0.04, 1.7, mat("flagpole", (255, 255, 255), 0.4))
    flat([(0, 0), (0.6, -0.17), (0, -0.34)], mat("flagred", (235, 60, 70), 0.6), (fx + 0.02, fy, fz + 1.62), 0.02)
    # piso grande, lomas y montañas a los costados, pinos y nubes (fuera de la vista general)
    cyl((0, 0, -0.4), 160, 0.5, W, v=96)
    for (x, y, sx, sz, c) in [(-46, 20, 16, 9, (225, 235, 255)), (-44, -2, 14, 7, (232, 240, 255)),
                              (-40, -22, 14, 6, (225, 235, 255)), (-34, 8, 10, 4.5, (240, 246, 255)),
                              (46, 20, 16, 9, (215, 228, 252)), (44, -2, 14, 7, (225, 235, 255)),
                              (40, -22, 14, 6, (232, 240, 255)), (-30, 46, 20, 8, (225, 235, 255)), (30, 46, 20, 8, (225, 235, 255))]:
        sph((x, y, -1), (6, sx, sz) if abs(x) > abs(y) else (sx, 6, sz), mat("hill" + str(c), c, 0.8), seg=48)
    for (x, y, r, h, c) in [(-60, 10, 14, 18, (175, 195, 240)), (60, 14, 15, 19, (160, 180, 235)),
                            (-58, -18, 12, 15, (160, 180, 235)), (58, -16, 12, 16, (175, 195, 240))]:
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=r, radius2=0, depth=h, location=(x, y, h / 2 - 2))
        o = bpy.context.object
        bpy.ops.object.shade_smooth()
        o.data.materials.append(mat(f"mount{c}", c, 0.9))
        f = 0.32
        cone((x, y, h - 2 - f * h / 2 + 0.2), r * f * 1.06, 0.0, f * h * 1.04, mat("mcap(250, 252, 255)", (250, 252, 255), 0.7))
    for (x, y, sc, gc) in [(-17, 3, 1.3, (45, 150, 100)), (-21, 11, 1.5, (55, 160, 95)), (-16, -5, 1.1, (60, 165, 100)),
                           (-25, -2, 1.4, (40, 140, 105)), (17, 1, 1.2, (50, 155, 110)), (21, 9, 1.5, (45, 145, 105)),
                           (16, -6, 1.1, (55, 155, 95)), (25, -1, 1.4, (60, 165, 105)), (-30, 18, 1.6, (45, 150, 100)),
                           (30, 17, 1.6, (55, 160, 95)), (-19, -10, 1.2, (50, 150, 110)), (19, -11, 1.2, (45, 150, 100))]:
        S.snowy_pine(x, y, sc, gc)
    S.snow_piles([(-13.5, -2, 1.2), (13.5, -1.5, 1.1), (-12.5, 6, 1.0), (12.0, 4.0, 0.9)], mat("snowpile", (250, 252, 255), 0.6))
    S.clouds(seed=9, z=8)
    mb = [o for o in bpy.data.objects if o.type == "META"][-1]
    mb.rotation_euler = (0, 0, math.radians(70))
    S.clouds(seed=10, z=8)
    mb = [o for o in bpy.data.objects if o.type == "META"][-1]
    mb.rotation_euler = (0, 0, math.radians(-70))


def ellipse_front(cx, cy, rx, ry, n=13):
    """Puntos del borde de la tarima (elipse) de derecha a izquierda pasando por adelante."""
    pts = []
    y_top = 12.6
    t0 = math.asin(max(-1, min(1, (y_top - cy) / ry)))
    for k in range(n):
        t = t0 - (math.pi + 2 * t0) * k / (n - 1)  # de arriba a la derecha, por abajo, hasta arriba a la izquierda
        pts.append((round(cx + rx * math.cos(t), 3), round(cy + ry * math.sin(t), 3)))
    return pts


NIGHT_TINT = [float(v) for v in os.environ.get("NOCHE_TINTE", "0.5,8,0.47,10,0.74,32").split(",")]
NIGHT_LUZ = [float(v) for v in os.environ.get("NOCHE_LUZ", "0.82,0.9,0.35").split(",")]  # luna, borde, ambiente


def night_build():
    """Noche mágica: el prado de día pasado a colores de noche (más fríos pero con color), luz de luna lavanda,
    luz de borde fría desde atrás, camino claro, hongos que brillan, un farolito y la luna con halo."""
    S.meadow(False)
    meadow_extra(night=False)
    for o in list(bpy.data.objects):  # sin nubes ni sol
        if o.type == "META" or (o.type == "MESH" and o.material_slots and o.material_slots[0].material and
                                o.material_slots[0].material.name.startswith("sunball")):
            bpy.data.objects.remove(o, do_unlink=True)
    a_r, k_r, a_g, k_g, a_b, k_b = NIGHT_TINT

    def lin2srgb(v):
        return 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055
    for m in bpy.data.materials:
        if not m.node_tree or "Principled BSDF" not in m.node_tree.nodes:
            continue
        b = m.node_tree.nodes["Principled BSDF"]
        bc = b.inputs["Base Color"]
        if bc.is_linked:
            continue
        r, g, bb = (lin2srgb(x) * 255 for x in bc.default_value[:3])
        if m.name.startswith("path"):
            c = (125, 135, 180)  # arena azulada clarita: guía la vista
        elif m.name.startswith("pond") and not m.name.startswith("pondrim"):
            c = (35, 60, 130)
            b.inputs["Roughness"].default_value = 0.3
        else:
            c = (a_r * r + k_r, a_g * g + k_g, a_b * bb + k_b)
        bc.default_value = tuple(S.srgb2lin(min(255, x)) for x in c) + (1,)
        if m.name.startswith(("mcap", "mdot")):  # hongos que brillan suavecito
            b.inputs["Emission Color"].default_value = tuple(S.srgb2lin(x) for x in ((255, 120, 90) if m.name.startswith("mcap") else (255, 240, 200))) + (1,)
            b.inputs["Emission Strength"].default_value = 1.4 if m.name.startswith("mcap") else 0.8
    for m in bpy.data.materials:  # de noche, las lomas lejanas de la derecha sin brillo propio (como las demás)
        if m.name.startswith("hill") and m.name.rstrip(".0123456789").endswith("r") and m.node_tree:
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0.0
    # luz de luna, borde frío desde atrás y ambiente lavanda
    luna, borde, amb = NIGHT_LUZ
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.data.type == "SUN":
            o.data.energy, o.data.color = luna, (0.72, 0.76, 1.0)
    L = bpy.data.lights.new("rim", "SUN")
    L.energy, L.color, L.angle = borde, (0.55, 0.72, 1.0), 0.15
    ro = bpy.data.objects.new("rim", L)
    bpy.context.scene.collection.objects.link(ro)
    ro.rotation_euler = (-1.0, 0, 0.35)
    bg = bpy.context.scene.world.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (0.30, 0.32, 0.62, 1)
    bg.inputs[1].default_value = amb
    # luna con halo suave (el cielo de estrellas del programa no trae luna)
    sph((-12, 40, 14), (2.0, 2.0, 2.0), mat("moon", (255, 245, 200), 0.5, emis=2.5))
    for r, al in ((2.5, 0.16), (3.1, 0.09), (3.9, 0.05)):
        h = sph((-12, 40.5, 14), (r, r, r), mat(f"moonhalo{r}", (255, 250, 220), 0.5, emis=1.5, alpha=al))
        h.visible_shadow = False
    # reflejo de la luna en la laguna
    o = cyl((-5.6, 15.6, 0.18), 0.5, 0.02, mat("moonrefl", (230, 235, 255), 0.2, emis=1.2), v=32)
    o.scale = (1.0, 0.35, 1)
    # farolito junto al comienzo de la cerca: poste, brazo, farol con techito, vidrio con marco, llama cálida,
    # halo suave y círculo de luz en el piso
    POST = mat("lamppost", (60, 55, 75), 0.45)
    cyl((4.85, 5.5, 1.15), 0.06, 2.3, POST)
    sph((4.85, 5.5, 2.32), (0.09,) * 3, POST, seg=12)
    rod((4.85, 5.5, 2.25), (4.85, 5.15, 2.25), 0.035, POST, v=8)
    LX, LY, LZ = 4.85, 5.15, 1.88
    rod((LX, LY, 2.25), (LX, LY, 2.12), 0.02, POST, v=8)
    cube((LX, LY, LZ - 0.2), (0.17, 0.17, 0.03), POST, 0.02)  # base
    for dx in (-0.15, 0.15):  # marco del vidrio
        for dy in (-0.15, 0.15):
            rod((LX + dx, LY + dy, LZ - 0.18), (LX + dx, LY + dy, LZ + 0.18), 0.018, POST, v=6)
    cube((LX, LY, LZ), (0.14, 0.14, 0.17), mat("lanternglass", (255, 200, 110), 0.1, emis=1.2, alpha=0.55), 0.01)
    sph((LX, LY, LZ - 0.02), (0.07, 0.07, 0.1), mat("lanternflame", (255, 170, 60), 0.3, emis=4.0), seg=12)
    o = cone((LX, LY, LZ + 0.29), 0.27, 0.02, 0.2, POST)  # techito de cuatro aguas
    o.rotation_euler = (0, 0, math.pi / 4)
    sph((LX, LY, LZ + 0.42), (0.05,) * 3, POST, seg=10)
    for r, al in ((0.45, 0.16), (0.75, 0.07)):  # halo
        h = sph((LX, LY, LZ), (r, r, r), mat(f"lanternhalo{r}", (255, 190, 100), 0.5, emis=1.5, alpha=al), seg=24)
        h.visible_shadow = False
    for r, al in ((1.3, 0.22), (2.0, 0.1)):  # círculo de luz en el piso
        d = cyl((LX, LY - 0.2, 0.03), r, 0.01, mat(f"lanternpool{r}", (255, 200, 120), 0.5, emis=0.8, alpha=al), v=48)
        d.visible_shadow = False
    S.point((LX, LY, LZ), 160, (255, 185, 100), 0.15)
    # luz cálida suave sobre los hongos que brillan
    S.point((-3.7, 1.4, 0.9), 40, (255, 150, 110), 0.3, shadow=False)
    S.point((4.6, 1.3, 0.8), 25, (255, 150, 110), 0.3, shadow=False)


def _lin2srgb(v):
    return 12.92 * v if v <= 0.0031308 else 1.055 * max(v, 0) ** (1 / 2.4) - 0.055


CUARTO_TINTE = [float(v) for v in os.environ.get("CUARTO_NOCHE_TINTE", "0.56,0,0.60,6,0.80,42").split(",")]
CUARTO_LUZ = [float(v) for v in os.environ.get("CUARTO_NOCHE_LUZ", "1.0,1.0,1.0").split(",")]  # techo, frente, lámparas
S.SUN["cuarto_noche"] = (0.35, (0.70, 0.78, 1.0))


def cuarto_noche_build():
    """El cuarto de Bombolín DE NOCHE («Bombolín no tiene sueño»): la misma geometría, cámaras y lugares que room,
    con la ventana de cielo azul profundo, luna grande y estrellitas; la lámpara de pie y una lamparita en la mesa de
    luz encendidas (luz ámbar con halo); luz de luna fría en el piso; guirnalda de lucecitas en los banderines y la
    cama abierta (cobija doblada hacia los pies). Más oscuro y acogedor, pero con color (nada lúgubre)."""
    S.room(False)
    room_extra()
    T, LUZ = CUARTO_TINTE, CUARTO_LUZ
    # sin las luces de día ni las nubes de la ventana
    for o in list(bpy.data.objects):
        if o.type == "LIGHT" and o.data.type == "AREA":
            bpy.data.objects.remove(o, do_unlink=True)
        elif o.type == "MESH" and o.material_slots and o.material_slots[0].material and \
                o.material_slots[0].material.name.startswith("wcloud"):
            bpy.data.objects.remove(o, do_unlink=True)

    def tint(r, g, b):
        return (min(255, T[0] * r + T[1]), min(255, T[2] * g + T[3]), min(255, T[4] * b + T[5]))
    # colores de noche: un poco más fríos y apagados, sin perder el color (la luz hace el resto)
    for m in bpy.data.materials:
        if not m.node_tree or "Principled BSDF" not in m.node_tree.nodes:
            continue
        b = m.node_tree.nodes["Principled BSDF"]
        bc = b.inputs["Base Color"]
        if bc.is_linked:  # el piso de madera (rampa de color)
            for n in m.node_tree.nodes:
                if n.bl_idname == "ShaderNodeValToRGB":
                    for el in n.color_ramp.elements:
                        c = tint(*(_lin2srgb(x) * 255 for x in el.color[:3]))
                        el.color = tuple(S.srgb2lin(x) for x in c) + (1,)
            continue
        c = tint(*(_lin2srgb(x) * 255 for x in bc.default_value[:3]))
        bc.default_value = tuple(S.srgb2lin(x) for x in c) + (1,)
        if b.inputs["Emission Strength"].default_value > 0 and not m.name.startswith(("lampshade", "dmoon", "wstar2")):
            b.inputs["Emission Strength"].default_value *= 0.35  # los lunares del empapelado no brillan de noche
    # ---- la ventana: cielo de noche azul profundo, luna grande con halo y estrellitas
    WX = 3.2
    for m in bpy.data.materials:
        if m.name.startswith("glass"):
            bb = m.node_tree.nodes["Principled BSDF"]
            sky = tuple(S.srgb2lin(x) for x in (28, 42, 120)) + (1,)
            bb.inputs["Base Color"].default_value = sky
            bb.inputs["Emission Color"].default_value = sky
            bb.inputs["Emission Strength"].default_value = 1.0
    # degradé del cielo: más claro abajo (resplandor), en franjas finas delante del vidrio
    for k in range(6):
        z = 3.04 + k * 0.13
        col = [(70, 85, 170), (58, 74, 160), (48, 64, 150), (40, 56, 142), (34, 49, 134), (31, 45, 127)][k]
        S.nomix(cube((WX, 8.475, z + 0.065), (1.65, 0.004, 0.066), mat(f"nsky{k}", col, 0.8, emis=1.0), 0.0))
    MX, MZ, MY = WX + 0.82, 4.98, 8.462
    S.nomix(disc((MX, MY, MZ), 0.46, mat("nmoon", (255, 246, 205), 0.5, emis=2.2), 0.012, v=48))
    for (dx, dz, r) in [(-0.14, 0.12, 0.09), (0.15, -0.1, 0.07), (0.05, 0.2, 0.05), (-0.08, -0.17, 0.06)]:  # cráteres suaves
        S.nomix(disc((MX + dx, MY - 0.008, MZ + dz), r, mat("ncrater", (245, 225, 170), 0.5, emis=1.6), 0.006, v=24))
    rr = __import__("random").Random(31)
    pts = [(1.75, 5.35), (2.25, 5.05), (2.8, 5.45), (2.0, 4.6), (2.65, 4.75), (3.45, 5.5), (3.55, 4.55), (4.75, 4.45),
           (1.85, 3.85), (2.45, 3.4), (2.95, 3.95), (3.6, 3.75), (4.2, 3.35), (4.65, 3.9), (1.7, 3.2), (3.95, 4.05)]
    for k, (x, z) in enumerate(pts):
        if k % 3 == 0:
            S.nomix(star((x, 8.459, z), rr.uniform(0.07, 0.1), mat("nstar", (255, 245, 190), 0.4, emis=3.0), 0.01,
                         spin=rr.uniform(-0.4, 0.4)))
        else:
            S.nomix(disc((x, 8.459, z), rr.uniform(0.025, 0.04), mat("nstar", (255, 245, 190), 0.4, emis=3.0), 0.01, v=12))
    # ---- lámpara de pie encendida (ya corrida a (5,3; 7,4)): pantalla que brilla, foquito, halo y luz cálida
    LX, LY = 5.3, 7.4
    for m in bpy.data.materials:
        if m.name.startswith("lampshade"):
            bb = m.node_tree.nodes["Principled BSDF"]
            c = tuple(S.srgb2lin(x) for x in (255, 214, 140)) + (1,)
            bb.inputs["Base Color"].default_value = c
            bb.inputs["Emission Color"].default_value = c
            bb.inputs["Emission Strength"].default_value = 2.6 * LUZ[2]
    S.nomix(sph((LX, LY, 2.95), (0.16,) * 3, mat("nbulb", (255, 235, 180), 0.3, emis=6.0), seg=16))
    # el resplandor de las lámparas, la luna y sus luces en el piso los pone el motor, suaves y latiendo (hogar.py)
    # con sombra solo una parte: a ras del piso la sombra de una luz fuerte dejaba un rayado en la alfombra
    S.point((LX, LY, 3.05), 110 * LUZ[2], (255, 182, 105), 0.35)
    S.point((LX, LY, 3.05), 220 * LUZ[2], (255, 182, 105), 0.35, shadow=False)
    S.point((LX, LY - 0.8, 3.6), 220 * LUZ[2], (255, 190, 120), 0.6, shadow=False)  # rebote cálido en la pared
    # ---- mesa de luz a los pies de la cama (entre la cama y el ropero, fuera del piso caminable) con lamparita
    NX, NY = 9.9, 0.85
    cube((NX, NY, 0.5), (0.52, 0.5, 0.5), mat("nstand", tint(255, 255, 255), 0.5), 0.07)
    cube((NX - 0.53, NY, 0.62), (0.02, 0.38, 0.17), mat("nstanddr", tint(150, 205, 255), 0.5), 0.03)
    sph((NX - 0.57, NY, 0.62), (0.05,) * 3, mat("knob", (255, 200, 70), 0.25), seg=12)
    cyl((NX, NY, 1.05), 0.2, 0.1, mat("nlampbase", tint(150, 205, 255), 0.4), v=24)
    cyl((NX, NY, 1.3), 0.04, 0.45, mat("nlampbase", tint(150, 205, 255), 0.4), v=12)
    cone((NX, NY, 1.6), 0.34, 0.16, 0.36, mat("nlampshade2", (255, 205, 150), 0.6, emis=2.6 * LUZ[2]))
    S.point((NX - 0.2, NY, 1.55), 120 * LUZ[2], (255, 178, 100), 0.25, shadow=False)  # con sombra dejaba cuadrados duros
    # ---- guirnalda de lucecitas cálidas en los banderines (pared del fondo y paredes de los costados)
    BULB = [(255, 214, 120), (255, 175, 110), (255, 236, 170)]

    def bulb(p, k):
        c = BULB[k % 3]
        S.nomix(sph(p, (0.075,) * 3, mat(f"nbulbs{c}", c, 0.3, emis=5.0), seg=12))
        S.nomix(sph(p, (0.19,) * 3, mat(f"nbulbh{c}", c, 0.5, emis=1.5, alpha=0.16), seg=12))
    n = 25
    for k in range(n):
        t = k / (n - 1)
        bulb((-10.5 + 21 * t, 8.52, 6.8 - 0.2 * 4 * t * (1 - t) - 0.06), k)
    for s in (-1, 1):
        for k in range(23):
            bulb((s * 10.62, -12 + 20.6 * k / 22, 6.74), k)
    for x in (-6, 0, 6):  # un poco de luz cálida en lo alto de la pared, de la guirnalda
        S.point((x, 7.9, 6.4), 60 * LUZ[2], (255, 200, 130), 1.5, shadow=False)
    # ---- cama abierta: la cobija doblada hacia los pies, sábana celeste clarita a la vista
    for o in bpy.data.objects:
        if o.type == "MESH" and o.material_slots and o.material_slots[0].material and \
                o.material_slots[0].material.name.startswith("blanket"):
            o.location.y, o.scale.y = 2.95, 1.05
    BX = 8.6
    cube((BX, 5.2, 1.17), (1.42, 1.55, 0.025), mat("nsheet", tint(235, 245, 255), 0.85), 0.02)
    cyl((BX, 4.05, 1.33), 0.2, 3.1, mat("blanket", tint(255, 150, 190), 0.85), rot=(0, math.pi / 2, 0), v=24)
    cube((BX, 3.85, 1.38), (1.55, 0.2, 0.05), mat("nblanketin", tint(255, 205, 225), 0.85), 0.04)
    # ---- luces: ambiente lavanda, techo frío suave, relleno frontal tibio (los personajes y el cuarto se leen),
    # luna fría entrando por la ventana
    S.world((80, 90, 170), 0.45)
    S.area_light((0, 2, 9), 330 * LUZ[0], 11, (0.70, 0.76, 1.0))
    S.area_light((0, -6, 5), 230 * LUZ[1], 8, (0.92, 0.86, 1.0)).rotation_euler = (math.radians(70), 0, 0)
    S.area_light((WX, 8.1, 4.3), 260, 3.2, (0.62, 0.74, 1.0)).rotation_euler = (math.radians(-60), 0, 0)


# ------------------------------------------------------------------ temas: cámaras, piso caminable y lugares
def R(*p):
    return [list(map(float, q)) for q in p]


TEMAS = {
    "room": dict(
        build=lambda: (S.room(False), room_extra(), ventana_jardin()), sun="room", near=0.1, far=40.0,
        vistas={
            "general": GENERAL,
            "izq": dict(loc=(3.6, -8.2, 2.6), target=(-7.2, 4.2, 1.5), lens=32),
            "der": dict(loc=(-3.4, -8.6, 2.6), target=(7.8, 3.0, 1.5), lens=32),
            "detalle": dict(loc=(1.6, -2.2, 3.0), target=(8.0, 5.0, 1.55), lens=32),
            # la ventana de cerca (para que el que habla junto a la ventana se vea grande)
            "ventana": dict(loc=(2.2, 0.5, 1.7), target=(3.2, 8.4, 2.6), lens=24),
        },
        caminable=R((-10.5, -6), (10.5, -6), (10.5, -2.8), (9.0, -2.8), (9.0, 1.6),
                    (6.7, 1.6), (6.7, 7.75), (7.6, 7.75), (7.6, 8.5), (-3.9, 8.5), (-3.9, 5.4), (-10.5, 5.4)),
        obstaculos=[dict(rect=[6.95, 1.8, 10.8, 7.6], nombre="cama"), dict(rect=[9.2, -2.6, 10.8, -0.2], nombre="ropero"),
                    dict(rect=[-6.4, 5.6, -4.0, 7.2], nombre="baúl"), dict(rect=[-9.2, 7.0, -5.6, 8.8], nombre="repisa"),
                    dict(c=[-9.6, 6.5], r=1.0, nombre="planta"), dict(c=[5.3, 7.4], r=0.45, nombre="lámpara"),
                    dict(c=[-2.6, 4.6], r=0.95, nombre="mesita", alto=0.68), dict(c=[-5.8, 2.6], r=0.65, nombre="puf", alto=0.66)],
        lugares={"centro": (0, 1.5), "alfombra": (0, 2.2), "frente": (0, -2.6), "cama": (6.1, 3.6),
                 "cabecera": (6.1, 6.4), "costado_cama": (7.15, 8.15), "ventana": (3.2, 7.7), "lampara": (5.3, 6.5), "puerta": (-9.6, 1.2),
                 "baul": (-5.2, 4.8), "repisa": (-7.6, 4.6), "juguetes": (-7.0, 4.9), "ropero": (8.2, -1.4),
                 "cuadro": (-2.6, 7.8), "mesita": (-2.6, 3.0), "detras_mesita": (-2.6, 5.9),
                 "puf": (-5.8, 1.4), "detras_puf": (-5.8, 3.75), "izquierda": (-4.5, 0.5), "derecha": (4.5, 0.5), "fondo": (0, 7.6)},
    ),
    "bath": dict(
        build=lambda: (S.bath(False), bath_extra()), sun="bath", near=0.1, far=40.0,
        vistas={
            "general": GENERAL,
            "izq": dict(loc=(3.8, -8.2, 2.6), target=(-7.4, 4.0, 1.5), lens=32),
            "der": dict(loc=(-3.8, -8.2, 2.6), target=(7.6, 2.4, 1.4), lens=32),
            "detalle": dict(loc=(-1.8, -0.8, 3.0), target=(-5.4, 8.0, 1.9), lens=32),
        },
        caminable=R((-10.5, -6), (10.5, -6), (10.5, -3.9), (7.3, -3.9), (7.3, 1.9), (10.5, 1.9), (10.5, 5.4),
                    (7.7, 5.4), (7.7, 8.4), (-4.0, 8.4), (-4.0, 7.15), (-8.2, 7.15), (-8.2, 5.3), (-8.9, 5.3),
                    (-8.9, 2.9), (-10.5, 2.9)),
        obstaculos=[dict(rect=[7.6, -3.7, 10.8, 1.7], nombre="bañera"), dict(rect=[-6.5, 7.3, -3.9, 8.8], nombre="lavatorio"),
                    dict(rect=[-10.8, 3.1, -9.0, 4.9], nombre="inodoro"), dict(c=[-9.4, 6.6], r=1.0, nombre="planta"),
                    dict(c=[8.1, 6.0], r=0.85, nombre="canasto"), dict(rect=[-5.9, 6.2, -4.5, 7.0], nombre="banquito"),
                    dict(c=[2.4, 4.6], r=0.6, nombre="taburete", alto=0.95),
                    dict(c=[-2.4, 0.5], r=0.35, nombre="patito", alto=0.6), dict(c=[-1.5, 2.6], r=0.45, nombre="barquito", alto=0.85),
                    dict(c=[-1.1, 3.9], r=0.35, nombre="pelota", alto=0.64)],
        lugares={"centro": (0, 1.5), "frente": (0, -2.6), "lavabo": (-5.2, 5.6), "espejo": (-5.2, 5.6),
                 "banquito": (-5.2, 5.6), "banera": (6.6, -1.0), "bañera": (6.6, -1.0), "bañera_centro": (0, 2.0),
                 "inodoro": (-8.2, 4.0), "puerta": (-9.6, -0.6), "toallero": (7.2, 7.4), "toalla": (7.2, 7.4),
                 "ventana": (0, 7.6), "estante": (4.1, 7.6), "canasto": (7.0, 4.7), "alfombra": (-4.6, 5.0),
                 "izquierda": (-4.5, 0.5), "derecha": (4.5, 0.5), "fondo": (0, 7.6),
                 "taburete": (2.4, 3.4), "detras_taburete": (2.4, 5.7), "dentro_banera": (9.2, -1.0)},
        # altura de los pies sobre el piso en lugares elevados (dentro de la bañera: tapado de la cintura para abajo)
        lugares_z={"dentro_banera": 0.95},
    ),
    "meadow": dict(
        build=lambda: (S.meadow(False), meadow_extra()), sun="meadow", near=0.1, far=120.0,
        vistas={
            "general": GENERAL,
            "izq": dict(loc=(4.0, -8.5, 2.3), target=(-8.5, 9.5, 1.2), lens=32),
            "der": dict(loc=(-4.0, -8.5, 2.3), target=(8.5, 9.0, 1.2), lens=32),
            "detalle": dict(loc=(-2.5, 9.0, 2.2), target=(-6.5, 15.5, 0.6), lens=32),
        },
        caminable=R((-14, -6), (14, -6), (14, 10.9), (5.3, 5.3), (4.4, 6.0), (4.4, 22), (-2.4, 22), (-2.4, 13.6),
                    (-10.8, 13.6), (-10.8, 22), (-14, 22)),
        obstaculos=[dict(c=[-7, 7], r=0.6, nombre="manzano"), dict(c=[-11, 14], r=0.7, nombre="árbol"),
                    dict(c=[-5.5, 3.5], r=0.9, nombre="arbusto"), dict(c=[5.6, 4.2], r=0.85, nombre="arbusto"),
                    dict(c=[-9.5, 4.0], r=1.1, nombre="arbusto"), dict(c=[-8.5, 10.0], r=1.0, nombre="arbusto"),
                    dict(c=[3.8, 2.7], r=0.6, nombre="piedras"), dict(c=[-8.8, 8.1], r=0.8, nombre="piedras"),
                    dict(c=[-5.0, 14.2], r=0.5, nombre="piedra"), dict(c=[-3.8, 1.4], r=0.6, nombre="hongos"),
                    dict(c=[4.6, 1.3], r=0.4, nombre="hongo"), dict(c=[-12, 9], r=0.5, nombre="hongo")],
        lugares={"centro": (0, 1.0), "frente": (0, -2.4), "camino": (0.6, 6.0), "lejos": (0.6, 13.0),
                 "laguna": (-5.4, 13.0), "orilla": (-7.5, 13.1), "arbol": (-7.3, 5.7), "manzano": (-7.3, 5.7),
                 "hongos": (-2.7, 0.7), "flores": (-4.8, -1.2), "piedras": (2.7, 1.6), "cerca": (6.4, 5.3),
                 "arbusto": (-5.4, 2.3), "detras_arbusto": (-5.4, 4.9),
                 "arbusto_izq": (-5.4, 2.3), "detras_arbusto_izq": (-5.4, 4.9),
                 "arbusto_der": (4.6, 3.3), "detras_arbusto_der": (5.6, 5.35),
                 "escondite": (-9.5, 5.5), "detras_arbusto_grande": (-9.5, 5.5), "arbusto_grande": (-9.0, 2.5),
                 "detras_hongos": (-3.7, 2.5), "detras_piedras": (3.9, 3.7), "junto_arbol": (-7.0, 8.0), "izquierda": (-4.5, 0.5), "derecha": (4.5, 0.5)},
    ),
}
TEMAS["show"] = dict(
    build=lambda: (S.show(False), show_extra()), sun="show", near=0.1, far=60.0,
    vistas={
        "general": GENERAL,
        "izq": dict(loc=(4.0, -8.5, 2.6), target=(-6.5, 6.5, 1.8), lens=32),
        "der": dict(loc=(-4.0, -8.5, 2.6), target=(6.5, 6.5, 1.8), lens=32),
        # el foco: la tarima del centro con la gran estrella, de cerca
        "detalle": dict(loc=(0.0, -1.0, 2.2), target=(0.0, 10.0, 2.0), lens=32),
    },
    caminable=R(*([(-12.8, -6), (12.8, -6), (12.8, 12.6)] + ellipse_front(0, 9.5, 7.9, 4.1) + [(-12.8, 12.6)])),
    obstaculos=[dict(rect=[8.9, 10.0, 13.0, 11.0], nombre="telón der"), dict(rect=[-13.0, 10.0, -8.9, 11.0], nombre="telón izq"),
                dict(rect=[-1.8, 4.55, 1.8, 6.0], nombre="escalones", alto=0.4),
                dict(rect=[4.6, 0.2, 8.0, 4.7], nombre="candilejas der"), dict(rect=[-8.0, 0.2, -4.6, 4.7], nombre="candilejas izq"),
                dict(c=[0, 9.5], r=7.5, nombre="tarima", alto=0.6)],
    lugares={"centro": (0, 1.5), "frente": (0, -2.6), "izquierda": (-3.5, 0.5), "derecha": (3.5, 0.5),
             "foco": (0, 3.0), "tarima": (0, 8.2), "tarima_izq": (-3.6, 8.6), "tarima_der": (3.6, 8.6),
             "telon_izq": (-7.4, 5.6), "telon_der": (7.4, 5.6),
             "detras_telon_izq": (-10.3, 11.8), "detras_telon_der": (10.3, 11.8),
             "paso_telon_izq": (-8.1, 10.5), "paso_telon_der": (8.1, 10.5),
             "escalera": (0, 3.9), "escalon_1": (0, 4.8), "escalon_2": (0, 5.3)},
    lugares_z={"tarima": 0.6, "tarima_izq": 0.6, "tarima_der": 0.6, "escalon_1": 0.2, "escalon_2": 0.4},
)
TEMAS["snow"] = dict(
    build=lambda: (S.snow(False), snow_extra()), sun="snow", near=0.1, far=120.0, armar_una_vez=True,
    vistas={
        "general": GENERAL,
        "izq": dict(loc=(4.0, -8.5, 2.4), target=(-8.0, 9.0, 1.2), lens=32),
        "der": dict(loc=(-4.0, -8.5, 2.4), target=(8.5, 8.0, 1.3), lens=32),
        # la loma del trineo de cerca (con el laguito y el tobogán de los pingüinos atrás)
        "detalle": dict(loc=(1.8, -1.2, 2.3), target=(7.8, 7.4, 1.2), lens=32),
        # el lago congelado con los pingüinos y su tobogán de hielo, de cerca (la escena de los pingüinos)
        "lago": dict(loc=(-0.6, 6.2, 2.1), target=(7.4, 12.8, 0.7), lens=32),
    },
    caminable=R((-14, -6), (14, -6), (14, 20), (-14, 20)),
    # la loma es caminable: la altura del piso ahí es «relieve» (campana de Gauss); los lugares sobre ella traen lugares_z
    relieve=[dict(tipo="gauss", c=list(LOMA["c"]), alto=LOMA["alto"], sigma=LOMA["sigma"])],
    obstaculos=[dict(c=[-6.5, 11.5], r=2.3, nombre="iglú"), dict(rect=[-7.4, 8.6, -5.6, 10.0], nombre="entrada del iglú"),
                dict(c=[11.4, 14.1], r=2.1, nombre="tobogán"), dict(c=[-4.6, 3.0], r=0.9, nombre="trineo", alto=0.6),
                dict(c=[-4.2, 6.2], r=0.35, nombre="casita de pájaros"), dict(c=[-2.6, 8.5], r=0.6, nombre="arbolito"),
                dict(c=[-6.5, 1.5], r=1.2, nombre="montón", alto=0.55), dict(c=[6.8, 2.0], r=1.0, nombre="montón", alto=0.45),
                dict(c=[-9.5, 5.5], r=1.4, nombre="montón", alto=0.7), dict(c=[3.6, 8.5], r=0.8, nombre="montón", alto=0.36),
                dict(c=[-3.2, 12.5], r=0.9, nombre="montón", alto=0.4)]
               + [dict(c=[x, y], r=0.6, nombre="cerca", alto=1.1) for (x, y) in [(-4.8, 4.0), (-5.96, 4.79), (-7.12, 5.58), (-8.28, 6.37), (-9.44, 7.16), (-10.6, 7.95)]]
               + [dict(c=[x, y], r=1.0 * sc, nombre="pino") for (x, y, sc) in
                  [(-7.5, 7, 1.0), (13.0, 9.0, 1.15), (-11, 13, 1.35), (15.0, 13, 1.2), (-4, 21, 1.0), (5, 23, 0.95),
                   (-9.3, 9.5, 0.7), (2.8, 17.5, 0.75)]],
    lugares={"centro": (0, 1.5), "frente": (0, -2.6), "izquierda": (-3.2, 0.2), "derecha": (3.5, 0.5), "fondo": (0.8, 12.5),
             "arriba_loma": (7.8, 6.6), "mitad_loma": (6.5, 4.9), "abajo_loma": (5.2, 3.2), "muneco": (2.6, 5.4),
             "lago": (8.0, 11.9), "orilla_lago": (5.6, 10.3), "iglu": (-6.5, 8.0), "trineo": (-3.5, 2.4),
             "casita_pajaros": (-3.6, 5.6), "detras_monton": (6.9, 3.2), "tobogan": (8.6, 10.6),
             # para «Nieve: Bombolín conoce a los pingüinos»: la fila para esperar el turno del trineo (al pie de la
             # loma), el pingüino que habla (delante del lago, sin taparse con los pingüinos de adorno), la ronda del
             # «abrazo de pingüino» y el hielo del lago
             "fila_1": (4.1, 2.3), "fila_2": (2.6, 1.6), "fila_3": (1.1, 0.9),
             "pinguino": (4.2, 9.6), "pinguinos": (4.2, 9.6), "junto_pinguino": (2.6, 9.0),
             "ronda": (0.6, 4.6), "hielo": (6.4, 12.0), "junto_iglu": (-4.2, 8.6)},
    lugares_z={"arriba_loma": round(1.6, 3), "mitad_loma": 0.0, "abajo_loma": 0.0, "lago": 0.1, "hielo": 0.1},
)
for _k in ("arriba_loma", "mitad_loma", "abajo_loma", "detras_monton"):
    TEMAS["snow"]["lugares_z"][_k] = round(loma_z(*TEMAS["snow"]["lugares"][_k]), 3)
# ---- Navidad (11/12): el cuarto de Bombolín decorado y el pueblo navideño ----
ARBOL_CUARTO = (0.3, 6.95, 0.92)  # x, y, escala del árbol del cuarto (radio de abajo 2,0 × escala)


def cuarto_navidad_build():
    """El cuarto de Bombolín de día, decorado para Navidad: árbol con lucecitas, bolas y estrella en el centro del
    fondo (entre el dibujito y la ventana), regalos debajo, guirnaldas de lucecitas en la pared y nieve que se ve
    por la ventana (sin las nubes)."""
    S.room(False)
    room_extra()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.material_slots and o.material_slots[0].material and \
                o.material_slots[0].material.name.startswith(("wcloud", "glass")):
            bpy.data.objects.remove(o, do_unlink=True)
    WX = 3.2  # ventana: cielo de invierno con copos
    cube((WX, 8.6, 4.3), (1.65, 0.12, 1.28), mat("glassw", (150, 190, 240), 0.2, emis=0.3))
    rnd = __import__("random").Random(7)
    for _ in range(26):
        S.disc((WX + rnd.uniform(-1.5, 1.5), 8.52, 4.3 + rnd.uniform(-1.15, 1.15)), rnd.uniform(0.03, 0.07),
               mat("wflake", (255, 255, 255), 0.6, emis=0.8), 0.01)
    cube((WX, 8.45, 3.08), (1.62, 0.1, 0.1), mat("wsnow", (250, 252, 255), 0.6), 0.04)  # nieve en el marco
    x, y, sc = ARBOL_CUARTO
    S.xmas_tree(x, y, sc)
    for (px, py, w, d, h, col, rib, rz) in [(x - 1.5, y - 1.6, 0.6, 0.55, 0.5, (235, 60, 80), (255, 215, 70), 0.3),
                                            (x - 0.55, y - 1.95, 0.45, 0.45, 0.36, (70, 150, 240), (255, 255, 255), -0.2),
                                            (x + 0.65, y - 1.85, 0.65, 0.6, 0.55, (255, 200, 60), (235, 60, 80), 0.1),
                                            (x + 1.6, y - 1.35, 0.42, 0.42, 0.4, (140, 210, 120), (235, 60, 80), 0.6),
                                            (x + 0.05, y - 2.5, 0.36, 0.36, 0.3, (200, 120, 240), (255, 255, 255), -0.4)]:
        S.present(px, py, w, d, h, col, rib, rz)
    LC = [(255, 80, 80), (255, 215, 70), (90, 180, 255), (120, 230, 120), (255, 130, 220)]
    pts = [(-10.6, 8.6, 6.9), (-6.2, 8.6, 6.9), (-1.8, 8.6, 6.9), (1.1, 8.6, 6.9), (5.6, 8.6, 6.9), (10.6, 8.6, 6.9)]
    for a, b in zip(pts, pts[1:]):
        S.light_string(a, b, 0.55, 12, LC)
    for zz in (6.3, 3.0):  # guirnaldas también en las paredes de los costados
        S.light_string((-10.8, -2.0, zz), (-10.8, 7.5, zz), 0.5, 14, LC)
    S.point((x, y - 2.5, 2.2), 45, (255, 210, 150), 1.2, shadow=False)
    bpy.context.scene.view_settings.exposure = -0.22  # la pared amarilla y la estrella salían quemadas


def pueblo_extra():
    """El pueblo navideño para el mundo 3D: saca el muñeco ya armado (lo arma la historia) y los copos fijos (el
    motor los anima), baja el relieve del piso (los pies van a z = 0) y agrega piso grande, pinos y montones a los
    costados para las vistas izq y der."""
    for o in list(bpy.data.objects):
        if o.type != "MESH" or not o.material_slots or not o.material_slots[0].material:
            continue
        n, (x, y, z) = o.material_slots[0].material.name, o.location
        if math.hypot(x - 6.0, y - 6.6) < 1.5 and z < 3.6 and not n.startswith(("lamp", "polegold")):
            bpy.data.objects.remove(o, do_unlink=True)
        elif n.startswith("flake"):
            bpy.data.objects.remove(o, do_unlink=True)
    for o in bpy.data.objects:
        for md in getattr(o, "modifiers", []):
            if md.type == "DISPLACE" and md.strength > 0.3:
                md.strength = 0.12
    W = mat("snowg", (232, 238, 255), 0.65)
    cyl((0, 0, -0.4), 160, 0.5, W, v=96)
    for (x, y, sc, gc) in [(-17, 3, 1.3, (40, 135, 100)), (-21, 11, 1.5, (45, 140, 95)), (-16, -5, 1.1, (50, 145, 100)),
                           (17, 1, 1.2, (40, 135, 100)), (21, 9, 1.5, (45, 140, 95)), (16, -6, 1.1, (50, 145, 100)),
                           (-26, -2, 1.4, (40, 130, 105)), (26, -1, 1.4, (45, 140, 100))]:
        S.snowy_pine(x, y, sc, gc, (235, 240, 255))
    S.snow_piles([(-13.5, -2, 1.2), (13.5, -1.5, 1.1)], mat("snowpile", (240, 244, 255), 0.6))


TEMAS["cuarto_navidad"] = dict(
    TEMAS["room"], build=cuarto_navidad_build, sun="room",
    obstaculos=TEMAS["room"]["obstaculos"] + [dict(c=[ARBOL_CUARTO[0], ARBOL_CUARTO[1]], r=1.95, nombre="árbol de Navidad"),
                                             dict(rect=[-1.6, 4.2, 2.3, 5.8], nombre="regalos", alto=0.55)],
    lugares=dict(TEMAS["room"]["lugares"], arbol=(0.3, 3.5), regalos=(0.3, 3.5), junto_arbol_izq=(-2.0, 4.6),
                 junto_arbol_der=(3.0, 5.0), fondo=(0.3, 3.5), ventana=(3.6, 7.6), en_cama=(8.6, 5.0)),
    lugares_z={"en_cama": 1.2},
)
TEMAS["pueblo_navidad"] = dict(
    build=lambda: (S.xmas(False), pueblo_extra()), sun="xmas", near=0.1, far=120.0, armar_una_vez=True,
    vistas={
        "general": GENERAL,
        # el árbol gigante con los regalos
        "izq": dict(loc=(3.5, -8.0, 2.4), target=(-6.5, 6.0, 2.2), lens=32),
        # el farolito, las casitas de la derecha y el camino
        "der": dict(loc=(-4.0, -8.5, 2.4), target=(8.0, 6.5, 1.6), lens=32),
        # el árbol de cerca (para el gancho y los primeros planos junto al árbol)
        "detalle": dict(loc=(-1.4, -1.2, 2.0), target=(-5.6, 6.0, 2.0), lens=28),
        # la calle del pueblo hacia las casitas
        "aldea": dict(loc=(0.5, -2.5, 2.0), target=(0.0, 14.0, 2.6), lens=30),
    },
    caminable=R((-12, -6), (12, -6), (12, 8.4), (-12, 8.4)),
    obstaculos=[dict(c=[-5.6, 6.0], r=2.15, nombre="árbol de Navidad"),
                dict(rect=[-7.9, 3.6, -3.3, 5.5], nombre="regalos", alto=0.45),
                dict(rect=[6.0, 3.3, 7.5, 4.7], nombre="regalos", alto=0.35),
                dict(c=[8.4, 6.8], r=0.35, nombre="farol"),
                dict(c=[-3.0, 3.2], r=0.3, nombre="bastón"), dict(c=[3.2, 3.6], r=0.3, nombre="bastón"),
                dict(c=[-2.6, 7.6], r=0.3, nombre="bastón"), dict(c=[2.6, 8.0], r=0.3, nombre="bastón"),
                dict(c=[-8.8, 2.0], r=1.3, nombre="montón", alto=0.6), dict(c=[8.8, 1.8], r=1.2, nombre="montón", alto=0.55),
                dict(c=[-10.5, 6.5], r=1.4, nombre="montón", alto=0.7), dict(c=[10.8, 6.5], r=1.3, nombre="montón", alto=0.6)]
               + [dict(c=[px, py], r=0.3, nombre="poste") for (px, py) in [(-11.5, 8.5), (-6.5, 9.2), (0.0, 9.6), (6.5, 9.2), (11.5, 8.5)]],
    lugares={"centro": (0, 1.5), "frente": (0, -2.6), "izquierda": (-3.6, 0.6), "derecha": (3.8, 0.6),
             "arbol": (-3.4, 2.4), "regalos": (-4.6, 2.6), "muneco": (5.6, 5.8), "farol": (7.4, 5.4),
             "camino": (0.0, 6.0), "fondo": (0.0, 7.6), "junto_baston": (-1.8, 3.4), "plaza": (1.2, 3.8)},
)
# ---- Día 24 (20/12): la plaza del pueblo con el árbol SIN estrella (se llama «pueblo_sinestrella» y no
# «pueblo_navidad_…» para que mundo.temas_disponibles no mezcle sus vistas con las del pueblo de siempre) ----
def _pueblo_sin():
    S.XMAS_SIN_ESTRELLA = True
    try:
        return S.xmas(False), pueblo_extra()
    finally:
        S.XMAS_SIN_ESTRELLA = False


TEMAS["pueblo_sinestrella"] = dict(TEMAS["pueblo_navidad"], build=_pueblo_sin)
# ---- Día 22 (16/12): la cocina navideña de Abu Tortu (3d/cocina.py) ----
import cocina as _cocina  # noqa: E402
TEMAS["cocina_navidad"] = _cocina.TEMA
TEMAS["cocina"] = _cocina.TEMA_DIA  # 26/12: la misma cocina sin Navidad, con jardín verde
import valle as _valle  # noqa: E402
TEMAS["valle_dinos"] = _valle.TEMA  # día 28: el valle de los dinosaurios
import plaza as _plaza  # noqa: E402
TEMAS["valle_tarde"] = _valle.TEMA_TARDE  # 1/1: antes era una copia teñida del día
TEMAS["valle_noche"] = _valle.TEMA_NOCHE  # 28/12: antes era una copia teñida del día
TEMAS["plaza"] = _plaza.TEMA  # 26/12: la plaza de juegos (episodios/juegos.py)
import banio as _banio, bosque as _bosque, casa_abu as _casa_abu, jardin as _jardin, playa as _playa  # noqa: E401,E402
TEMAS["bosque"], TEMAS["casaabu"], TEMAS["playa"] = _bosque.TEMA, _casa_abu.TEMA, _playa.TEMA  # 26/12
TEMAS["bath"], TEMAS["meadow"] = _banio.TEMA, _jardin.TEMA  # 26/12: baño y jardín nuevos
# la noche es el mismo prado, más oscuro y con luna
TEMAS["night"] = dict(TEMAS["meadow"], build=_banio.Z.armando(_jardin.jardin_noche), sun="night",
                      obstaculos=TEMAS["meadow"]["obstaculos"] + _jardin.OBST_NOCHE)  # el jardín nuevo, de noche
TEMAS["noche_playa"], TEMAS["noche_plaza"] = _playa.TEMA_NOCHE, _plaza.TEMA_NOCHE  # especial de Año Nuevo (31/12)
TEMAS["noche_bosque"] = _bosque.TEMA_NOCHE  # el bosque de noche, con luna y faroles (día 29)


# ---- la nieve de noche (especial de Año Nuevo, 28/12): luna, iglú con luz adentro y faroles junto al camino
FAROLES_NIEVE = [(-2.7, 4.6), (3.4, 6.2), (-1.9, 14.5), (2.5, 14.0)]


def nieve_noche():
    import piezas as Z
    S.snow(False), snow_extra()
    for (x, y) in FAROLES_NIEVE:
        P_, N_ = mat("poste", (96, 74, 62), 0.6), mat("snowpile", (250, 252, 255), 0.6)
        cyl((x, y, 0.95), 0.06, 1.9, P_)
        sph((x, y, 0.05), (0.42, 0.42, 0.16), N_, seg=32)
        sph((x, y, 2.05), (0.22, 0.22, 0.25), mat("farl", (255, 206, 120), 0.3, emis=2.0), seg=32)
        S.cone((x, y, 2.34), 0.29, 0.03, 0.2, P_)
        sph((x, y, 2.43), (0.2, 0.2, 0.09), N_, seg=24)
    Z.anochecer()
    for m in bpy.data.materials:   # nieve de noche: azul suave, no eléctrico
        b = m.node_tree and m.node_tree.nodes.get("Principled BSDF")
        if b and m.name.startswith(("snow", "hill", "mcap", "mount")):
            r, g, z, _ = b.inputs["Base Color"].default_value
            gr = (r + g + z) / 3
            b.inputs["Base Color"].default_value = [(c * 0.45 + gr * 0.55) * 0.92 for c in (r, g, z)] + [1]
    Z.luna((13, 60, 18), 1.4)
    Z.faroles([(x, y - 0.4, 2.0, 100) for (x, y) in FAROLES_NIEVE] + [(-5.9, 8.9, 0.8, 90), (-0.5, 0.5, 5.0, 70), (6.0, 1.5, 4.5, 70), (7.4, 11.0, 2.6, 90)])
    Z.relleno(0.30, (0.74, 0.82, 1.0))


TEMAS["noche_nieve"] = dict(TEMAS["snow"], build=nieve_noche, sun="night",
                            obstaculos=TEMAS["snow"]["obstaculos"] + [dict(c=[x, y], r=0.3, nombre="farol") for (x, y) in FAROLES_NIEVE])
# el cuarto de noche: misma geometría, cámaras y lugares que room (más la mesa de luz y «en_cama», sobre el colchón).
# Se llama «cuarto_noche» y no «room_noche»: mundo.temas_disponibles("room") toma todo archivo que empiece con
# «room_», y las vistas de noche se colarían como vistas del cuarto de día.
TEMAS["cuarto_noche"] = dict(
    TEMAS["room"], build=cuarto_noche_build, sun="cuarto_noche",
    obstaculos=TEMAS["room"]["obstaculos"] + [dict(rect=[9.3, 0.25, 10.8, 1.45], nombre="mesa de luz")],
    lugares=dict(TEMAS["room"]["lugares"], en_cama=(8.6, 5.0)),
    lugares_z={"en_cama": 1.2},
)


def _pista_cfg():
    """Pista de carrera recta (3d/pista.py): largada en x = -24, meta en x = +24, 5 carriles a lo largo de X."""
    import pista as P
    cy = P.CARRILES_Y
    lug = {"centro": (0.0, 0.0), "largada": (P.LARGADA_X - 0.8, 0.0), "meta": (P.META_X, 0.0),
           "despues_meta": (P.META_X + 3.0, 0.0), "antes_meta": (P.META_X - 4.0, 0.0), "mitad": (0.0, 0.0)}
    for k, y in enumerate(cy, 1):
        lug[f"largada_{k}"] = (P.LARGADA_X - 0.8, y)  # parados detrás de la línea, sobre el círculo de su carril
        lug[f"meta_{k}"] = (P.META_X, y)
        lug[f"despues_meta_{k}"] = (P.META_X + 3.0, y)
        lug[f"centro_{k}"] = (0.0, y)
        lug[f"lateral_{k}"] = (8.0, y)  # delante de la cámara lateral_cerca
    # al costado de la pista, para los que miran (Abu Tortu, el que da la largada): fuera de los carriles
    lug.update({"costado_largada": (P.LARGADA_X + 1.5, -5.6), "costado_meta": (P.META_X - 6.0, -6.2),
                "costado_centro": (0.0, -5.6), "tribuna_meta": (P.META_X - 2.0, 6.0)})
    return dict(
        build=lambda: P.pista_build(), sun="meadow", near=0.1, far=160.0, armar_una_vez=True,
        vistas={
            # de costado, como la carrera de hoy, centrada en la mitad de la pista (unos 15 m de ancho en el carril 3)
            "general": dict(loc=(0.0, -13.0, 2.8), target=(0.0, 0.0, 0.9), lens=32),
            # desde atrás y un poco arriba de la línea de largada, mirando hacia la meta
            "largada": dict(loc=(P.LARGADA_X - 9.5, 0.0, 3.4), target=(P.LARGADA_X + 14.0, 0.0, 0.7), lens=30, dmax=45.0),
            # de frente, desde detrás del arco de llegada: se ven venir los corredores por debajo del cartel
            "llegada": dict(loc=(P.META_X + 14.0, 0.0, 2.4), target=(P.META_X - 12.0, 0.0, 2.4), lens=30, dmax=45.0),
            # de costado y de cerca, cámara baja (primeros planos corriendo), cerca de la meta
            "lateral_cerca": dict(loc=(8.0, -9.4, 1.35), target=(8.0, 0.0, 1.05), lens=32),
            # 3/4 desde adelante y más cerca: la izquierda muestra la largada y la derecha el arco de llegada
            "izq": dict(loc=(-15.0, -12.0, 3.0), target=(-24.0, 0.5, 1.4), lens=32),
            "der": dict(loc=(14.0, -14.5, 3.0), target=(24.0, 0.5, 2.0), lens=28),
            # tira ancha de costado para seguir a los que corren de punta a punta (ver mundo3d.md, «Pista de carrera»):
            # 10240 x 1440, cámara lejos (60 m) con lente larga: poca deformación en los bordes; cubre x = -28 … 28
            "seguimiento": dict(loc=(0.0, -60.0, 7.0), target=(0.0, 0.0, 2.8), lens=37.9, res=(10240, 1440), dmax=80.0),
        },
        caminable=R((-34, -5.0), (34, -5.0), (34, 5.0), (-34, 5.0)),
        obstaculos=[dict(c=[P.META_X, s * P.POSTE_META_Y], r=0.45, nombre="poste de la meta") for s in (-1, 1)]
                   + [dict(c=[P.LARGADA_X, s * P.POSTE_LARGADA_Y], r=0.35, nombre="poste de la largada") for s in (-1, 1)]
                   + [dict(c=[P.META_X + 1.2, s * (P.POSTE_META_Y + 1.0)], r=0.2, nombre="bandera a cuadros") for s in (-1, 1)]
                   + [dict(rect=[-44, P.CERCA_Y - 0.25, 44, P.CERCA_Y + 0.25], nombre="cerca", alto=1.3)],
        lugares=lug,
        # datos propios de la pista (además del contrato)
        extra_json={"carriles": [[[-28.0, y], [30.0, y]] for y in cy],
                    "carriles_y": cy, "ancho_carril": P.CARRIL_W, "largada_x": P.LARGADA_X, "meta_x": P.META_X,
                    "sentido": [1.0, 0.0], "cartel_meta_z": 3.85,
                    "nota": "carril 1 = el más cercano a la cámara de costado (y = -3,6); se corre hacia +x"},
    )


TEMAS["pista"] = _pista_cfg()


# ------------------------------------------------------------------ render
def depth_compositor(sc, tmpdir):
    """Compositor: la imagen sale tal cual y el pase Depth (z de cámara) se guarda en un EXR de 32 bits."""
    sc.view_layers[0].use_pass_z = True
    ng = bpy.data.node_groups.new("comp", "CompositorNodeTree")
    sc.compositing_node_group = ng
    rl = ng.nodes.new("CompositorNodeRLayers")
    ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    go = ng.nodes.new("NodeGroupOutput")
    ng.links.new(rl.outputs["Image"], go.inputs[0])
    fo = ng.nodes.new("CompositorNodeOutputFile")
    fo.format.media_type = "IMAGE"
    fo.directory = tmpdir + "/"
    fo.file_name = "depth"
    fo.format.file_format = "OPEN_EXR"
    fo.format.color_depth = "32"
    fo.format.color_mode = "BW"
    fo.file_output_items.new("FLOAT", "Depth")
    ng.links.new(rl.outputs["Depth"], fo.inputs["Depth"])


def write_depth(exr, path, near, far):
    im = bpy.data.images.load(exr)
    w, h = im.size
    a = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4)[::-1, :, 0]
    bpy.data.images.remove(im)
    sky = ~np.isfinite(a) | (a > far * 0.999)
    v = np.clip((a - near) / (far - near), 0, 1) * 65535
    v[sky] = 65535
    from PIL import Image
    Image.fromarray(v.round().astype(np.uint16)).save(path)
    return float(sky.mean())


def medir(sc, fo, tmp, base, cfg):
    """Segunda pasada rápida, solo para la profundidad: sin el pasto fino ni los halos (así el pasto no tapa los pies)."""
    for f in glob.glob(tmp + "/*.exr"):
        os.remove(f)
    for o in Q.SIN_PROFUNDIDAD:
        o.hide_render = True
    n, sc.eevee.taa_render_samples = sc.eevee.taa_render_samples, 1
    ruta, sc.render.filepath = sc.render.filepath, tmp + "/nada.png"
    bpy.ops.render.render(write_still=True)
    write_depth(glob.glob(tmp + "/*.exr")[0], base + "_z.png", cfg["near"], cfg["far"])
    sc.eevee.taa_render_samples, sc.render.filepath = n, ruta
    for o in Q.SIN_PROFUNDIDAD:
        o.hide_render = False


def render_view(tema, vista, cfg, vc, base):
    rw, rh = vc.get("res", (2560, 1440))
    sc = S.reset(rw * W // 2560, rh * H // 1440)
    sc.eevee.taa_render_samples = 1 if PREVIEW else SAMPLES
    S.camera(sc, False)
    cam = sc.camera
    cam.location = vc["loc"]
    cam.data.lens = vc.get("lens", LENS)
    cam.data.sensor_width = SENSOR
    cam.data.sensor_fit = "HORIZONTAL"
    cam.rotation_euler = look_euler(vc["loc"], vc["target"])
    cam.data.clip_start, cam.data.clip_end = cfg["near"], 400.0
    e, c = S.SUN[cfg["sun"]]
    S.sun(sc, e, c)
    cfg["build"]()
    Q.rematar(tema, cfg)
    tmp = base + "_tmpz"
    shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(tmp)
    if not PREVIEW:
        depth_compositor(sc, tmp)
    sc.render.filepath = base + ".png"
    bpy.ops.render.render(write_still=True)
    if not PREVIEW:
        medir(sc, None, tmp, base, cfg)
    shutil.rmtree(tmp, ignore_errors=True)
    print("OK", tema, vista, flush=True)


def render_views_once(tema, cfg, nombres, carpeta):
    """Arma el escenario UNA vez y renderiza todas las vistas pedidas moviendo la cámara (para escenarios con
    miles de objetos, como la pista: armarlo de nuevo por vista tarda mucho)."""
    sc = S.reset(W, H)
    sc.eevee.taa_render_samples = 1 if PREVIEW else SAMPLES
    S.camera(sc, False)
    cam = sc.camera
    e, c = S.SUN[cfg["sun"]]
    S.sun(sc, e, c)
    cfg["build"]()
    Q.rematar(tema, cfg)
    fo = None
    if not PREVIEW:
        depth_compositor(sc, carpeta)
        fo = [n for n in sc.compositing_node_group.nodes if n.bl_idname == "CompositorNodeOutputFile"][0]
    for v in nombres:
        vc = cfg["vistas"][v]
        base = os.path.join(carpeta, f"{tema}_{v}")
        rw, rh = vc.get("res", (2560, 1440))
        sc.render.resolution_x, sc.render.resolution_y = rw * W // 2560, rh * H // 1440
        cam.location = vc["loc"]
        cam.data.lens = vc.get("lens", LENS)
        cam.data.sensor_width = SENSOR
        cam.data.sensor_fit = "HORIZONTAL"
        cam.rotation_euler = look_euler(vc["loc"], vc["target"])
        rel = None
        if vc.get("relleno"):  # vista a contraluz: un sol suave desde la cámara, sin sombra, solo para esta toma
            rel = bpy.data.objects.new("relleno", bpy.data.lights.new("relleno", "SUN"))
            rel.data.energy, rel.data.use_shadow, rel.rotation_euler = vc["relleno"], False, cam.rotation_euler
            sc.collection.objects.link(rel)
        cam.data.clip_start, cam.data.clip_end = cfg["near"], 400.0
        tmp = base + "_tmpz"
        shutil.rmtree(tmp, ignore_errors=True)
        os.makedirs(tmp)
        if fo is not None:
            fo.directory = tmp + "/"
        sc.render.filepath = base + ".png"
        bpy.ops.render.render(write_still=True)
        if not PREVIEW:
            medir(sc, fo, tmp, base, cfg)
        shutil.rmtree(tmp, ignore_errors=True)
        if rel is not None:
            bpy.data.objects.remove(rel, do_unlink=True)
        print("OK", tema, v, flush=True)


def view_json(tema, vista, cfg, vc):
    rot = look_euler(vc["loc"], vc["target"])
    RW, RH = vc.get("res", (2560, 1440))
    cam = Cam(vc["loc"], rot, vc.get("lens", LENS), RW, RH)
    alto, vuelo, _ = heights(0.0)
    hp = alto["PIPO"]
    poly = [tuple(p) for p in cfg["caminable"]]
    # zona del piso donde un personaje entero entra en cuadro: pies arriba de 0,97 H, cabeza abajo de 0,03 H,
    # dentro de los costados (6 %) y no más lejos que 60 % del far (o 22 m afuera) para que no quede diminuto
    mw = 0.06 * 2560
    dmax = vc.get("dmax", min(cfg["far"] * 0.6, 24.0))
    for hp_ in [cam.halfplane("v<=", 0.97 * RH), cam.halfplane("v>=", 0.03 * RH, height=hp),
                cam.halfplane("u>=", mw), cam.halfplane("u<=", RW - mw), cam.halfplane("d<=", dmax),
                cam.halfplane("d<=", 1e9)]:
        poly = clip(poly, hp_)
    lug = {k: [float(x), float(y)] for k, (x, y) in cfg["lugares"].items()}
    lz = cfg.get("lugares_z", {})

    def en_cuadro(k, p):
        if k not in lz:
            return len(poly) > 2 and inside(poly, p)
        u0, v0, d0 = cam.project((p[0], p[1], lz[k]))
        u1, v1, _ = cam.project((p[0], p[1], lz[k] + hp))
        return d0 > 0.5 and mw <= u0 <= RW - mw and 0 <= v1 and v0 <= RH
    vis = [k for k, p in lug.items() if en_cuadro(k, p)]
    out = {"tema": tema, "vista": vista, "res": [RW, RH],
            "camara": {"loc": [float(v) for v in vc["loc"]], "rot_euler": [round(v, 6) for v in rot],
                       "lens_mm": float(vc.get("lens", LENS)), "sensor_w_mm": SENSOR, "shift": [0.0, 0.0],
                       "target": [float(v) for v in vc["target"]]},
            "near": cfg["near"], "far": cfg["far"], "piso_z": 0.0,
            "caminable": [[round(x, 3), round(y, 3)] for x, y in poly],
            "caminable_mundo": cfg["caminable"],
            "lugares": lug, "lugares_visibles": vis, "lugares_z": cfg.get("lugares_z", {}), "relieve": cfg.get("relieve", []),
            "obstaculos": cfg.get("obstaculos", []),
            "alto_personajes": alto, "vuelo": vuelo}
    out.update(cfg.get("extra_json", {}))
    return out


# ------------------------------------------------------------------ hoja de control
def turbo(t):
    """Falso color simple (azul cerca -> rojo lejos)."""
    t = np.clip(t, 0, 1)
    r = np.clip(1.5 - abs(4 * t - 3), 0, 1)
    g = np.clip(1.5 - abs(4 * t - 2), 0, 1)
    b = np.clip(1.5 - abs(4 * t - 1), 0, 1)
    return (np.stack([r, g, b], -1) * 255).astype(np.uint8)


def hoja(tema, cfg, nombres):
    from PIL import Image, ImageDraw, ImageFont
    TW, TH = 960, 540
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
        big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
    except OSError:
        font = big = ImageFont.load_default()
    sheet = Image.new("RGB", (2 * TW + 30, len(nombres) * (TH + 76) + 60), (40, 40, 48))
    d = ImageDraw.Draw(sheet)
    d.text((10, 12), f"Hoja de control: {tema}", fill=(255, 255, 255), font=big)
    for i, v in enumerate(nombres):
        base = os.path.join(OUT, f"{tema}_{v}")
        y0 = 60 + i * (TH + 76)
        if not os.path.exists(base + ".png"):
            d.text((10, y0), f"{v}: falta", fill=(255, 120, 120), font=big)
            continue
        js = json.load(open(base + ".json"))
        col = Image.open(base + ".png").convert("RGBA")
        bgc = Image.new("RGBA", col.size, (25, 35, 95, 255) if tema == "night" else (150, 200, 250, 255))  # cielo de prueba
        bgc.alpha_composite(col)
        rw, rh = js["res"]
        tw, th = (TW, TH) if rw * 9 == rh * 16 else (2 * TW + 10, int((2 * TW + 10) * rh / rw))  # vistas anchas: a lo ancho
        col = bgc.convert("RGB").resize((tw, th), Image.LANCZOS)
        cam = Cam(js["camara"]["loc"], js["camara"]["rot_euler"], js["camara"]["lens_mm"], tw, th)
        dc = ImageDraw.Draw(col, "RGBA")
        poly = js["caminable"]
        if len(poly) > 2:
            pts = [cam.project((x, y, js["piso_z"]))[:2] for x, y in poly]
            dc.polygon(pts, fill=(255, 255, 0, 40), outline=(255, 255, 0, 255))
            dc.line(pts + [pts[0]], fill=(255, 230, 0, 255), width=3)
        hp = js["alto_personajes"]["PIPO"]
        for k, (x, y) in js["lugares"].items():
            z0 = js["piso_z"] + js.get("lugares_z", {}).get(k, 0.0)
            u, vv, dd = cam.project((x, y, z0))
            if dd <= 0.2 or not (-50 < u < tw + 50 and -50 < vv < th + 50):
                continue
            ut, vt, _ = cam.project((x, y, z0 + hp))
            dc.line([(u, vv), (ut, vt)], fill=(255, 60, 60, 200), width=3)  # alto de Bombolín en ese lugar
            dc.ellipse([u - 6, vv - 6, u + 6, vv + 6], fill=(255, 40, 40, 255), outline=(255, 255, 255, 255), width=2)
            dc.text((u + 8, vv - 20), k, fill=(255, 255, 255, 255), font=font, stroke_width=3, stroke_fill=(0, 0, 0, 255))
        sheet.paste(col, (10, y0))
        z = np.array(Image.open(base + "_z.png")).astype(np.float32) / 65535
        dep = js["near"] + z * (js["far"] - js["near"])
        esc = 30.0 if rw * 9 == rh * 16 else 90.0  # la tira de seguimiento está a más de 50 m
        t = np.clip(dep / esc, 0, 1) ** 0.6
        img = turbo(t)
        img[z >= 0.99999] = (20, 20, 20)
        if tw == TW:
            zi = Image.fromarray(img).resize((TW, TH), Image.NEAREST)
            sheet.paste(zi, (TW + 20, y0))
        else:  # vista ancha: la profundidad va debajo del color
            zi = Image.fromarray(img).resize((tw, th), Image.NEAREST)
            sheet.paste(zi, (10, y0 + th + 4))
        d.text((10, y0 + TH + 4), f"{v}  cam {js['camara']['loc']} -> {js['camara']['target']}  lente {js['camara']['lens_mm']:g}  "
               f"PIPO {hp:.2f} m   |   profundidad: azul cerca, rojo lejos, gris = cielo (0-30 m)", fill=(230, 230, 230), font=font)
        d.text((10, y0 + TH + 28), f"visibles: {', '.join(js['lugares_visibles'])}", fill=(200, 220, 200), font=font)
    sheet.save(os.path.join(OUT, f"hoja_{tema}.jpg"), quality=88)


def main():
    import desierto as _desierto  # los cuatro desiertos (Reyes) también se piden desde aquí
    _desierto.registrar(TEMAS)
    temas = TEMAS_PEDIDOS or ["room", "bath", "meadow", "night"]
    for tema in temas:
        cfg = TEMAS[tema]
        nombres = [v for v in cfg["vistas"] if not VISTAS_PEDIDAS or v in VISTAS_PEDIDAS]
        if cfg.get("armar_una_vez") and not SOLO_HOJAS:
            carpeta = os.path.join(OUT, "preview") if PREVIEW else OUT
            os.makedirs(carpeta, exist_ok=True)
            falta = [v for v in nombres if PREVIEW or FORCE or not (
                os.path.exists(os.path.join(OUT, f"{tema}_{v}.png")) and os.path.exists(os.path.join(OUT, f"{tema}_{v}_z.png")))]
            if falta:
                render_views_once(tema, cfg, falta, carpeta)
            if PREVIEW:
                continue
            for v in nombres:
                with open(os.path.join(OUT, f"{tema}_{v}.json"), "w") as f:
                    json.dump(view_json(tema, v, cfg, cfg["vistas"][v]), f, ensure_ascii=False, indent=1)
            fondo_plano(tema)
            hoja(tema, cfg, list(cfg["vistas"]))
            continue
        for v in nombres:
            vc = cfg["vistas"][v]
            if PREVIEW:
                os.makedirs(os.path.join(OUT, "preview"), exist_ok=True)
                render_view(tema, v, cfg, vc, os.path.join(OUT, "preview", f"{tema}_{v}"))
                continue
            base = os.path.join(OUT, f"{tema}_{v}")
            if not SOLO_HOJAS and (FORCE or not (os.path.exists(base + ".png") and os.path.exists(base + "_z.png"))):
                render_view(tema, v, cfg, vc, base)
            with open(base + ".json", "w") as f:
                json.dump(view_json(tema, v, cfg, vc), f, ensure_ascii=False, indent=1)
        if not PREVIEW:
            fondo_plano(tema)
            hoja(tema, cfg, list(cfg["vistas"]))


def fondo_plano(tema):
    """Cada tema nuevo necesita también su fondo plano <tema>_h.png (episode.py lo pide): la vista general en 1920x1080."""
    d, g = os.environ.get("BOMBOLIN_BG3D"), os.path.join(OUT, f"{tema}_general.png")
    if d and os.path.isdir(d) and os.path.exists(g) and not os.path.exists(os.path.join(d, f"{tema}_h.png")):
        from PIL import Image
        Image.open(g).convert("RGBA").resize((1920, 1080), Image.LANCZOS).save(os.path.join(d, f"{tema}_h.png"))


if __name__ == "__main__":
    main()
