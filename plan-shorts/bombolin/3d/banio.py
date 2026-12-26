"""El baño nuevo (26/12): misma casa que el cuarto y la cocina. Bañera con patas, espuma y cortina bajo una ventana con jardín
de verdad; lavatorio bajo, a la altura de Bombolín, con espejo; inodoro chico; estantes, toallas y juguetes de agua."""
import math
import random

import escenarios as S
import piezas as Z
from escenarios import mat, slab, tiles, torus
from piezas import BLANCO, caja, curva, tela, torno
from valle import cone, cyl, rod, sph

LAV = (-5.2, 8.0)      # lavatorio (mueble de 1,02 de alto)
BAN = (4.5, 6.35)      # bañera, a lo ancho
VEN = (2.95, 6.05, 2.75, 5.05)  # ventana x0, x1, z0, z1
CROMO = lambda: mat("cromo", (226, 234, 244), 0.12)  # noqa: E731
LOZA = lambda: mat("loza", (255, 255, 255), 0.14)  # noqa: E731


def patito(x, y, z, s=1.0, giro=0.0):
    A = mat("pato", (255, 210, 50), 0.3)
    c, q = math.cos(giro), math.sin(giro)
    P = lambda a, b, h: (x + (a * c - b * q) * s, y + (a * q + b * c) * s, z + h * s)  # noqa: E731
    sph(P(0, 0, 0.17), (0.27 * s, 0.21 * s, 0.17 * s), A, seg=40)
    o = sph(P(0.22, 0, 0.26), (0.12 * s, 0.09 * s, 0.08 * s), A, seg=28)
    o.rotation_euler = (0, -0.6, giro)
    sph(P(-0.14, 0, 0.44), (0.16 * s,) * 3, A, seg=40)
    sph(P(-0.31, 0, 0.42), (0.09 * s, 0.075 * s, 0.035 * s), mat("pico", (255, 132, 44), 0.35), seg=24)
    for l_ in (-1, 1):
        sph(P(-0.235, l_ * 0.085, 0.49), (0.028 * s,) * 3, mat("ojop", (40, 34, 40), 0.15), seg=16)
        o = sph(P(0.03, l_ * 0.2, 0.2), (0.14 * s, 0.05 * s, 0.09 * s), mat("alap", (255, 190, 36), 0.35), seg=28)
        o.rotation_euler = (0, -0.3, giro)


def barquito(x, y, z, s=1.0, giro=0.3):
    torno((x, y, z), [(0.12 * s, 0), (0.3 * s, 0.06 * s), (0.36 * s, 0.2 * s), (0.33 * s, 0.21 * s), (0.27 * s, 0.1 * s), (0.02, 0.09 * s)], mat("barco", (74, 146, 245), 0.3), esc=(1.25, 0.62), rot=giro)
    rod((x, y, z + 0.1 * s), (x, y, z + 0.8 * s), 0.02 * s, mat("mastil", BLANCO, 0.5), v=12)
    c, q = math.cos(giro), math.sin(giro)
    for (a, b, col) in ((0.04, 0.34, (244, 78, 88)), (-0.04, -0.24, (255, 210, 70))):
        Z.malla([(x + a * s * c, y + a * s * q, z + 0.24 * s), (x + b * s * c, y + b * s * q, z + 0.26 * s), (x + a * s * c, y + a * s * q, z + 0.76 * s)],
                [(0, 1, 2)], mat(f"vela{col}", col, 0.7), 0.02, False)


def banera():
    x, y = BAN
    P = [(0.62, 0.17), (0.8, 0.2), (0.92, 0.42), (0.98, 0.8), (1.03, 1.02), (1.07, 1.06), (1.06, 1.12), (1.0, 1.14), (0.95, 1.1), (0.91, 0.98)]
    torno((x, y, 0), P + [(0.02, 0.95)], mat("lozab", (250, 251, 255), 0.18, emis=0.10), esc=(2.15, 1.05), n=96)
    torno((x, y, 0), [(0.985, 0.72), (1.005, 0.74), (1.02, 0.86), (1.0, 0.88)], mat("banfr", (255, 140, 178), 0.3), esc=(2.15, 1.05), n=96)
    for a in (-1.45, 1.45):
        for b in (-0.62, 0.62):
            # patas blancas torneadas con una bolita rosa (doradas y apiladas parecían otra cosa)
            torno((x + a, y + b, 0), [(0.02, 0), (0.15, 0.01), (0.16, 0.05), (0.09, 0.12), (0.07, 0.2), (0.13, 0.36), (0.02, 0.4)], mat("lozab", (250, 251, 255), 0.18, emis=0.10), n=40)
            sph((x + a, y + b * 1.16, 0.2), (0.085,) * 3, mat("banfr", (255, 140, 178), 0.3), seg=28)
    torno((x, y, 1.0), [(0.93, 0.0), (0.02, 0.012)], mat("aguab", (120, 206, 246), 0.05), esc=(2.15, 1.05), n=96)
    r = random.Random(8)
    for _ in range(74):  # espuma en montoncitos
        a, d = r.uniform(0, 6.283), math.sqrt(r.uniform(0.05, 0.86))
        if d < 0.55 and r.random() < 0.6:
            continue
        q = r.uniform(0.11, 0.25)
        sph((x + 1.92 * d * math.cos(a), y + 0.9 * d * math.sin(a), 1.02 + 0.3 * q), (q, q, q * 0.85), mat("espuma", (250, 253, 255), 0.35, emis=0.06), seg=28)
    patito(x - 0.9, y - 0.35, 1.0, 0.95, 0.5), patito(x + 0.55, y - 0.2, 1.02, 0.72, -0.5)
    # grifería de latón al costado, regadera arriba y caño
    X = x + 2.1
    curva([(X + 0.42, y, 0), (X + 0.42, y, 1.2), (X + 0.3, y, 1.62), (X - 0.12, y, 1.62), (X - 0.2, y, 1.42)], 0.055, CROMO())
    for s, c in ((-1, (244, 84, 92)), (1, (74, 146, 245))):
        rod((X + 0.42, y, 1.28), (X + 0.42, y + s * 0.3, 1.28), 0.04, CROMO(), v=14)
        sph((X + 0.42, y + s * 0.34, 1.28), (0.1,) * 3, mat(f"llave{s}", c, 0.25), seg=28)
    curva([(X + 0.42, y + 0.1, 1.2), (X + 0.42, y + 0.1, 4.6), (X + 0.2, y + 0.1, 5.0), (X - 0.5, y + 0.1, 5.0)], 0.045, CROMO())
    cone((X - 0.55, y + 0.1, 4.86), 0.34, 0.08, 0.24, CROMO(), v=40)
    # barral y cortina corrida a un costado
    curva([(x - 2.5, 8.75, 5.35), (x - 2.5, y - 1.3, 5.35), (x + 2.75, y - 1.3, 5.35), (x + 2.75, 8.75, 5.35)], 0.05, mat("laton", (244, 194, 84), 0.25))
    C = tiles("cortb", (255, 255, 255), (255, 214, 228), (255, 236, 242), 0.42, rough=0.8)
    tela((x - 2.45, y - 1.3), (x - 1.75, y - 1.3), 0.35, 5.25, C, 0.11, 4)
    for k in range(6):
        torus((x - 2.4 + k * 0.12, y - 1.3, 5.33), 0.09, 0.016, mat("laton", (244, 194, 84), 0.25), rot=(0, math.pi / 2, 0))


def lavatorio():
    x, y = LAV
    caja((x, y + 0.05, 0.5), (1.55, 0.62, 0.44), mat("mueb", (110, 196, 240), 0.4), 0.09)
    caja((x, y + 0.05, 0.05), (1.45, 0.5, 0.05), mat("zoc", (70, 140, 200), 0.6), 0.02)
    for s in (-1, 1):
        caja((x + s * 0.77, y - 0.58, 0.5), (0.68, 0.04, 0.34), mat("puertm", BLANCO, 0.4), 0.09)
        sph((x + s * 0.2, y - 0.67, 0.62), (0.075,) * 3, mat(f"tir{s}", [(255, 206, 64), (244, 84, 110)][s > 0], 0.25), seg=28)
    caja((x, y, 0.99), (1.66, 0.74, 0.06), mat("mesab", (255, 188, 96), 0.35), 0.05)
    torno((x, y - 0.02, 1.02), [(0.4, 0.0), (0.6, 0.06), (0.68, 0.2), (0.7, 0.25), (0.65, 0.26), (0.58, 0.14), (0.02, 0.1)], LOZA(), esc=(1.15, 0.82))
    torno((x, y - 0.02, 1.02), [(0.56, 0.135), (0.02, 0.14)], mat("aguab", (120, 206, 246), 0.05), esc=(1.15, 0.82))
    curva([(x, y + 0.6, 1.0), (x, y + 0.6, 1.5), (x, y + 0.45, 1.68), (x, y + 0.2, 1.64), (x, y + 0.16, 1.5)], 0.055, CROMO())
    for s, c in ((-1, (244, 84, 92)), (1, (74, 146, 245))):
        cyl((x + s * 0.34, y + 0.58, 1.12), 0.05, 0.2, CROMO(), v=18)
        sph((x + s * 0.34, y + 0.58, 1.25), (0.1, 0.1, 0.08), mat(f"llave{s}", c, 0.25), seg=28)
    # vaso con cepillos, pasta y jabón
    vx = x - 1.18
    torno((vx, y + 0.1, 1.05), [(0.12, 0), (0.15, 0.34), (0.125, 0.34), (0.1, 0.05)], mat("vaso", (112, 214, 168), 0.25))
    for k, c in enumerate([(244, 84, 130), (74, 146, 245), (255, 170, 50)]):
        a = -0.16 + 0.15 * k
        rod((vx + a * 0.3, y + 0.1, 1.1), (vx + a, y + 0.06, 1.62), 0.024, mat(f"cep{k}", c, 0.3), v=12)
        caja((vx + a * 1.12, y + 0.02, 1.66), (0.035, 0.05, 0.07), mat("cerda", (255, 255, 255), 0.7), 0.015)
    torno((x + 1.12, y + 0.12, 1.05), [(0.16, 0), (0.18, 0.05), (0.18, 0.34), (0.1, 0.44), (0.06, 0.46), (0.06, 0.54)], mat("jabon", (255, 150, 196), 0.18))
    curva([(x + 1.12, y + 0.12, 1.56), (x + 1.12, y + 0.12, 1.7), (x + 1.12, y - 0.06, 1.7)], 0.028, mat("tapaj", BLANCO, 0.3))
    # espejo redondo con marco de burbujas y luz
    ex, ez = x, 3.45
    S.disc((ex, 8.72, ez), 1.12, mat("espejo", (196, 230, 252), 0.04, emis=0.28), 0.05)
    torus((ex, 8.68, ez), 1.16, 0.13, mat("marcoe", (255, 152, 186), 0.3), rot=(math.pi / 2, 0, 0))
    for k in range(16):
        a = k * math.pi / 8
        sph((ex + 1.16 * math.cos(a), 8.58, ez + 1.16 * math.sin(a)), (0.1 if k % 2 else 0.14,) * 3, mat(f"burm{k % 2}", [(255, 255, 255), (255, 196, 218)][k % 2], 0.2), seg=28)
    for (a, b, L) in [(-0.35, 0.36, 0.44), (0.02, 0.55, 0.22)]:
        o = sph((ex + a, 8.66, ez + b), (L, 0.01, 0.06), mat("bril", (255, 255, 255), 0.3, emis=0.6), seg=24)
        o.rotation_euler = (0, math.radians(40), 0)
    for s in (-1, 1):
        cyl((ex + s * 1.72, 8.6, 3.5), 0.05, 0.3, mat("laton", (244, 194, 84), 0.25), v=16)
        sph((ex + s * 1.72, 8.45, 3.78), (0.2,) * 3, mat("lamb", (255, 244, 206), 0.3, emis=1.2), seg=36)
    # banquito para los más chicos
    for k, c in enumerate([(255, 206, 64)]):
        caja((x - 1.0, 6.45, 0.36), (0.55, 0.36, 0.06), mat("banq", c, 0.35), 0.05)
        for a in (-0.42, 0.42):
            for b in (-0.24, 0.24):
                rod((x - 1.0 + a, 6.45 + b, 0.34), (x - 1.0 + a * 1.15, 6.45 + b * 1.2, 0.0), 0.05, mat("banq", c, 0.35), v=16)
    for s in (-1, 1):  # huellitas del banquito
        sph((x - 1.0 + s * 0.2, 6.45, 0.42), (0.1, 0.15, 0.012), mat("huella", (255, 246, 206), 0.6), seg=20)


def inodoro():
    x, y = -10.05, 4.0
    caja((x - 0.42, y, 1.1), (0.26, 0.66, 0.42), LOZA(), 0.14)
    caja((x - 0.42, y, 1.55), (0.3, 0.72, 0.05), mat("tapai", (110, 196, 240), 0.3), 0.04)
    sph((x - 0.42, y, 1.62), (0.11, 0.11, 0.05), CROMO(), seg=24)
    torno((x + 0.3, y, 0), [(0.36, 0), (0.3, 0.1), (0.3, 0.34), (0.5, 0.6), (0.56, 0.72), (0.5, 0.74)], LOZA(), esc=(1.1, 0.88))
    torno((x + 0.3, y, 0.74), [(0.56, 0.0), (0.58, 0.05), (0.54, 0.1), (0.02, 0.13)], mat("tapai", (110, 196, 240), 0.3), esc=(1.1, 0.9))
    rod((-10.78, y - 1.25, 1.35), (-10.35, y - 1.25, 1.35), 0.035, CROMO(), v=12)
    cyl((-10.45, y - 1.25, 1.35), 0.2, 0.34, mat("papel", (255, 255, 255), 0.9), rot=(0, math.pi / 2, 0), v=36)
    caja((-10.45, y - 1.45, 1.12), (0.16, 0.012, 0.24), mat("papel", (255, 255, 255), 0.9), 0.005)


def pared_centro():
    """Estante con frascos y toallas enrolladas entre el lavatorio y la bañera."""
    x = -0.6
    for z in (2.75, 3.95):
        caja((x, 8.55, z), (1.35, 0.34, 0.06), mat("estb", BLANCO, 0.35), 0.05)
        for s in (-1, 1):
            curva([(x + s * 1.05, 8.78, z - 0.42), (x + s * 1.05, 8.6, z - 0.32), (x + s * 1.05, 8.4, z - 0.07)], 0.035, mat("laton", (244, 194, 84), 0.25), n=5)
    for k, (dx, c) in enumerate([(-0.95, (255, 140, 120)), (-0.5, (255, 214, 96)), (-0.05, (130, 205, 250))]):
        cyl((x + dx, 8.5, 3.03), 0.21, 0.6, mat(f"rollo{k}", c, 0.95), rot=(math.pi / 2, 0, 0), v=40)
        for r in (0.15, 0.09):
            torus((x + dx, 8.2, 3.03), r, 0.016, mat(f"rolloc{k}", tuple(int(v * 0.86) for v in c), 0.95), rot=(math.pi / 2, 0, 0))
    cyl((x - 0.72, 8.5, 3.38), 0.2, 0.6, mat("rollo3", (190, 150, 240), 0.95), rot=(math.pi / 2, 0, 0), v=40)
    torus((x - 0.72, 8.2, 3.38), 0.13, 0.016, mat("rolloc3", (160, 124, 212), 0.95), rot=(math.pi / 2, 0, 0))
    patito(x + 0.75, 8.45, 2.81, 0.95, 0.2)
    for k, (dx, h, c) in enumerate([(-1.0, 0.62, (255, 112, 160)), (-0.6, 0.46, (110, 196, 240)), (-0.18, 0.7, (126, 214, 130))]):
        torno((x + dx, 8.5, 4.01), [(0.15, 0), (0.17, 0.05), (0.17, h * 0.78), (0.07, h), (0.07, h + 0.05)], mat(f"fras{k}", c, 0.18))
        cyl((x + dx, 8.5, 4.01 + h + 0.1), 0.085, 0.13, mat("tapaj", BLANCO, 0.3), v=28)
        caja((x + dx, 8.335, 4.01 + h * 0.4), (0.1, 0.012, 0.11), mat("etiq", (255, 255, 255), 0.6), 0.01)
    S.potted_plant(x + 0.72, 8.5, 4.01, 0.42, pot=(255, 206, 90), leaf=(88, 196, 104), seed=4)


def bano_build():
    slab((0, 0, -0.1), (20, 20, 0.1), tiles("pisob", (255, 255, 255), (192, 232, 250), (168, 208, 230), 1.0, "floor", 0.18), 0.01)
    x0, x1, z0, z1 = VEN
    PA = mat("paredb", (196, 242, 220), 0.9)
    Z.pared_con_hueco(x0, x1, z0, z1, PA, mat("marcov", BLANCO, 0.35))
    AZ = tiles("azul", (150, 212, 246), (176, 226, 252), (246, 252, 255), 0.55, rough=0.15)
    slab((0, 8.78, 1.0), (20, 0.03, 1.0), AZ, 0.0)
    G = mat("guarda", (255, 214, 96), 0.35)
    rod((-20, 8.72, 2.06), (20, 8.72, 2.06), 0.09, G)
    for s in (-1, 1):
        caja((s * 11, -5.4, 8), (0.2, 14.4, 9), mat("paredb2", (180, 232, 208), 0.9), 0.0)
        slab((s * 10.78, -5.4, 1.0), (0.03, 14.4, 1.0), AZ, 0.0)
        rod((s * 10.72, -20, 2.06), (s * 10.72, 9, 2.06), 0.09, G)
    r = random.Random(31)  # burbujas en la pared
    for k in range(46):
        x, z = -10.6 + (k % 16) * 1.42 + r.uniform(-0.3, 0.3), 2.8 + (k // 16) * 1.35 + r.uniform(-0.3, 0.3)
        q = r.uniform(0.1, 0.26)
        if (abs(x - LAV[0]) < 2.4 and z < 5.2) or (abs(x + 0.6) < 1.9 and z < 5.3) or (x0 - 0.7 < x < x1 + 0.7 and z < 5.8) or 6.4 < x < 7.4:
            continue
        torus((x, 8.79, z), q, 0.026, mat("burp", (255, 255, 255), 0.4), rot=(math.pi / 2, 0, 0))
        S.disc((x - q * 0.35, 8.79, z + q * 0.35), q * 0.2, mat("burb", (255, 255, 255), 0.5), 0.02)
    import cocina as K
    K._jardin_verde((x0 + x1) / 2, alto=1.25)
    for s in (-1, 1):  # cortinitas de la ventana
        a = x0 - 0.32 if s < 0 else x1 + 0.32
        tela((a, 8.42), (a - s * 0.75, 8.42), 2.75, 5.3, mat("cortv", (255, 170, 120), 0.8), 0.06, 3)
    rod((x0 - 0.6, 8.42, 5.36), (x1 + 0.6, 8.42, 5.36), 0.05, mat("laton", (244, 194, 84), 0.25))
    banera(), lavatorio(), inodoro(), pared_centro()
    # alfombra de baño grande, con pompones
    torno((-0.6, 1.9, 0), [(1.0, 0.0), (1.02, 0.03), (0.98, 0.07), (0.02, 0.075)], mat("alfb", (255, 176, 206), 0.98), esc=(2.6, 1.55), n=96)
    torno((-0.6, 1.9, 0.04), [(0.82, 0.0), (0.82, 0.04), (0.76, 0.04), (0.76, 0.0)], mat("alfb2", (255, 255, 255), 0.98), esc=(2.6, 1.55), n=96)
    for k in range(34):
        a = 2 * math.pi * k / 34
        sph((-0.6 + 2.66 * math.cos(a), 1.9 + 1.6 * math.sin(a), 0.06), (0.09, 0.09, 0.07), mat("alfb2", (255, 255, 255), 0.98), seg=20)
    caja((3.6, 4.35, 0.03), (1.0, 0.55, 0.035), mat("alfc", (120, 200, 250), 0.98), 0.03)
    # canasto con ropa, a la derecha del fondo
    M = mat("mimbre", (238, 194, 132), 0.85)
    torno((9.2, 7.0, 0), [(0.62, 0), (0.7, 0.1), (0.78, 1.0), (0.7, 1.0), (0.6, 0.15)], M)
    for k in range(9):
        torus((9.2, 7.0, 0.1 + k * 0.11), 0.665 + 0.009 * k, 0.045, mat(f"mim{k % 2}", [(244, 204, 146), (222, 172, 108)][k % 2], 0.85))
    for (a, b, c, q) in [(-0.25, -0.1, (130, 200, 252), 0.4), (0.28, 0.05, (255, 150, 170), 0.36), (0.0, 0.25, (255, 224, 120), 0.36)]:
        sph((9.2 + a, 7.0 + b, 1.02), (q, q, 0.25), mat(f"ropa{c}", c, 0.95), seg=36)
    # pared derecha: toallero con tres toallas y perchero con bata
    rod((10.62, -0.9, 2.9), (10.62, 3.9, 2.9), 0.05, CROMO(), v=18)
    for k, c in enumerate([(255, 140, 120), (255, 214, 96), (170, 140, 240)]):
        y = 0.0 + k * 1.5
        caja((10.52, y, 2.15), (0.05, 0.56, 0.78), mat(f"toa{k}", c, 0.96), 0.05)
        caja((10.6, y, 2.93), (0.12, 0.56, 0.07), mat(f"toa{k}", c, 0.96), 0.06)
        for z in (1.55, 1.7):
            caja((10.46, y, z), (0.01, 0.56, 0.04), mat("toar", (255, 255, 255), 0.96), 0.01)
    # balanza y pelota
    caja((7.6, 0.2, 0.07), (0.5, 0.5, 0.07), mat("balan", (255, 150, 190), 0.3), 0.06)
    cyl((7.6, 0.42, 0.15), 0.2, 0.02, mat("balc", BLANCO, 0.3), v=36)
    sph((-8.0, 1.0, 0.36), (0.36,) * 3, mat("pelb", (110, 196, 240), 0.25), seg=48)
    torus((-8.0, 1.0, 0.36), 0.35, 0.035, mat("pelb2", (255, 224, 90), 0.3), rot=(0.6, 0.4, 0))
    torus((-8.0, 1.0, 0.36), 0.35, 0.035, mat("pelb3", (255, 255, 255), 0.3), rot=(2.0, 0.6, 0))
    barquito(3.0, 0.0, 0.0, 1.0)
    Z.puerta(-10.78, -0.6, 1, (255, 176, 96))
    S.potted_plant(-9.5, 7.2, 0, 1.0, pot=(255, 206, 90), leaf=(88, 196, 104), seed=9)
    S.hanging_plant(-8.6, 7.9, 12, 5.4, 0.9, pot=(255, 255, 255), leaf=(96, 200, 104), seed=1)
    # lámpara del techo
    rod((-0.6, 3.4, 12), (-0.6, 3.4, 6.6), 0.03, mat("laton", (244, 194, 84), 0.25), v=10)
    sph((-0.6, 3.4, 6.3), (0.5,) * 3, mat("globol", (255, 248, 224), 0.3, emis=0.9), seg=48)
    S.area_light((0, 2, 9), 900, 10, (1, 0.98, 0.95))
    S.area_light((0, 3, 15), 800, 12, (1, 0.98, 0.95))
    S.area_light((0, -6, 5), 420, 8, (0.95, 0.97, 1.0)).rotation_euler = (math.radians(70), 0, 0)


TEMA = dict(
    build=Z.armando(bano_build), sun="bath", near=0.1, far=40.0, armar_una_vez=True,
    vistas={
        "general": dict(loc=(0, -10, 2.2), target=(0, 6, 1.3), lens=32),
        "izq": dict(loc=(3.8, -8.2, 2.6), target=(-7.4, 4.0, 1.5), lens=32),
        "der": dict(loc=(-3.8, -7.4, 2.5), target=(6.6, 5.0, 1.5), lens=32),
        "detalle": dict(loc=(-3.0, 0.0, 2.2), target=(-5.4, 8.2, 1.75), lens=30),
        "banera": dict(loc=(2.6, -1.6, 2.7), target=(4.6, 6.6, 1.45), lens=30),
    },
    caminable=[[-10.3, -6], [10.3, -6], [10.3, 5.6], [7.4, 5.6], [7.4, 4.9], [1.7, 4.9], [1.7, 7.9], [-3.5, 7.9], [-3.5, 7.0],
               [-8.6, 7.0], [-8.6, 5.3], [-9.0, 2.8], [-10.3, 2.4]],
    obstaculos=[dict(rect=[BAN[0] - 2.35, BAN[1] - 1.2, BAN[0] + 2.85, BAN[1] + 1.2], nombre="bañera", alto=1.12),
                dict(rect=[-6.9, 7.3, -3.5, 8.8], nombre="lavatorio", alto=1.05), dict(rect=[-10.8, 3.1, -9.0, 4.9], nombre="inodoro", alto=0.9),
                dict(c=[-9.5, 7.2], r=0.9, nombre="maceta"), dict(c=[9.2, 7.0], r=0.85, nombre="canasto", alto=1.1),
                dict(rect=[-6.8, 6.05, -5.6, 6.85], nombre="banquito", alto=0.42), dict(c=[-8.0, 1.0], r=0.4, nombre="pelota", alto=0.7),
                dict(c=[3.0, 0.0], r=0.45, nombre="barquito", alto=0.9), dict(c=[7.6, 0.2], r=0.55, nombre="balanza", alto=0.15)],
    lugares={"centro": (0, 1.5), "frente": (0, -2.6), "lavabo": (-4.6, 6.4), "espejo": (-4.6, 6.4), "banquito": (-6.2, 5.6),
             "banera": (4.0, 4.4), "bañera": (4.0, 4.4), "bañera_centro": (1.0, 3.6), "inodoro": (-8.4, 4.0), "puerta": (-9.6, -0.6),
             "toallero": (9.2, 1.5), "toalla": (9.2, 1.5), "ventana": (0.6, 6.6), "estante": (-0.6, 7.4), "canasto": (8.6, 5.4),
             "alfombra": (-0.6, 1.9), "izquierda": (-4.5, 0.5), "derecha": (4.5, 0.5), "fondo": (-0.6, 6.9), "taburete": (3.0, -0.9),
             "detras_taburete": (3.0, 1.1), "sobre_banquito": (-6.2, 6.45), "dentro_banera": (4.3, 6.35)},
    lugares_z={"dentro_banera": 0.78, "sobre_banquito": 0.43},
)
