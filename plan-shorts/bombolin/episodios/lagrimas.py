"""Llanto de verdad (1/1/2027): lágrimas grandes, brillantes, que nacen en el borde de cada ojo, resbalan por la cara y saltan.
pintar(im, ojos, t, k, ws): ojos = [(x, y_borde, lado)], k = cuánto llora (0..1; hasta 0,5 = un puchero con una sola lágrima)."""
import math
import numpy as np
import cv2
from PIL import Image


def _gota(o, x, y, r, al):
    """Gota con volumen sumada a o (float, rgba recto en 0..255 y alfa 0..1)."""
    h, w = o.shape[:2]
    R = int(2.6 * r) + 2
    x0, y0, x1, y1 = max(0, int(x) - R), max(0, int(y) - R), min(w, int(x) + R), min(h, int(y) + R)
    if x1 <= x0 or y1 <= y0:
        return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    dx, dy = (xx - x) / r, (yy - y) / r
    an = np.where(dy < 0, np.clip(1 + dy / 2.0, 0.02, 1), 1.0)  # punta hacia arriba
    d = np.sqrt((dx / an) ** 2 + np.where(dy < 0, (dy / 2.1) ** 2, dy ** 2))
    a = np.clip((1 - d) * r / 1.2, 0, 1) * al
    luz = np.clip(0.55 + 0.45 * (dy * 0.5 + 0.5) - 0.25 * (d > 0.82), 0, 1)
    br = np.clip(1 - np.sqrt((dx + 0.32) ** 2 + (dy + 0.10) ** 2) / 0.34, 0, 1) * 1.4
    col = np.stack([70 + 130 * luz + 120 * br, 160 + 75 * luz + 60 * br, 245 + 10 * luz], -1).clip(0, 255)
    z = o[y0:y1, x0:x1]
    A = a + z[..., 3] * (1 - a)
    z[..., :3] = (col * a[..., None] + z[..., :3] * (z[..., 3] * (1 - a))[..., None]) / np.maximum(A, 1e-4)[..., None]
    z[..., 3] = A


def pintar(im, ojos, t, k, ws):
    if k <= 0.02 or not ojos:
        return im
    o = np.asarray(im.convert("RGBA")).astype(np.float32).copy()
    o[..., 3] /= 255
    for j, (x, y, lado) in enumerate(ojos):
        n = 3 if k > 0.55 else 1
        if n == 1 and j:
            continue
        T = 0.95 if n == 3 else 1.7
        _gota(o, x + lado * 4 * ws, y + 3 * ws, (13 + 3 * math.sin(t * 5)) * ws * min(1, k * 1.6), 0.95)  # la que se junta en el borde
        for q in range(n):
            u = (t / T + q / n + 0.41 * j) % 1.0
            # primero resbala por el cachete, después salta hacia afuera
            px = x + lado * (5 + 58 * u ** 1.3) * ws
            py = y + (8 + 60 * u + 120 * u * u - 30 * math.sin(math.pi * u) * (n == 3)) * ws
            _gota(o, px, py, (18 if n == 3 else 19) * ws * min(1, 0.45 + u * 2.2), min(1, u * 8) * min(1, (1 - u) * 5))
    o[..., 3] *= 255
    return Image.fromarray(o.clip(0, 255).astype(np.uint8), "RGBA")
