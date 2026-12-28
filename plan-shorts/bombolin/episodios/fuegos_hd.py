"""Fuegos artificiales de alta calidad (27/12, short épico de Año Nuevo). Todo original.
Cada estrella deja una estela de chispas que se quedan atrás, titilan y caen; la luz se suma de verdad (el centro se pone
blanco y el borde guarda el color), con resplandor en cinco tamaños y humo alumbrado. Sirve para bucles (T = duración).

  f = Fuego("peonia", t0, x, y, r, col, col2, sube=0.9)   # x, y: 0..1 del cuadro; r: radio en fracción del ALTO
  L = luz([f, …], t, W, H, T=16)                          # luz float32 HxWx3
  im = mezclar(cielo, L)                                  # cielo 0..255 + luz, con tono de película
Tipos: peonia, crisantemo, sauce (lluvia dorada enorme), palmera, anillo, corazon, estrella, cruz (cada estrella se parte en 4),
crepita, letras (texto="2027": escrito en el cielo), junta (chispas sueltas que se juntan y forman el texto: cierra el bucle).
"""
import math
import os

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

COL = dict(rojo=(1, .10, .10), dorado=(1, .62, .16), verde=(.16, 1, .34), azul=(.16, .36, 1), violeta=(.58, .22, 1), rosa=(1, .24, .58),
           blanco=(1, .93, .80), naranja=(1, .36, .07), celeste=(.18, .80, 1), plata=(.80, .88, 1))
#            vida  roce  caída  estela  n
P = dict(peonia=(2.0, 3.0, .10, .30, 460), crisantemo=(2.5, 2.5, .16, .55, 330), sauce=(3.0, 2.2, .25, 1.25, 380), palmera=(2.3, 2.1, .30, .75, 0),
         anillo=(1.9, 3.0, .08, .20, 0), corazon=(2.0, 3.6, .05, .16, 0), estrella=(2.0, 3.6, .05, .16, 0), cruz=(1.9, 3.2, .10, .32, 0),
         crepita=(2.3, 2.9, .12, .30, 400), rosquilla=(3.2, 5.0, .03, .10, 0), arcoiris=(3.4, 2.6, .07, .34, 460), letras=(2.6, 5.0, .03, .10, 0), junta=(1.5, 0, 0, .16, 0))
FONT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "branding", "fonts", "fredoka-latin-700-normal.woff")


def esfera(n, rng):
    k = np.arange(n) + .5
    ph, th = np.arccos(1 - 2 * k / n), math.pi * (1 + 5 ** .5) * k + rng.uniform(0, 6.28)
    return np.stack([np.sin(ph) * np.cos(th), np.sin(ph) * np.sin(th), np.cos(ph)], 1) + rng.normal(0, .025, (n, 3))


def puntos_texto(txt, n, rng, borde=True):
    """Puntos parejos sobre las letras (−1..1 de ancho; y hacia abajo): el contorno bien marcado y el relleno más suelto."""
    f = ImageFont.truetype(FONT, 300)
    x0, y0, x1, y1 = f.getbbox(txt)
    im = Image.new("L", (x1 - x0 + 40, y1 - y0 + 40))
    ImageDraw.Draw(im).text((20 - x0, 20 - y0), txt, font=f, fill=255)
    a = np.asarray(im) > 128
    e = a & ~cv2.erode(a.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
    out = []
    for m, q in ((e, .72), (a & ~e, .28)):
        ys, xs = np.nonzero(m)
        k = rng.permutation(len(xs))
        sep, usados, sel = math.sqrt(m.sum() / (n * q)) * .72, {}, []
        for i in k:
            c = (int(xs[i] / sep), int(ys[i] / sep))
            if any(abs(xs[i] - u) + abs(ys[i] - v) < sep for dx in (-1, 0, 1) for dy in (-1, 0, 1) for u, v in usados.get((c[0] + dx, c[1] + dy), ())):
                continue
            usados.setdefault(c, []).append((xs[i], ys[i]))
            sel.append(i)
            if len(sel) >= n * q:
                break
        out.append(np.stack([xs[sel], ys[sel]], 1))
    p = np.concatenate(out).astype(np.float32)
    p = (p - [a.shape[1] / 2, a.shape[0] / 2]) / (a.shape[1] / 2 - 20)
    return np.concatenate([p, np.zeros((len(p), 1))], 1)


class Fuego:
    def __init__(self, tipo, t0, x, y, r, col="dorado", col2=None, sube=.9, desde=None, suelo=.62, texto="", fuerza=1.0, semilla=0, vida=None, giro=0.0):
        self.tipo, self.t0, self.x, self.y, self.r, self.sube, self.fuerza, self.suelo, self.giro = tipo, t0, x, y, r, sube, fuerza, suelo, giro
        self.c = np.array(COL[col], np.float32)
        self.c2 = np.array(COL[col2 or col], np.float32)
        rng = self.rng = np.random.default_rng(abs(int(1000 * t0) + 7919 * semilla + int(9973 * x)))
        self.vida, self.k, self.g, self.largo, n = P[tipo]
        self.vida = vida or self.vida
        self.x0 = x + rng.uniform(-.05, .05) if desde is None else desde
        c = None
        if tipo == "rosquilla":                          # de frente: masa dorada, glaseado rosa que chorrea y granitos de colores
            n = 1500
            a, q = rng.uniform(0, math.tau, n), np.sqrt(rng.uniform(.38 ** 2, 1, n))
            borde = .86 + .06 * np.sin(5 * a) + .03 * np.sin(11 * a + 1)
            gl = (q < borde) & (q > .47)
            c = np.where(gl[:, None], self.c[None], self.c2[None])
            v = np.stack([q * np.cos(a), q * np.sin(a), 0 * a], 1)
            o = np.concatenate([np.stack([R_ * np.cos(np.arange(170) * math.tau / 170), R_ * np.sin(np.arange(170) * math.tau / 170), np.zeros(170)], 1) for R_ in (1.0, .37)])
            an, qn = np.arange(18) * 2.399, .55 + .24 * ((np.arange(18) * .618) % 1)
            g = np.concatenate([np.stack([qn * np.cos(an) + d * .016 * np.cos(an * 3), qn * np.sin(an) + d * .016 * np.sin(an * 3), 0 * an], 1) for d in range(-3, 4)])
            pal = np.array([COL[x_] for x_ in ("celeste", "verde", "dorado", "blanco")], np.float32)
            v, c = np.concatenate([v, o, g, g]), np.concatenate([c, np.repeat(self.c2[None], 340, 0), np.tile(pal[np.arange(18) % 4], (14, 1))])
        elif tipo in ("peonia", "crepita", "arcoiris"):
            v = np.concatenate([esfera(n, rng), esfera(110, rng) * .42])            # corazón de otro color
            c = np.repeat(np.stack([self.c, self.c2]), (n, 110), 0)
        elif tipo in ("crisantemo", "sauce"):
            v = esfera(n, rng) * rng.uniform(.55 if tipo == "sauce" else .8, 1.04, (n, 1))
        elif tipo == "palmera":
            a = np.arange(16) * math.tau / 16 + rng.uniform(0, 1)
            v = np.concatenate([np.stack([np.cos(a), np.full(16, -.62) + rng.uniform(-.12, .12, 16), np.sin(a)], 1) + rng.normal(0, .02, (16, 3)) for _ in range(9)])
        elif tipo == "anillo":
            a = np.arange(150) * math.tau / 150
            p = np.stack([np.cos(a), .34 * np.sin(a), .9 * np.sin(a)], 1) * 1.12
            v = np.concatenate([p, esfera(230, rng) * .62])
            c = np.repeat(np.stack([self.c2, self.c]), (150, 230), 0)
        elif tipo == "corazon":
            a = np.arange(230) * math.tau / 230
            q = np.stack([16 * np.sin(a) ** 3, -(13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a)), 0 * a], 1) / 16.5
            v = np.concatenate([q, q * .9, q[::2] * .5])
        elif tipo == "estrella":
            q = []
            for j in range(10):
                a0, a1 = math.pi / 2 + j * math.pi / 5, math.pi / 2 + (j + 1) * math.pi / 5
                r0, r1 = (1, .44) if j % 2 == 0 else (.44, 1)
                q += [(r0 * math.cos(a0) * (1 - u) + r1 * math.cos(a1) * u, -(r0 * math.sin(a0) * (1 - u) + r1 * math.sin(a1) * u), 0) for u in np.arange(0, 1, 1 / 22)]
            q = np.array(q)
            v = np.concatenate([q, q * .9, q[::2] * .5])
        elif tipo == "cruz":
            v = np.repeat(esfera(34, rng), 5, 0)
            d = np.array([(0, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)], np.float32) * .26
            self.parte = np.tile(d, (34, 1))
        else:
            v = puntos_texto(texto, 1250 if tipo == "letras" else 620, rng)
            if tipo == "letras":
                h = (v[:, 0] + 1) / 2
                pal = np.array([COL[q] for q in ("dorado", "rosa", "celeste", "dorado")], np.float32)
                c = pal[np.minimum(3, (h * 4).astype(int))]
        self.v = v.astype(np.float32)
        n = len(v)
        self.cp = (np.repeat(self.c[None], n, 0) if c is None else c).astype(np.float32)
        self.fase, self.dur, self.w = rng.uniform(0, 6.28, n), rng.uniform(.80, 1.08, n), rng.uniform(.8, 1.25, n)
        self.nz = rng.normal(0, 1, (n, 2))
        self.suelta = np.stack([rng.uniform(-.1, 1.1, n), rng.uniform(-.02, .62, n)], 1)    # «junta»: de dónde viene cada chispa

    def tiempo(self, t, T=None):
        for q in (0, T, -T) if T else (0,):
            if -self.sube <= t + q - self.t0 <= self.vida:
                return t + q - self.t0
        return None

    def trazos(self, tau, W, H, t):
        """(x, y, brillo, color) de todas las chispas, en píxeles."""
        n, esc = len(self.v), H / 1920
        R = self.r * H
        cx, cy = self.x * W, self.y * H
        if self.tipo == "junta":                         # vuelan en espiral hacia su lugar en el texto
            J = 14
            a = np.linspace(0, self.largo, J)[None]
            u = np.clip((tau - a) / self.vida / self.dur[:, None] * 1.08, 0, 1)
            e = u ** 2.6 * (3.6 - 2.6 * u)
            px, py = self.suelta[:, :1] * W, self.suelta[:, 1:] * H + 90 * esc * u
            qx, qy = cx + self.v[:, :1] * self.r * H, cy + self.v[:, 1:2] * self.r * H
            ang = (1 - e) * 1.5 * np.sin(math.pi * u)
            dx, dy = (px - qx) * (1 - e), (py - qy) * (1 - e)
            x, y = qx + dx * np.cos(ang) - dy * np.sin(ang), qy + dx * np.sin(ang) + dy * np.cos(ang)
            b = np.clip(tau / .35, 0, 1) * (1 - a / self.largo) ** 1.3 * (.6 + .4 * np.sin(self.fase[:, None] + 21 * t)) * (.55 + .9 * e)
            return x, y, b * .42 * self.fuerza, np.repeat(self.cp[:, None], J, 1)
        # velocidad en píxeles → cuántas chispas hacen falta para que la estela sea continua
        J = int(np.clip(self.largo * R / (5.5 * esc) * .55, 10, 90))
        a = np.linspace(0, 1, J)[None] ** 1.25 * self.largo
        s = np.maximum(tau - a, 0)
        fin = 1 - math.exp(-self.k * self.vida)
        q = (1 - np.exp(-self.k * s * self.w[:, None] ** .25)) / fin
        z = self.v[:, 2:] * q
        per = 1 / (1 - .22 * z)                          # lo que viene hacia la cámara se agranda
        x, y = self.v[:, :1] * q * per, self.v[:, 1:2] * q * per
        if self.tipo == "cruz":
            m = np.maximum(s - .42, 0)
            m = 1 - np.exp(-4.5 * m)
            x, y = x + self.parte[:, :1] * m, y + self.parte[:, 1:] * m
        y = y + self.g * (np.minimum(s, 1.6) if self.tipo in ("letras", "rosquilla") else s) ** 2 * .9     # lo escrito en el cielo casi no cae
        y = y + .16 * a ** 2                             # las chispas que quedan atrás caen despacio
        x, y = x + self.nz[:, :1] * .012 * a, y + self.nz[:, 1:] * .012 * a
        u = tau / self.vida
        viva = np.clip(1.25 - (u / self.dur) ** 2.4 * 1.25, 0, 1)
        if self.tipo in ("letras", "rosquilla"):
            viva = np.clip((1.02 - u / self.dur * .98) * 5, 0, 1) * (.8 + .2 * np.sin(self.fase + 11 * t))
            y = y + np.maximum(0, u - .72) ** 2 * 1.3 * self.w[:, None] ** 3
        if self.tipo in ("crepita", "sauce", "crisantemo") and u > .4:
            k = np.clip((u - .4) / .3, 0, 1)
            viva = viva * (1 - k + k * (np.sin(self.fase * 7 + 34 * t * self.w) > .1) * 1.7)
        cola = (1 - a / self.largo) ** (1.5 if self.largo > .5 else 2.0) * (s > 0)
        if self.largo > .3:                              # la estela titila chispa por chispa
            cola = cola * (.55 + .75 * (np.sin(self.fase[:, None] * 5 + np.arange(J)[None] * 2.4 + 17 * t) > 0))
        b = viva[:, None] * cola
        c = np.repeat(self.cp[:, None], J, 1)
        if self.tipo == "arcoiris":                      # todo el fuego va cambiando de color
            f_ = (tau * 1.7) % 6
            pal = [np.array(COL[q_], np.float32) for q_ in ("rosa", "dorado", "verde", "celeste", "violeta", "naranja")]
            m_ = min(1.0, max(0.0, (f_ % 1 - .6) / .4))
            c = np.broadcast_to(pal[int(f_)] * (1 - m_) + pal[(int(f_) + 1) % 6] * m_, c.shape).copy()
        if self.tipo in ("crisantemo", "sauce", "palmera", "cruz"):    # la cola se enfría hacia el naranja
            f = (a / self.largo)[..., None] * .45
            c = c * (1 - f) + np.array([1, .34, .06], np.float32) * f
        blanco = math.exp(-tau * 9)
        c = c * (1 - blanco) + blanco
        k = {"sauce": .56, "crisantemo": .54, "palmera": .85, "letras": .66, "cruz": .85, "corazon": .62, "estrella": .62}.get(self.tipo, .66)
        b = b * k * self.fuerza * (1 + 2.0 * math.exp(-tau * 6)) * math.sqrt(26 / J) * (1.35 if J < 26 else 1)
        return cx + x * R, cy + y * R, b, c

    def cohete(self, tau, W, H, t):
        """La luz que sube, con su chorro de chispas."""
        esc = H / 1920
        u, J = 1 + tau / self.sube, 260
        rng = np.random.default_rng(5)
        a = np.linspace(0, .34, J) ** 1.0
        s = np.clip(u - a / self.sube, 0, 1)
        e = 1 - (1 - s) ** 1.9
        gi = self.giro * np.sin(s * 34) * (1 - .4 * s) * W * .03
        x = (self.x0 + (self.x - self.x0) * e) * W + gi + rng.normal(0, 1, J) * (2 + 60 * a) * esc
        y = (self.suelo + (self.y - self.suelo) * e) * H + rng.uniform(0, 1, J) * 150 * a * esc
        b = (1 - a / .34) ** 1.7 * (u - a / self.sube > 0) * (.5 + .8 * (np.sin(rng.uniform(0, 6.28, J) + 40 * t) > 0)) * 1.5
        c = np.array([1, .66, .26], np.float32) * (a / .34)[:, None] + np.array([1, .95, .82], np.float32) * (1 - a / .34)[:, None]
        cab = 26
        x = np.concatenate([x, x[:1] + rng.normal(0, 1.5, cab) * esc])
        y = np.concatenate([y, y[:1] + rng.normal(0, 1.5, cab) * esc])
        return x[None], y[None], np.concatenate([b, np.full(cab, .9)])[None], np.concatenate([c, np.repeat(self.c[None] * .5 + .5, cab, 0)])[None]


def _gr(W, H):
    """grosor de las chispas: en horizontal (TV) el fuego ocupa menos cuadro y necesita puntos más gordos"""
    return 1.8 if W > H else 1.0


def _sumar(capa, x, y, b, c):
    H, W = capa.shape[:2]
    b = b * (H * _gr(W, H) / 1920) ** 2 * (1.9 if W > H else 1)      # el mismo brillo por superficie en cualquier tamaño (calibrado a 1920 de alto)
    x, y, b, c = x.ravel(), y.ravel(), b.ravel(), c.reshape(-1, 3)
    m = (b > .004) & (x > 1) & (x < W - 2) & (y > 1) & (y < H - 2)
    x, y, b, c = x[m], y[m], b[m], c[m]
    ix, iy = x.astype(np.int64), y.astype(np.int64)
    fx, fy = x - ix, y - iy
    i0 = iy * W + ix
    idx = np.concatenate([i0, i0 + 1, i0 + W, i0 + W + 1])
    w = np.concatenate([(1 - fx) * (1 - fy), fx * (1 - fy), (1 - fx) * fy, fx * fy]) * np.tile(b, 4)
    for k in range(3):
        capa[..., k] += np.bincount(idx, w * np.tile(c[:, k], 4), W * H).reshape(H, W).astype(np.float32)


_hum = {}


def _ruido():
    if "r" not in _hum:
        r, a = np.random.default_rng(4), np.zeros((256, 256), np.float32)
        for q, k in ((4, 1), (8, .6), (16, .4), (32, .22)):
            a += cv2.resize(r.random((q, q)).astype(np.float32), (256, 256), interpolation=cv2.INTER_CUBIC) * k
        _hum["r"] = np.clip((a - a.min()) / (a.max() - a.min()) * 1.5 - .35, 0, 1)
    return _hum["r"]


def luz(fuegos, t, W, H, T=None):
    capa, esc = np.zeros((H, W, 3), np.float32), H / 1920
    q8 = np.zeros((H // 8, W // 8, 3), np.float32)
    gy, gx = np.mgrid[0:H // 8, 0:W // 8].astype(np.float32) * 8
    alg = False
    for f in fuegos:
        tau = f.tiempo(t, T)
        if tau is None:
            continue
        alg = True
        if tau < 0:
            _sumar(capa, *f.cohete(tau, W, H, t))
            continue
        x_, y_, b_, c_ = f.trazos(tau, W, H, t)
        if W > H and f.tipo in ("letras", "junta"):          # al nacer, las chispas están todas juntas: se prenden de a poco para que se lea
            b_ = b_ * (0.12 + 0.88 * min(1.0, tau / 0.45) ** 1.5)
        _sumar(capa, x_, y_, b_, c_)
        if f.tipo in ("letras", "junta"):
            continue
        R = f.r * H
        d2 = ((gx - f.x * W) ** 2 + (gy - f.y * H) ** 2) / (R * R)
        q8 += (np.exp(-d2 * 60) * (1.5 if W > H else 3.4) * math.exp(-tau * 14) + np.exp(-d2 * 1.6) * .34 * math.exp(-tau * 3.4) * min(1, tau / .04))[..., None] * (f.c * .8 + .2) * f.fuerza   # fogonazo
        if tau > .1:                                     # humo alumbrado, que se agranda y se va
            z = 256 / (R * (1.5 + .35 * tau))
            h = cv2.remap(_ruido(), (gx - f.x * W) * z + 128 + 9 * tau, (gy - f.y * H - 26 * tau * esc) * z + 128, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
            q8 += (h * np.exp(-d2 * 2.4) * .115 * min(1, (tau - .1) / .3) * math.exp(-tau * 1.15))[..., None] * (f.c * .55 + .22) * f.fuerza
    if not alg:
        return capa
    esc *= _gr(W, H)
    nuc = cv2.GaussianBlur(capa, (0, 0), 1.15 * esc) * 7.0
    out = nuc + cv2.GaussianBlur(capa, (0, 0), 3.0 * esc) * 6.0
    c2 = cv2.resize(capa, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    halo = cv2.GaussianBlur(c2, (0, 0), 2.6 * esc) * 3.2 + cv2.GaussianBlur(c2, (0, 0), 8 * esc) * 3.6
    c3 = cv2.resize(c2, (W // 16, H // 16), interpolation=cv2.INTER_AREA)
    halo += cv2.resize(cv2.GaussianBlur(c3, (0, 0), 7 * esc) * 3.2, (W // 4, H // 4), interpolation=cv2.INTER_CUBIC)
    return out + cv2.resize(halo, (W, H), interpolation=cv2.INTER_LINEAR) + cv2.resize(q8, (W, H), interpolation=cv2.INTER_LINEAR)


def mezclar(base, L):
    """base 0..255 + luz: la luz se comprime como en una película (centro blanco, borde de color)."""
    lum = L.max(2, keepdims=True)
    if L.shape[1] > L.shape[0]:                          # TV: varios fuegos juntos no se queman en una mancha blanca
        L = L * np.where(lum > 1.2, (1.2 + 0.75 * np.log1p(np.maximum(lum - 1.2, 0))) / np.maximum(lum, 1e-3), 1)
        lum = L.max(2, keepdims=True)
    L = L + np.maximum(lum - 1.1, 0) * .30               # lo muy brillante se va al blanco
    k = 1 - np.exp(-np.maximum(L, 0) * 1.15)
    return base + (255 - base) * k


def destello(fuegos, t, T=None):
    """(0..1, color 0..255) de la luz que cae sobre el paisaje y los personajes."""
    tot, col = 0.0, np.zeros(3, np.float32)
    for f in fuegos:
        tau = f.tiempo(t, T)
        if tau is None or tau < 0:
            continue
        k = f.r / .22 * f.fuerza * min(1, tau / .05)
        k *= {"letras": .5, "junta": .35 * tau / f.vida}.get(f.tipo, 1) * math.exp(-tau * (1.1 if f.tipo in ("sauce", "letras") else 2.1 if f.tipo != "junta" else 0))
        tot += k
        col += (f.c * 255 * .8 + 51) * k
    return (0.0, np.array([255, 240, 220], np.float32)) if tot < 1e-4 else (min(1.0, tot * .75), col / tot)


if __name__ == "__main__":
    import sys
    W, H = 540, 960
    cs = [("peonia", "rojo", "dorado"), ("crisantemo", "dorado", None), ("sauce", "dorado", None), ("palmera", "dorado", None), ("anillo", "violeta", "dorado"), ("corazon", "rosa", None),
          ("estrella", "dorado", None), ("cruz", "celeste", None), ("crepita", "verde", "blanco"), ("letras", "dorado", None), ("junta", "dorado", None), ("peonia", "azul", "blanco")]
    hoja = Image.new("RGB", (W * 6, 560 * 4))
    g = np.linspace(0, 1, H)[:, None, None]
    base = (np.array([8, 12, 44]) * (1 - g) + np.array([44, 40, 96]) * g) * np.ones((H, W, 1))
    for i, (tp, c, c2) in enumerate(cs):
        f = Fuego(tp, 1.0, .5, .3, .11 if tp == "junta" else .24 if tp == "letras" else .22, c, c2, texto="2027" if tp == "letras" else "10")
        for j, d in enumerate((.45, 1.3)):
            im = np.clip(mezclar(base, luz([f], 1 + d, W, H)), 0, 255).astype(np.uint8)
            hoja.paste(Image.fromarray(im[:560]), (W * (2 * (i % 3) + j), 560 * (i // 3)))
    hoja.resize((1944, 1344), Image.LANCZOS).save(sys.argv[1], quality=92)
