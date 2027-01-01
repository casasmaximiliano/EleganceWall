"""Cofre de la recopilación del domingo 3/1: madera con herrajes dorados y tres candados (helado, tobogán, estrella).
cofre38_0 (tres cerrados) · cofre38_1 · cofre38_2 (uno y dos candados ya abiertos, caídos y con luz) · cofre38_3 (abierto, con la
corona adentro) · corona38 (corona de oro suelta). Uso: python3 objetos38.py CARPETA [objeto ...]"""
import math
import os

import bpy

import modelos as M
from modelos import mat, sphere
from objetos import cam, setup
from objetos4 import fit
from objetos36 import _malla
from objetos37 import _caja, _forma

ORO = (255, 196, 48)


def _tubo(pts, r, m, seg=18):
    for p in pts:
        sphere(p, (r, r, r), m, seg=seg)


def _tapa(m, hx, r, y0, z0, giro=0.0, grosor=0.0, name="tapa"):
    """Medio cilindro (tapa) de largo 2·hx; giro: grados que se abre hacia atrás alrededor de la bisagra."""
    vs, fs, n = [], [], 48
    g, by, bz = math.radians(giro), y0 + r, z0
    R = r + grosor
    perf = [(y0 - R * math.cos(math.pi * k / n), z0 + R * 0.82 * math.sin(math.pi * k / n)) for k in range(n + 1)]
    perf += [(y0 + R * (1 - 2 * k / 12), z0) for k in range(1, 12)]
    P = len(perf)
    xs = [-hx, -hx + 0.03] + [-hx + 0.03 + (2 * hx - 0.06) * k / 24 for k in range(1, 24)] + [hx - 0.03, hx]
    for i, x in enumerate(xs):
        s = 0.96 if i in (0, len(xs) - 1) else 1.0
        for y, z in perf:
            y, z = y0 + (y - y0) * s, z0 + (z - z0) * s
            dy, dz = y - by, z - bz
            vs.append((x, by + dy * math.cos(g) + dz * math.sin(g), bz - dy * math.sin(g) + dz * math.cos(g)))
    for i in range(len(xs) - 1):
        for j in range(P):
            k = (j + 1) % P
            fs.append((i * P + j, i * P + k, (i + 1) * P + k, (i + 1) * P + j))
    for i in (0, len(xs) - 1):
        fs.append(tuple(i * P + j for j in range(P)))
    return _malla(vs, fs, m, name, 0)


def _candado(x, z, y, icono, abierto):
    col = dict(helado=(255, 120, 180), tobogan=(60, 150, 245), estrella=(150, 95, 225))[icono]
    c = mat("cand38" + icono, col, 0.3)
    gris, bl = mat("arco38", (205, 212, 225), 0.2), mat("bl38", (255, 255, 255), 0.45)
    dz = -0.10 if abierto else 0.0
    _caja(0.25, 0.23, 0.10, 0.10, c, (x, y, z + dz), name="cuerpo" + icono)
    zc, giro = z + dz + 0.20, 0.55 if abierto else 0.0       # abierto: el arco sube y se corre al costado
    _tubo([(x + 0.15 * math.cos(math.pi * k / 40) + giro * 0.28, y, zc + 0.04 + giro * 0.14 + 0.19 * math.sin(math.pi * k / 40)) for k in range(41)], 0.042, gris)
    if abierto:
        _tubo([(x - 0.15 + giro * 0.28 + 0.30, y, zc + 0.12 - 0.02 * k) for k in range(8)], 0.042, gris)
    Y, zz = y - 0.13, z + dz
    if icono == "estrella":
        _forma("estrella", x, zz, 0.15, Y, mat("est38", (255, 225, 80), 0.4))
    elif icono == "helado":
        cono = mat("cono38", (232, 164, 84), 0.6)
        for k in range(14):
            sphere((x, Y, zz - 0.15 + 0.011 * k), (0.012 + 0.0062 * k, 0.03, 0.02), cono, seg=20)
        sphere((x, Y - 0.01, zz + 0.065), (0.105, 0.045, 0.095), bl, seg=32)
        sphere((x, Y - 0.02, zz + 0.155), (0.03, 0.03, 0.03), mat("cer38", (235, 50, 60), 0.3), seg=20)
    else:
        am = mat("tob38", (255, 205, 50), 0.35)
        _tubo([(x - 0.05 + 0.20 * t, Y - 0.01, zz + 0.12 - 0.23 * (3 * t * t - 2 * t ** 3)) for t in [k / 40 for k in range(41)]], 0.046, am)
        _tubo([(x + 0.14 + 0.002 * k, Y - 0.01, zz - 0.11) for k in range(20)], 0.046, am)
        for xe in (-0.16, -0.06):                            # escalerita
            _tubo([(x + xe, Y, zz + 0.16 - 0.008 * k) for k in range(40)], 0.018, bl)
        for ze in (0.10, 0.03, -0.04, -0.11):
            _tubo([(x - 0.16 + 0.01 * k, Y, zz + ze) for k in range(11)], 0.015, bl)


def _corona(z=0.0, k=1.0, y=0.0):
    oro = mat("coro38", ORO, 0.18)
    oro.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.55
    n, r = 240, 0.52 * k
    filas = []
    for rr, bajo in ((r, 0), (r - 0.06 * k, 1)):
        filas.append([(rr, 0.0)] * n if not bajo else [(rr, 0.0)] * n)
    vs, fs = [], []
    alto = lambda a: (0.34 + 0.32 * (abs(((a * 5 / (2 * math.pi)) % 1) * 2 - 1)) ** 1.1) * k  # noqa: E731  cinco puntas
    capas = [(r, 0.0), (r, 1.0), (r - 0.03 * k, 1.03), (r - 0.06 * k, 1.0), (r - 0.06 * k, 0.0)]
    for rr, h in capas:
        for j in range(n):
            a = 2 * math.pi * j / n
            q = rr * (1 + 0.10 * (alto(a) * h / (0.66 * k)) if h else 1)
            vs.append((q * math.sin(a), y - q * math.cos(a), z + alto(a) * h))
    for f in range(len(capas)):
        g = (f + 1) % len(capas)
        fs += [(f * n + j, f * n + (j + 1) % n, g * n + (j + 1) % n, g * n + j) for j in range(n)]
    _malla(vs, fs, oro, "corona", 0)
    for zz in (0.03, 0.20):
        _tubo([(r * 1.03 * math.sin(a), y - r * 1.03 * math.cos(a), z + zz * k) for a in [2 * math.pi * j / 160 for j in range(160)]], 0.035 * k, oro, 14)
    gem = [(235, 50, 80), (60, 150, 245), (70, 200, 110), (170, 90, 230), (255, 130, 60)]
    for j in range(10):
        a = 2 * math.pi * j / 10
        sphere((r * 1.06 * math.sin(a), y - r * 1.06 * math.cos(a), z + 0.115 * k), (0.052 * k,) * 3, mat("gema38%d" % (j % 5), gem[j % 5], 0.1), seg=24)
    for j in range(5):
        a = 2 * math.pi * j / 5
        sphere((r * 1.10 * math.sin(a), y - r * 1.10 * math.cos(a), z + 0.68 * k), (0.072 * k,) * 3, mat("perla38", (255, 250, 240), 0.15), seg=24)


def cofre(n):
    sc = setup()
    abierto = n == 3
    ma, mo = mat("mad38", (176, 104, 52), 0.6), mat("mad38b", (140, 78, 38), 0.65)
    oro = mat("oro38", ORO, 0.25)
    _caja(1.10, 0.52, 0.66, 0.10, ma, (0, 0, 0.56), name="caja")
    for z in (0.34, 0.60, 0.86):                             # rayas entre tablas
        _caja(1.085, 0.014, 0.668, 0.013, mo, (0, 0, z), name="raya")
    _caja(1.14, 0.075, 0.70, 0.07, oro, (0, 0, 0.11), name="base")
    _caja(1.14, 0.075, 0.70, 0.07, oro, (0, 0, 1.05), name="borde")
    for s in (-1, 1):
        _caja(0.085, 0.52, 0.70, 0.05, oro, (s * 0.98, 0, 0.57), name="fleje")
        for z in (0.34, 0.60, 0.86):
            sphere((s * 0.98, -0.71, z), (0.04, 0.03, 0.04), mat("rem38", (255, 226, 120), 0.2), seg=20)
    g = 62 if abierto else 0
    _tapa(ma, 1.08, 0.64, 0.0, 1.12, g)
    for x in (-0.98, 0.98):
        o = _tapa(oro, 0.085, 0.64, 0.0, 1.085 if abierto else 1.12, g, 0.045, "flejetapa")
        o.location.x += x
    if abierto:
        luz = mat("luz38", (255, 236, 150), 0.6)
        luz.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1.0, 0.82, 0.35, 1)
        luz.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0.5
        _caja(0.98, 0.03, 0.56, 0.03, luz, (0, 0, 1.13), name="luz")
        _corona(1.14, 1.15, -0.12)
    else:
        for i, (x, ic) in enumerate(((-0.58, "helado"), (0.0, "tobogan"), (0.58, "estrella"))):
            _candado(x, 0.74, -0.84, ic, i < n)
    cam(sc, (0, 0, 1.0), 3.4, height=1.0)
    return sc


def corona():
    sc = setup()
    _corona()
    cam(sc, (0, 0, 0.35), 1.6, height=0.5)
    return sc


OBJS = {f"cofre38_{n}": (lambda n=n: cofre(n)) for n in range(4)}
OBJS["corona38"] = corona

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
