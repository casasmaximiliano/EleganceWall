"""Codos de Bombolín (26/12, punto 7): el brazo es una sola pieza 3D ya renderizada; acá se dobla suave por la mitad, sin
renders nuevos. El codo se dobla solo según cuánto se levanta el brazo: colgando está derecho, a media altura se flexiona
hacia arriba (señalar, saludar, agarrar) y bien arriba se vuelve a estirar. Nunca se dobla para atrás."""
import math

import cv2
import numpy as np
from PIL import Image

MAX = 36.0


def _s(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def flexion(ang, giro=False):
    """Grados que se dobla el codo (con signo) para un brazo levantado `ang` grados (antihorario, como PIL). giro = de
    costado: el balanceo hacia atrás al caminar no dobla el codo al revés."""
    a = abs(ang)
    d = 40.0 if giro and ang < 0 else 6.0
    b = MAX * _s((a - d) / 42.0) * (1 - 0.8 * _s((a - 85) / 60.0))
    return math.copysign(round(b), ang) if b >= 1 else 0.0


def eje(im, piv):
    """(px, py, largo, dirección) del brazo colgando: del hombro a la punta (el punto más lejano)."""
    a = np.asarray(im.getchannel("A")) > 100
    ys, xs = np.nonzero(a)
    if len(xs) == 0:
        return None
    k = int(np.argmax((xs - piv[0]) ** 2 + (ys - piv[1]) ** 2))
    dx, dy = xs[k] - piv[0], ys[k] - piv[1]
    return piv[0], piv[1], math.hypot(dx, dy), math.atan2(-dy, dx)


def _linea(e, b):
    """Línea del medio del brazo doblado: (s, x, y, dirección) cada 1/60 del largo."""
    px, py, L, d0 = e
    s = np.linspace(-0.6, 1.25, 112) * L
    t = np.clip((s / L - 0.16) / 0.58, 0, 1)
    th = d0 + math.radians(b) * t * t * (3 - 2 * t)
    ds = s[1] - s[0]
    x, y = np.cumsum(np.cos(th)) * ds, -np.cumsum(np.sin(th)) * ds
    i0 = int(np.argmin(abs(s)))
    return s, x - x[i0] + px, y - y[i0] + py, th


def punto(e, b, x, y):
    """Dónde queda un punto del brazo derecho cuando el codo se dobla b grados."""
    px, py, L, d0 = e
    u, v = x - px, y - py
    s, n = u * math.cos(d0) - v * math.sin(d0), u * math.sin(d0) + v * math.cos(d0)  # n: a la derecha del eje
    S, X, Y, T = _linea(e, b)
    k = int(np.argmin(abs(S - s)))
    return X[k] + n * math.sin(T[k]), Y[k] + n * math.cos(T[k])


def doblar(im, e, b):
    """La capa del brazo con el codo doblado b grados (antes de girarla en el hombro)."""
    bb = im.getchannel("A").getbbox()
    if not bb or not b:
        return im
    m = int(0.75 * e[2])
    x0, y0, x1, y1 = max(0, bb[0] - m), max(0, bb[1] - m), min(im.width, bb[2] + m), min(im.height, bb[3] + m)
    S, X, Y, T = _linea(e, b)
    gx, gy = np.meshgrid(np.arange(x0, x1, dtype=np.float32), np.arange(y0, y1, dtype=np.float32))
    d2 = (gx[..., None] - X.astype(np.float32)) ** 2 + (gy[..., None] - Y.astype(np.float32)) ** 2
    k = np.argmin(d2, -1)
    ux, uy, t = gx - X[k], gy - Y[k], T[k]
    ds = ux * np.cos(t) - uy * np.sin(t)      # lo que falta a lo largo del eje
    n = ux * np.sin(t) + uy * np.cos(t)
    s = S[k] + ds
    d0 = e[3]
    mx = e[0] + s * math.cos(d0) + n * math.sin(d0)
    my = e[1] - s * math.sin(d0) + n * math.cos(d0)
    a = np.asarray(im, dtype=np.float32)
    a = np.dstack([a[..., :3] * a[..., 3:] / 255, a[..., 3]])
    r = cv2.remap(a, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)
    al = np.clip(r[..., 3:], 0, 255)
    rgb = np.clip(r[..., :3] * 255 / np.maximum(al, 1), 0, 255)
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.paste(Image.fromarray(np.dstack([rgb, al]).astype(np.uint8), "RGBA"), (x0, y0))
    return out
