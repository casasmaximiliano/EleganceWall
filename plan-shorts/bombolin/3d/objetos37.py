"""Curitas de «¡Ay, me lastimé!» (canción del sábado 2/1): acolchadas, con almohadilla, agujeritos y dibujo en relieve.
curita37_X (X = amarilla con estrellas, roja con corazones, azul con lunares, rosa con corazones, gigante arcoíris).
botiquin37: valijita blanca con una curita en cruz, abierta y con curitas asomando (sin la cruz roja, que es un emblema protegido).
Uso: python3 objetos37.py CARPETA [objeto ...]"""
import math
import os

import bpy

import modelos as M
from modelos import mat, sphere
from objetos import cam, setup
from objetos4 import fit
from objetos36 import _malla

COL = dict(amarilla=((255, 205, 50), (255, 255, 255)), roja=((240, 62, 72), (255, 255, 255)), azul=((60, 140, 245), (255, 255, 255)),
           rosa=((255, 130, 190), (255, 255, 255)), gigante=((255, 150, 60), (255, 240, 130)))


def _caja(hx, hz, hy, r, m, centro=(0, 0, 0), curva=0.0, name="c", n=14):
    """Lámina de bordes redondos en el plano XZ (mira a la cámara), espesor hy, comba «curva» (las puntas van hacia atrás)."""
    pts = []
    for cx, cz, a0 in ((hx - r, hz - r, 0), (-hx + r, hz - r, 90), (-hx + r, -hz + r, 180), (hx - r, -hz + r, 270)):
        pts += [(cx + r * math.cos(math.radians(a0 + 90 * k / n)), cz + r * math.sin(math.radians(a0 + 90 * k / n))) for k in range(n + 1)]
    N = len(pts)
    capas = [(1.0 - 0.035 * (1 - math.sin(t)), hy * math.cos(t)) for t in [math.pi * k / 10 for k in range(11)]]
    an = [(0.0, 0), (0.25, 0), (0.5, 0), (0.75, 0), (0.92, 0)]
    vs, fs, filas = [], [], []

    def fila(s, y):
        b = len(vs)
        for x, z in pts:
            X = x * s
            vs.append((centro[0] + X, centro[1] + y + curva * X * X, centro[2] + z * s))
        filas.append(b)
    for s, _ in an:
        fila(max(s, 0.001), -hy)
    for s, y in capas:
        fila(s, -y)
    for s, _ in reversed(an):
        fila(max(s, 0.001), hy)
    for a, b in zip(filas, filas[1:]):
        for j in range(N):
            k = (j + 1) % N
            fs.append((a + j, a + k, b + k, b + j))
    return _malla(vs, fs, m, name, 0)


def _forma(tipo, x, z, r, y, m):
    if tipo == "lunar":
        return sphere((x, y, z), (r, 0.018, r), m, seg=32)
    pts = []
    for k in range(120):
        t = 2 * math.pi * k / 120
        if tipo == "estrella":
            q = r * (0.80 + 0.30 * math.cos(5 * t))
            pts.append((q * math.sin(t), q * math.cos(t)))
        else:
            pts.append((r * 16 * math.sin(t) ** 3 / 15, r * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 15))
    vs, fs, N = [], [], len(pts)
    for s, h in ((1.0, 0.02), (0.97, -0.008), (0.88, -0.02), (0.5, -0.026), (0.001, -0.027)):
        vs += [(x + a * s, y + h, z + b * s) for a, b in pts]
    for f in range(4):
        fs += [(f * N + j, f * N + (j + 1) % N, (f + 1) * N + (j + 1) % N, (f + 1) * N + j) for j in range(N)]
    return _malla(vs, fs, m, tipo, 0)


DIB = dict(amarilla="estrella", roja="corazon", azul="lunar", rosa="corazon", gigante="estrella")


def _curita(c, dx=0.0, dz=0.0, dy=0.0, k=1.0, giro=0.0):
    antes = set(bpy.context.scene.objects)
    col, dib = COL[c]
    b = mat("curita37" + c, col, 0.5, sss=0.05)
    cv = 0.10
    _caja(1.0, 0.36, 0.055, 0.355, b, curva=cv)
    _caja(0.33, 0.33, 0.045, 0.10, mat("almohadilla37" + c, tuple(int(v + (255 - v) * 0.45) for v in col), 0.75), (0, -0.045, 0), cv)
    d = mat("dibujo37" + c, dib, 0.45)
    Y = lambda x: -0.062 + cv * x * x  # noqa: E731
    _forma(DIB[c], 0, 0, 0.20, -0.095, d)
    for s in (-1, 1):
        _forma(DIB[c], s * 0.66, 0.0, 0.15, Y(0.66), d)
        for x in (0.42, 0.50, 0.84):
            for z in (-0.20, 0.20) if x != 0.84 else (-0.13, 0.13):
                sphere((s * x, Y(x) + 0.004, z), (0.022, 0.012, 0.022), mat("aguj37" + c, tuple(int(v * 0.6) for v in col), 0.8), seg=16)
    nuevos = [o for o in bpy.context.scene.objects if o not in antes]
    if dx or dz or dy or k != 1 or giro:
        e = bpy.data.objects.new("grupo", None)
        bpy.context.scene.collection.objects.link(e)
        for o in nuevos:
            if o.parent is None:
                o.parent = e
        e.location, e.scale, e.rotation_euler = (dx, dy, dz), (k, k, k), (0, math.radians(giro), 0)


def curita(c):
    sc = setup()
    _curita(c)
    cam(sc, (0, 0, 0), 2.3, height=0.25)
    return sc


def botiquin():
    sc = setup()
    az, bl = mat("botiq37", (90, 200, 220), 0.35), mat("botiq37b", (250, 250, 252), 0.35)
    _caja(1.05, 0.62, 0.42, 0.20, bl, (0, 0, 0.62), name="cuerpo")
    _caja(1.08, 0.10, 0.45, 0.09, az, (0, 0, 1.16), name="borde")
    _caja(1.08, 0.10, 0.45, 0.09, az, (0, 0, 0.10), name="base")
    for s in (-1, 1):
        sphere((s * 0.62, -0.46, 1.16), (0.12, 0.05, 0.14), mat("broche37", (255, 205, 60), 0.25), seg=32)
    for a in range(129):                                    # manija
        t = math.pi * a / 128
        sphere((0.42 * math.cos(t), 0.0, 1.24 + 0.34 * math.sin(t)), (0.075, 0.075, 0.075), az, seg=20)
    _curita("roja", 0, 0.62, -0.47, 0.62, 45)
    _curita("amarilla", 0, 0.62, -0.53, 0.62, -45)
    cam(sc, (0, 0, 0.75), 3.0, height=0.9)
    return sc


OBJS = {"curita37_" + c: (lambda c=c: curita(c)) for c in COL}
OBJS["botiquin37"] = botiquin

if __name__ == "__main__":
    for name, fn in OBJS.items():
        if M.ONLY and name not in M.ONLY:
            continue
        p = os.path.join(M.OUT, name + ".png")
        if os.path.exists(p):
            continue
        sc = fn()
        fit(sc, 0.02)
        M.render(sc, p)
        print("OK", name, flush=True)
