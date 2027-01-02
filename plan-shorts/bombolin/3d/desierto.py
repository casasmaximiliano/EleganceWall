"""El desierto de los Reyes (4 y 5/1): dunas suaves con ondas, una palmera grande, oasis con charco, carpas de colores y pirámides lejos.
Cuatro temas con la MISMA geometría y cámaras: desierto · noche_desierto (luna y estrella de los Reyes) · desierto_seco y
noche_desierto_seco (Camilo se tomó el charco: queda el fondo de arena húmeda). Sin cactus.
El piso es plano (z = 0) salvo la duna: z = 3·exp(-d²/(2·2,4²)) desde (-9, 13), igual que `relieve` del JSON (mundo.terreno)."""
import math
import random

import bpy
import numpy as np

import calidad as Q
import escenarios as S
import piezas as Z
import valle as V
from escenarios import mat
from piezas import malla, piedra
from playa import luz
from valle import cone, cyl, rod, sph

PALMERA = (-6.5, 4.5)
CHARCO, RADIO = (9.0, 8.0), 2.2
DUNA = dict(tipo="gauss", c=[-9.0, 13.0], sigma=2.4, alto=3.0)
CARPAS = [(-1.6, 15.2, 1.25, (236, 70, 92), (255, 244, 224)), (3.2, 16.6, 1.45, (54, 150, 226), (255, 214, 84)), (-16.5, 12.0, 1.2, (150, 92, 220), (255, 190, 90))]
PALMAS = [(6.5, 11.7, 1.15, 0.25, 2.6, 3), (9.5, 12.5, 1.45, 0.25, 1.4, 1), (12.2, 11.0, 1.2, 0.30, 0.4, 2), (13.5, 8.0, 0.95, 0.3, 0.1, 5), (-15.5, 3.0, 1.35, 0.3, 2.8, 4), (17.0, 2.0, 1.4, 0.3, 0.2, 6)]
ESTRELLA = (4.2, 48.0, 12.2)   # delante de las nubes (62): ninguna la tapa


def paso(a, b, t):
    t = np.clip((t - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def alto(x, y):
    """Altura de la arena (acepta arreglos de numpy)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    z = DUNA["alto"] * np.exp(-((x - DUNA["c"][0]) ** 2 + (y - DUNA["c"][1]) ** 2) / (2 * DUNA["sigma"] ** 2))
    # cordones de dunas del fondo: suben despacio hacia la cresta, que serpentea, y caen del otro lado
    for (c, h, an, f, fa) in [(27.0, 2.3, 4.6, 0.16, 0.4), (42.0, 3.9, 8.0, 0.10, 2.0), (62.0, 5.2, 12.0, 0.065, 4.1), (88.0, 6.4, 15.0, 0.05, 1.0)]:
        u = y - c - 0.10 * c * np.sin(x * f * 0.8 + fa) - 0.03 * c * np.sin(x * f * 2.1 + 2 * fa)
        k = 0.62 + 0.38 * np.sin(x * f + 2.2 * fa)
        z = z + h * k * np.where(u < 0, np.exp(-(u / an) ** 2), np.exp(-(u / (0.45 * an)) ** 2))
    for (cx, cy, sx, sy, h) in [(-25, 10, 5.0, 8.0, 3.2), (26, 9, 5.0, 8.0, 3.0), (20.5, 20, 5, 4, 1.8)]:
        z = z + h * np.exp(-((x - cx) / sx) ** 2 - ((y - cy) / sy) ** 2)
    d = np.hypot(x - CHARCO[0], y - CHARCO[1])
    return z - 0.38 * paso(RADIO + 0.25, RADIO - 0.9, d)


def _ejes(a0, a, b, b1, fino):
    """Coordenadas de la grilla: parejas entre a y b, y cada vez más separadas hacia afuera."""
    q, d = list(np.arange(a, b + 1e-6, fino)), fino
    while q[-1] < b1:
        d = min(d * 1.07, 1.6)
        q.append(q[-1] + d)
    d = fino
    while q[0] > a0:
        d = min(d * 1.07, 1.6)
        q.insert(0, q[0] - d)
    return np.array(q)


def _arena(nombre, a, b):
    m = mat(nombre, a, 0.95)
    nt = m.node_tree
    no, g, ra = nt.nodes.new("ShaderNodeTexNoise"), nt.nodes.new("ShaderNodeNewGeometry"), nt.nodes.new("ShaderNodeValToRGB")
    no.inputs["Scale"].default_value = 0.35
    nt.links.new(g.outputs["Position"], no.inputs["Vector"])
    for e, p, c in zip(ra.color_ramp.elements, (0.36, 0.64), (a, b)):
        e.position, e.color = p, (*[S.srgb2lin(v) for v in c], 1)
    nt.links.new(no.outputs["Fac"], ra.inputs["Fac"]), nt.links.new(ra.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    return m


def suelo():
    X, Y = _ejes(-120, -18, 18, 120, 0.16), _ejes(-14, -10, 21, 130, 0.16)
    gx, gy = np.meshgrid(X, Y)
    gz = alto(gx, gy)
    n, k = len(X), len(Y)
    vs = np.stack([gx, gy, gz], -1).reshape(-1, 3)
    i, j = np.meshgrid(np.arange(n - 1), np.arange(k - 1))
    a = (j * n + i).ravel()
    cerca = ((np.abs(gx[:-1, :-1]) < 25.5) & (gy[:-1, :-1] < 31.5)).ravel()
    F = np.stack([a, a + 1, a + n + 1, a + n], -1)
    malla(vs.tolist(), F[cerca].tolist(), _arena("arena", (240, 194, 122), (255, 222, 156)))
    malla(vs.tolist(), F[~cerca].tolist(), _arena("dunaf", (236, 190, 122), (250, 214, 152)))


def _redondel(r0, r1, z, m, onda=0.0, n=120, pasos=14):
    vs = []
    for k in range(pasos + 1):
        for i in range(n):
            a = 2 * math.pi * i / n
            r = r0 + (r1 * (1 + onda * (math.sin(3 * a + 1) + 0.6 * math.sin(5 * a))) - r0) * k / pasos
            x, y = CHARCO[0] + r * math.cos(a), CHARCO[1] + r * math.sin(a)
            vs.append((x, y, z(x, y) if callable(z) else z))
    fs = [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(pasos) for i in range(n)]
    return malla(vs, [f[::-1] for f in fs], m)


def oasis(seco):
    pegado = lambda h: (lambda x, y: float(alto(x, y)) + h)  # noqa: E731
    _redondel(0.01 if seco else 1.5, RADIO + 0.55, pegado(0.012), mat("arenam", (206, 156, 96), 0.7), 0.030)
    if seco:    # fondo de arena húmeda, más oscuro al medio, y dos gotitas que quedaron
        _redondel(0.01, 1.75, pegado(0.020), mat("arenam2", (182, 130, 78), 0.5), 0.045)
        _redondel(0.01, 1.05, pegado(0.028), mat("arenam3", (160, 112, 68), 0.35), 0.06)
        for (x, y, r) in [(0.25, -0.30, 0.16), (-0.35, 0.10, 0.10)]:
            sph((CHARCO[0] + x, CHARCO[1] + y, -0.345), (r, r * 0.7, 0.02), mat("mar_gota", (120, 214, 240), 0.1, emis=0.2), seg=28)
    else:
        _redondel(0.01, RADIO + 0.02, -0.075, mat("mar_o1", (122, 226, 232), 0.16, emis=0.20), 0.022)
        _redondel(0.01, RADIO - 0.42, -0.068, mat("mar_o2", (70, 198, 232), 0.12, emis=0.20), 0.030)
        _redondel(0.01, RADIO - 1.05, -0.061, mat("mar_o3", (46, 166, 222), 0.10, emis=0.18), 0.045)
        _redondel(RADIO - 0.05, RADIO + 0.05, -0.055, mat("espumam", (255, 255, 255), 0.7, emis=0.12), 0.022, pasos=1)
    r = random.Random(12)
    for k in range(15):    # plantas solo detrás: adelante y a los lados la orilla queda libre
        a = math.radians(38 + 104 * k / 14 + r.uniform(-3, 3))
        q = RADIO + r.uniform(0.75, 1.5)
        x, y = CHARCO[0] + q * math.cos(a), CHARCO[1] + q * math.sin(a)
        (V.helecho if k % 3 else V.hojota)(x, y, r.uniform(0.5, 0.85), k)
        if k % 2:
            for j in range(3):
                h = r.uniform(0.9, 1.5)
                u, v = x + r.uniform(-0.3, 0.3), y + r.uniform(-0.2, 0.3)
                rod((u, v, 0), (u + 0.08, v, h), 0.022, mat("junco", (96, 172, 84), 0.7), v=8)
                sph((u + 0.085, v, h), (0.055, 0.055, 0.17), mat("juncop", (150, 92, 52), 0.8), seg=16)


def carpa(x, y, s, c1, c2):
    """Carpa redonda de rayas: pared, techo con volados, banderín y la entrada abierta hacia adelante."""
    N, m = 16, 7
    P = [(1.50, 0.0), (1.42, 1.35), (1.66, 1.30), (1.05, 1.95), (0.50, 2.42), (0.02, 2.95)]
    z0 = float(alto(x, y)) - 0.03
    M = [mat("carpa%s" % (c,), c, 0.8) for c in (c1, c2)]
    for k in range(N):
        vs, fs = [], []
        for (r, h) in P:
            for j in range(m + 1):
                a = 2 * math.pi * (k + j / m) / N - math.pi / 2 - math.pi / N
                q = h - (0.16 * math.sin(math.pi * j / m) if r == 1.66 else 0)
                vs.append((x + s * r * math.cos(a), y + s * r * math.sin(a), z0 + s * q))
        for i in range(len(P) - 1):
            fs += [(i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j) for j in range(m)]
        malla(vs, fs, M[k % 2], 0.02)
    O = mat("carpad", (96, 48, 66), 0.9)
    ent = [(-0.46, 0.0), (0.46, 0.0), (0.40, 0.70), (0.0, 1.22), (-0.40, 0.70)]
    malla([(x + s * a, y - s * 1.53, z0 + s * b) for a, b in ent], [(0, 1, 2, 3, 4)], O, 0.01, False)
    G = mat("carpao", (255, 206, 72), 0.35)
    b = [(x + s * a, y - s * 1.56, z0 + s * b_) for a, b_ in [ent[0], ent[4], ent[3], ent[2], ent[1]]]
    for p, q in zip(b, b[1:]):
        rod(p, q, 0.045 * s, G, v=12)
    rod((x, y, z0 + 2.9 * s), (x, y, z0 + 3.5 * s), 0.03 * s, G, v=10)
    sph((x, y, z0 + 3.52 * s), (0.075 * s,) * 3, G, seg=20)
    malla([(x, y, z0 + 3.45 * s), (x + 0.55 * s, y, z0 + 3.30 * s), (x, y, z0 + 3.12 * s)], [(0, 1, 2)], M[0], 0.02, False)


def piramide(x, y, l, h):
    vs, fs = [], []
    A, n = 0.35, 11
    for k in range(n):      # escalones suaves
        for (q, z) in ((1 - k / n, k / n), (1 - k / n - 0.25 / n, (k + 1) / n)):
            b = len(vs)
            for i in range(4):
                a = A + math.pi / 4 + i * math.pi / 2
                vs.append((x + l * q * math.cos(a), y + l * q * math.sin(a), h * z))
            if b:
                fs += [(b - 4 + i, b - 4 + (i + 1) % 4, b + (i + 1) % 4, b + i) for i in range(4)]
    b = len(vs)
    vs.append((x, y, h))
    fs += [(b - 4 + i, b - 4 + (i + 1) % 4, b) for i in range(4)]
    malla(vs, fs, mat("piram", (240, 204, 156), 0.95), 0.0, False)


def armar(seco=False):
    suelo(), oasis(seco)
    V.palmera(PALMERA[0], PALMERA[1], 1.28, 0.16, 0.25, 11)
    for p in PALMAS:
        V.palmera(*p)
    for c in CARPAS:
        carpa(*c)
    for (x, y, r, sd) in [(5.4, 13.2, 0.8, 1), (14.6, 10.2, 0.95, 2), (15.5, 9.2, 0.55, 3), (-13.2, 7.4, 0.75, 4), (-12.4, 6.8, 0.42, 5), (13.4, 1.2, 0.6, 6), (1.0, 12.4, 0.4, 7), (-4.9, 17.8, 0.9, 8)]:
        piedra(x, y, r, (226, 176, 126), float(alto(x, y)), sd)
    for (x, y, l, h) in [(-26, 112, 13.0, 15.0), (-9, 118, 9.0, 10.5), (30, 116, 11.0, 13.0)]:
        piramide(x, y, l, h)


_nubes = Q.nubes
# calidad.py sortea las nubes con el nombre del tema: el seco tiene que usar las mismas, si no el cielo salta cuando se acaba el agua
Q.nubes = lambda tema, *a: _nubes(tema.replace("_seco", ""), *a)


def _vestir(noche):
    """La arena fina de calidad.py (ondas, granitos); sin conchitas, que son de playa. Va al final porque calidad solo la usa en «playa»."""
    Q.NOCHE[0] = noche
    bpy.context.view_layer.update()
    orig = Q.estampar
    Q.estampar = lambda e, x, y, z, s, c, *a, **k: orig(e, x[:1], y[:1], z[:1] - 9.0, s[:1], c[:1], *a, **k)
    try:
        Q.arena_fina("playa_desierto", TEMA, np.random.default_rng(39), noche)
    finally:
        Q.estampar = orig


def dia(seco=False):
    Z.armando(lambda: armar(seco))()
    S.clouds()
    Z.relleno(0.5, (1, 0.96, 0.9))
    sph((14, 40, 14), (2.2,) * 3, mat("sunball", (255, 225, 90), 0.5, emis=3))
    _vestir(False)


def estrella_reyes():
    """La estrella grande que siguen los Reyes: cinco puntas gorditas, rayos finos y resplandor."""
    x, y, z = ESTRELLA
    R_, n, vs = 2.5, 100, [(x, y - 0.9, z)]
    for i in range(n):
        t = 2 * math.pi * i / n
        f = abs(((t * 5 / (2 * math.pi)) % 1) * 2 - 1)
        r = R_ * (0.50 + 0.50 * f ** 1.25)
        vs.append((x + r * math.sin(t), y, z + r * math.cos(t)))
    o = [malla(vs, [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], mat("luz_estrella", (255, 232, 120), 0.4, emis=2.2))]
    E = mat("luz_rayo", (255, 246, 196), 0.4, emis=1.8)
    for k in range(10):
        t = 2 * math.pi * (k + 0.5) / 10
        a, b = R_ * (0.82 if k % 2 else 0.82), R_ * (1.45 if k % 2 else 1.25)
        p = [(x + a * math.sin(t) + w * math.cos(t), y + 0.1, z + a * math.cos(t) - w * math.sin(t)) for w in (-0.09, 0.09)] + [(x + b * math.sin(t), y + 0.1, z + b * math.cos(t))]
        o.append(malla(p, [(0, 1, 2)], E, 0.0, False))
    for q in o:
        q.visible_shadow = False
    from mathutils import Vector
    Q.halo(Vector((x, y + 0.5, z)), R_ * 3.6, (255, 214, 130), 0.60, 3.0), Q.halo(Vector((x, y + 0.4, z)), R_ * 1.7, (255, 240, 190), 0.55, 1.6)


FAROLES = [(-3.6, 12.2), (1.0, 13.6), (5.6, 13.9), (6.0, 9.6)]


def noche(seco=False):
    Z.armando(lambda: armar(seco))()
    for (x, y) in FAROLES:
        cyl((x, y, 0.5), 0.05, 1.0, mat("poste", (150, 100, 66), 0.7), v=12)
        sph((x, y, 1.18), (0.22, 0.22, 0.28), mat("luzfarol", (255, 208, 120), 0.4, emis=1.3), seg=28)
        for z in (0.90, 1.46):
            cyl((x, y, z), 0.11, 0.05, mat("tapaf", (130, 74, 56), 0.6), v=18)
    S.clouds()
    Z.anochecer()
    for m in bpy.data.materials:   # arena de noche: azul lavanda, no gris
        if m.name.startswith(("arena", "duna", "piram")):
            k = (0.74, 0.90, 1.55)
            for n in m.node_tree.nodes:
                if n.type == "VALTORGB":
                    for e in n.color_ramp.elements:
                        e.color = [e.color[i] * k[i] for i in range(3)] + [1]
            b = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
            b.default_value = [b.default_value[i] * k[i] for i in range(3)] + [1]
    Z.luna((-10.5, 50, 12.6), 0.62)
    estrella_reyes()
    for (x, y) in FAROLES:
        luz((x, y - 0.3, 1.5), 45)
    for (x, y, z, e) in [(0, -5.0, 5.0, 130), (9, 3.0, 4.0, 70), (-9, 6.0, 5.0, 80)]:
        luz((x, y, z), e, 0.6)
    _vestir(True)


TEMA = dict(
    build=dia, sun="meadow", near=0.1, far=120.0, armar_una_vez=True,
    vistas={
        "general": dict(loc=(0, -10, 2.6), target=(0, 6, 1.4), lens=31),
        "izq": dict(loc=(3.4, -6.8, 2.4), target=(-6.6, 6.4, 1.4), lens=31),
        "der": dict(loc=(-3.2, -6.8, 2.4), target=(7.4, 6.4, 1.2), lens=31),
        "oasis": dict(loc=(6.4, -2.8, 2.5), target=(9.0, 8.0, 0.75), lens=30),
        "duna": dict(loc=(-13.2, -0.5, 2.3), target=(-9.0, 12.5, 1.9), lens=30),
    },
    caminable=[[-12.5, -6], [12.5, -6], [12.8, 10.6], [5.0, 12.0], [-4, 12.6], [-6.5, 15.5], [-12.5, 15.5]],
    relieve=[DUNA],
    obstaculos=[dict(c=list(CHARCO), r=RADIO, nombre="charco", alto=0.1), dict(c=list(PALMERA), r=0.55, nombre="palmera"),
                dict(c=[6.5, 11.7], r=0.45, nombre="palmera"), dict(c=[12.2, 11.0], r=0.45, nombre="palmera"), dict(c=[-12.8, 7.1], r=0.9, nombre="roca", alto=0.7)],
    lugares={"centro": (0, 1.0), "frente": (0, -2.4), "izquierda": (-4.5, 0.6), "derecha": (4.0, 0.4), "fondo": (0.6, 8.2), "palmera": (-5.0, 3.4), "orilla": (9.0, 4.8), "orilla_izq": (5.9, 7.2),
             "orilla_der": (12.1, 7.0), "duna_base": (-9.0, 7.0), "duna_media": (-9.0, 10.0), "duna_cima": (-9.0, 13.0), "carpas": (-0.6, 11.4)},
)
TEMA_SECO = dict(TEMA, build=lambda: dia(True))
TEMA_NOCHE = dict(TEMA, build=noche, sun="night", obstaculos=TEMA["obstaculos"] + [dict(c=list(f), r=0.25, nombre="farol") for f in FAROLES],
                  vistas=dict(TEMA["vistas"], cielo=dict(loc=(0.0, -9.0, 1.0), target=(2.4, 40.0, 7.2), lens=40)))
TEMA_NOCHE_SECO = dict(TEMA_NOCHE, build=lambda: noche(True))


def registrar(T):
    T["desierto"], T["desierto_seco"], T["noche_desierto"], T["noche_desierto_seco"] = TEMA, TEMA_SECO, TEMA_NOCHE, TEMA_NOCHE_SECO


if __name__ == "__main__":     # mismo uso que vistas.py, sin tener que registrarlo allí: python3 desierto.py CARPETA tema… [--vistas a,b] [--preview]
    import vistas
    registrar(vistas.TEMAS)
    vistas.main()
