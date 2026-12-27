"""Fuegos artificiales (26/12, para el short y el especial de Año Nuevo). Todo original: partículas en 3D con roce del aire, caída,
estela, chispas que titilan y resplandor; se suman como luz (nunca tapan) y alumbran el paisaje.

  f = Fuego("peonia", t0, x, y, r, col, sube=0.9)     # t0 = cuándo estalla; x, y del centro (0..1 del cuadro); r = radio (fracción del alto)
  capa = pintar([f, …], t, W, H)                       # RGB float (0..) para sumar al cielo
  luz, color = destello([f, …], t)                     # cuánto y de qué color alumbra al paisaje

Tipos: peonia, crisantemo (dorado que cae), palmera, anillo, corazon, estrella, doble (dos colores), lluvia (lluvia dorada),
chispas (crepita), flor. Colores: rojo, dorado, verde, azul, violeta, rosa, blanco, naranja, celeste.
"""
import math

import cv2
import numpy as np

COL = dict(rojo=(255, 62, 60), dorado=(255, 196, 84), verde=(84, 255, 130), azul=(84, 140, 255), violeta=(190, 104, 255),
           rosa=(255, 120, 190), blanco=(255, 246, 226), naranja=(255, 146, 50), celeste=(90, 225, 255))
VIDA = dict(peonia=1.7, crisantemo=2.6, palmera=2.4, anillo=1.7, corazon=2.1, estrella=2.1, doble=1.9, lluvia=3.2, chispas=2.2, flor=1.9, pizza=2.3)
ROCE = dict(crisantemo=2.3, palmera=2.2, lluvia=2.1, corazon=3.6, estrella=3.6, pizza=3.6)
CAIDA = dict(crisantemo=0.32, palmera=0.62, lluvia=0.42, corazon=0.05, estrella=0.05, pizza=0.05, anillo=0.08)


def _esfera(n, rng):
    k = np.arange(n) + 0.5
    ph, th = np.arccos(1 - 2 * k / n), math.pi * (1 + 5 ** 0.5) * k + rng.uniform(0, 6.28)
    return np.stack([np.sin(ph) * np.cos(th), np.sin(ph) * np.sin(th), np.cos(ph)], 1)


class Fuego:
    def __init__(self, tipo, t0, x, y, r=0.22, col="dorado", col2=None, sube=0.9, desde=None, semilla=0):
        self.tipo, self.t0, self.x, self.y, self.r, self.sube = tipo, t0, x, y, r, sube
        self.c = np.array(COL.get(col, col), np.float32)
        self.c2 = np.array(COL.get(col2, col2) if col2 else self.c, np.float32)
        rng = np.random.default_rng(abs(int(1000 * t0) + 7 * semilla + int(997 * x)))
        self.x0 = x + rng.uniform(-0.03, 0.03) if desde is None else desde
        self.vida, self.k, self.g = VIDA[tipo], ROCE.get(tipo, 3.1), CAIDA.get(tipo, 0.14)
        esp = 1.0
        if tipo in ("peonia", "chispas"):
            v = _esfera(150, rng) * rng.uniform(0.86, 1.05, (150, 1))
        elif tipo in ("crisantemo", "lluvia"):
            v = _esfera(120, rng) * rng.uniform(0.7, 1.05, (120, 1))
        elif tipo == "palmera":
            a = np.arange(14) * 2 * math.pi / 14
            v = np.concatenate([np.stack([np.cos(a), np.full(14, -0.7), np.sin(a)], 1) * s for s in (1.0, 0.97, 0.94)])
            v += rng.normal(0, 0.025, v.shape)
        elif tipo == "anillo":
            a = np.arange(64) * 2 * math.pi / 64
            p = np.stack([np.cos(a), np.sin(a) * 0.42, np.sin(a) * 0.9], 1)
            v = np.concatenate([p, _esfera(50, rng) * 0.55])
        elif tipo == "corazon":
            a = np.arange(150) * 2 * math.pi / 150
            v = np.stack([16 * np.sin(a) ** 3, -(13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a)), 0 * a], 1) / 16.5
        elif tipo == "estrella":
            q = []
            for j in range(10):
                a0, a1 = math.pi / 2 + j * math.pi / 5, math.pi / 2 + (j + 1) * math.pi / 5
                r0, r1 = (1, 0.42) if j % 2 == 0 else (0.42, 1)
                for u in np.arange(0, 1, 1 / 15):
                    q.append((r0 * math.cos(a0) * (1 - u) + r1 * math.cos(a1) * u, -(r0 * math.sin(a0) * (1 - u) + r1 * math.sin(a1) * u), 0))
            v = np.array(q)
        elif tipo == "pizza":        # porción: dos lados, borde curvo doble y rodajas (short 104)
            q = []
            for u in np.linspace(0, 1, 34):
                q += [(-0.78 * u, 0.95 - 1.55 * u, 0), (0.78 * u, 0.95 - 1.55 * u, 0)]
            for u in np.linspace(-1, 1, 40):
                q += [(0.78 * u, -0.60 - 0.22 * (1 - u * u), 0), (0.86 * u, -0.76 - 0.22 * (1 - u * u), 0)]
            nb = len(q)
            for cx, cy in ((-0.28, -0.36), (0.3, -0.3), (0.0, 0.18)):
                q += [(cx + 0.13 * math.cos(b), cy + 0.13 * math.sin(b), 0) for b in np.arange(16) * math.pi / 8]
            v = np.array(q)
        elif tipo == "doble":
            v = np.concatenate([_esfera(120, rng), _esfera(60, rng) * 0.5])
        else:  # flor: pétalos
            a = np.arange(140) * 2 * math.pi / 140
            rr = 0.55 + 0.45 * np.abs(np.cos(2.5 * a))
            v = np.concatenate([np.stack([rr * np.cos(a), rr * np.sin(a), 0 * a], 1), _esfera(24, rng) * 0.3])
        self.v = v.astype(np.float32) * esp
        n = len(self.v)
        self.fase, self.dur = rng.uniform(0, 6.28, n), rng.uniform(0.82, 1.06, n)
        self.cp = np.repeat(self.c[None], n, 0)
        if tipo in ("doble", "anillo", "flor"):
            corte = dict(doble=120, anillo=64, flor=140)[tipo]
            self.cp[corte:] = self.c2
        if tipo == "pizza":
            self.cp[nb:] = np.array(COL["rojo"], np.float32)

    def activo(self, t):
        return self.t0 - self.sube <= t <= self.t0 + self.vida

    def pos(self, tau):
        """Dónde está cada chispa tau segundos después del estallido (unidades de radio)."""
        tau = max(0.0, tau)
        s = (1 - math.exp(-self.k * tau)) / (1 - math.exp(-self.k * self.vida))
        p = self.v[:, :2] * s
        return p + np.array([0, self.g * tau * tau * 0.5 + 0.02 * tau], np.float32)


ESTELA = dict(pizza=0.10, crisantemo=0.62, lluvia=0.85, palmera=0.7, corazon=0.10, estrella=0.10)


def pintar(fuegos, t, W, H, aspecto=None):
    """Capa de luz (float32 HxWx3, 0..~400) con todos los fuegos activos."""
    vivos = [f for f in fuegos if f.activo(t)]
    capa = np.zeros((H, W, 3), np.float32)
    if not vivos:
        return capa
    nuc = np.zeros((H, W, 3), np.uint8)
    esc = H / 1080.0
    SH = 4
    P = lambda a, b: (int(round(a * (1 << SH))), int(round(b * (1 << SH))))  # noqa: E731
    for f in vivos:
        tau = t - f.t0
        cx, cy, R = f.x * W, f.y * H, f.r * H
        yb = getattr(f, "y0", 0.98) * H   # desde qué altura sale (en los capítulos, la balsa sobre el mar)
        if tau < 0:  # la luz que sube, con su colita de chispas
            u = 1 + tau / f.sube
            for j in range(16):
                q = u - j * 0.022
                if q <= 0:
                    break
                e = 1 - (1 - q) ** 2.0
                x = (f.x0 + (f.x - f.x0) * e) * W + math.sin(q * 26 + f.t0) * 2.2 * esc * (j / 4)
                y = yb + (cy - yb) * e
                b = (1 - j / 16) ** 1.4
                cv2.circle(nuc, P(x, y), int((3.6 - 0.15 * j) * esc * (1 << SH)), [float(c * b) for c in (np.array([255, 226, 150]) if j else np.array([255, 250, 235]))], -1, cv2.LINE_AA, SH)
            continue
        u = tau / f.vida
        largo = ESTELA.get(f.tipo, 0.16)
        pasos = 9 if largo > 0.3 else 5
        ps = [f.pos(tau - largo * j / pasos) for j in range(pasos + 1)]
        br = np.clip(1.5 - (u / f.dur) ** 2.6 * 1.5, 0, 1)
        tit = 0.55 + 0.45 * np.sin(f.fase + t * (26 if f.tipo in ("chispas", "crisantemo", "lluvia") else 9))
        br = br * (tit if u > 0.45 or f.tipo == "chispas" else 1.0)
        blanco = max(0.0, 1 - tau / 0.22)
        for i in range(len(f.v)):
            if br[i] < 0.03:
                continue
            c = f.cp[i] + (255 - f.cp[i]) * blanco
            if f.tipo in ("corazon", "estrella", "flor", "anillo", "pizza"):
                g = 6.2
            elif f.tipo == "palmera":
                g = 6.6
            else:
                g = 4.6 + 1.0 * f.v[i, 2]
            for j in range(pasos - 1, -1, -1):
                if tau - largo * j / pasos <= 0:
                    continue
                b = br[i] * (1 - j / pasos) ** 1.7
                a0, a1 = ps[j][i], ps[j + 1][i]
                cv2.line(nuc, P(cx + a1[0] * R, cy + a1[1] * R), P(cx + a0[0] * R, cy + a0[1] * R), [float(v * b) for v in c],
                         max(1, int(round(g * esc * (1 - 0.5 * j / pasos)))), cv2.LINE_AA, SH)
            a = ps[0][i]
            cv2.circle(nuc, P(cx + a[0] * R, cy + a[1] * R), int(g * 0.8 * esc * (1 << SH)), [float(v) for v in np.minimum(255, (c * 0.55 + 255 * 0.45) * br[i])], -1, cv2.LINE_AA, SH)
        if tau < 0.3:  # el fogonazo del estallido
            rr = int(R * 0.42 * (0.4 + tau * 2))
            cv2.circle(nuc, P(cx, cy), rr * 0 + int(max(2, R * 0.05 * (1 - tau / 0.3)) * (1 << SH)), (255, 252, 240), -1, cv2.LINE_AA, SH)
    capa = nuc.astype(np.float32)
    q = cv2.resize(nuc, (W // 4, H // 4), interpolation=cv2.INTER_AREA).astype(np.float32)
    h1 = cv2.GaussianBlur(q, (0, 0), 2.2 * esc) * 1.1
    h2 = cv2.GaussianBlur(q, (0, 0), 11 * esc) * 1.9
    capa += cv2.resize(h1 + h2, (W, H), interpolation=cv2.INTER_LINEAR)
    for f in vivos:  # el humo apenas alumbrado
        tau = t - f.t0
        if 0 <= tau < 0.5:
            k = (1 - tau / 0.5) ** 2 * 70
            r = max(8, int(f.r * H * 0.9 / 8))
            y, x = np.mgrid[0:H // 8, 0:W // 8].astype(np.float32)
            g = np.exp(-((x - f.x * W / 8) ** 2 + (y - f.y * H / 8) ** 2) / (2 * r * r)) * k
            capa += cv2.resize(g, (W, H))[..., None] * (f.c * 0.6 + 100) / 255
    return capa


def destello(fuegos, t):
    """(intensidad 0..1, color) de la luz que los fuegos echan sobre el paisaje y los personajes."""
    tot, col = 0.0, np.zeros(3, np.float32)
    for f in fuegos:
        tau = t - f.t0
        if 0 <= tau <= f.vida:
            k = f.r / 0.22 * min(1.0, tau / 0.05) * math.exp(-tau * 2.4)
            tot += k
            col += f.c * k
    if tot <= 0:
        return 0.0, np.array([255, 240, 220], np.float32)
    return min(1.0, tot * 0.75), col / tot


if __name__ == "__main__":
    import sys
    from PIL import Image
    W, H = 960, 540
    tipos = list(VIDA)
    cols = ["rojo", "dorado", "naranja", "celeste", "rosa", "dorado", "verde", "dorado", "blanco", "violeta"]
    hoja = Image.new("RGB", (W * 4, H * 5))
    for i, (tp, c) in enumerate(zip(tipos, cols)):
        f = Fuego(tp, 1.0, 0.5, 0.42, 0.34, c, "dorado" if tp != "flor" else "blanco")
        for j, d in enumerate((0.35, 1.2)):
            g = np.linspace(0, 1, H)[:, None, None]
            base = np.array([14, 20, 58]) * (1 - g) + np.array([50, 48, 110]) * g
            im = np.clip(base + pintar([f], 1.0 + d, W, H), 0, 255).astype(np.uint8)
            hoja.paste(Image.fromarray(np.broadcast_to(im, (H, W, 3)).copy()), (W * (2 * (i % 2) + j), H * (i // 2)))
    hoja.resize((1920, 1350)).save(sys.argv[1])
