"""Lula es una nube de verdad (1/1/2027). El usuario: «como siempre está volando, no se integra bien con el fondo, que es el cielo».
Tenía el mismo celeste del cielo y brillo de plástico. Ahora: (1) corona blanca y esponjosa arriba y color más profundo abajo (se despega
del cielo sin perder su color ni tocar la cara); (2) un borde de vapor suave que se mueve; (3) copitos de vapor que deja atrás al moverse.
vestir(im) → la misma imagen pintada; vaho(im, tt, vx) → (imagen, dx, dy) para pegar detrás."""
import math

import cv2
import numpy as np
from PIL import Image

_R = {}


def _ruido(n=256):
    if "r" not in _R:
        g = np.random.default_rng(7)
        s = sum(cv2.resize(g.random((k, k)).astype(np.float32), (n, n), interpolation=cv2.INTER_CUBIC) * w for k, w in ((8, .5), (16, .3), (32, .2)))
        s = np.concatenate([s, s[:, ::-1]], 1)  # se repite sin costura
        _R["r"] = (s - s.min()) / (s.max() - s.min())
    return _R["r"]


def vestir(im, noche=False):
    a = np.array(im)
    h, w = a.shape[:2]
    if h < 24 or w < 24:
        return im
    al = a[..., 3].astype(np.float32) / 255
    rgb = a[..., :3].astype(np.float32)
    chico = cv2.resize(a, (96, max(8, 96 * h // w)), interpolation=cv2.INTER_AREA)
    op = chico[chico[..., 3] > 240][:, :3]
    if len(op) < 50:
        return im
    cu = np.median(op, 0).astype(np.float32)  # el color del cuerpo ahora (celeste, rojo enojo, rosa vergüenza…)
    # piel de nube: los píxeles del mismo tono que el cuerpo (no los ojos, mejillas, boca ni el arcoíris)
    n1, n2 = rgb / (rgb.sum(-1, keepdims=True) + 1), cu / (cu.sum() + 1)
    piel = np.clip(1.6 - np.abs(n1 - n2).sum(-1) * 11, 0, 1)
    lum = rgb.max(-1)
    piel *= np.clip((lum - 0.45 * cu.max()) / (0.2 * cu.max()), 0, 1)
    q = max(1, w // 240)
    m = cv2.GaussianBlur(cv2.resize(piel, (w // q, h // q), interpolation=cv2.INTER_AREA), (0, 0), 1.2)
    alq = cv2.resize(al, (w // q, h // q), interpolation=cv2.INTER_AREA)
    H, W = alq.shape
    lleno = (alq > 0.5)
    arriba = np.where(lleno.any(0), lleno.argmax(0), H).astype(np.float32)  # el borde de arriba de cada columna: la corona sigue los bultos
    arriba = cv2.GaussianBlur(arriba[None], (0, 0), 0.02 * W)[0]
    yy = np.arange(H, dtype=np.float32)[:, None]
    ys = np.nonzero(lleno.any(1))[0]
    alto = max(1.0, float(ys[-1] - ys[0]))
    d = (yy - arriba[None]) / alto
    r = cv2.resize(_ruido()[:, :256], (W, H))
    corona = np.clip(1 - d / (0.36 + 0.22 * (r - 0.5)), 0, 1) ** 1.25 * (0.50 if noche else 0.74)
    hondo = np.clip((d - 0.38) / 0.5, 0, 1) ** 1.2 * 0.62
    k = lambda x: cv2.resize((x * m).astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR)[..., None]  # noqa: E731
    co, ho = k(corona), k(hondo)
    prof = np.clip(cu * np.array([0.60, 0.70, 0.93], np.float32) if cu[2] >= cu[0] else cu * np.array([0.86, 0.62, 0.72], np.float32), 0, 255)
    luz = np.array([206, 220, 255] if noche else [255, 253, 250], np.float32)
    rgb = rgb * (1 - ho) + (prof * (rgb.max(-1, keepdims=True) / max(1.0, cu.max()))) * ho
    rgb = rgb * (1 - co) + luz * co
    a[..., :3] = rgb.clip(0, 255).astype(np.uint8)
    return Image.fromarray(a, "RGBA")


def _bola():
    """Un copo redondo de algodón con volumen: blanco arriba, en sombra abajo (valores 0..1 de luz y de opacidad)."""
    if "b" not in _R:
        n = 128
        y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j].astype(np.float32)
        r = np.sqrt(x * x + y * y)
        z = np.sqrt(np.clip(1 - r * r, 0, 1))
        luz = np.clip(0.30 * x - 0.62 * y + 0.66 * z, 0, 1)
        _R["b"] = (np.clip(0.22 + 0.86 * luz, 0, 1), np.clip((1 - r) / 0.07, 0, 1))
    return _R["b"]


def _contorno(a):
    """Puntos del contorno [(x, y, nx, ny)] en fracciones de la imagen; se guarda por forma (la silueta casi no cambia)."""
    k = ("c", a.shape, int(a.sum() / 40))
    if k not in _R:
        m = (cv2.GaussianBlur(a, (0, 0), 1.2) > 0.5).astype(np.uint8)
        k0 = max(3, int(0.05 * a.shape[1]) | 1)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k0 + 1,) * 2))  # sin pestañas ni arcoíris finos
        cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        if not cs:
            return []
        c = max(cs, key=cv2.contourArea)[:, 0, :].astype(np.float32)
        n = len(c)
        pts = []
        for j in range(17):
            q = c[int(j * n / 17)]
            t = c[(int(j * n / 17) + n // 40) % n] - c[int(j * n / 17) - n // 40]
            L = float(np.hypot(*t)) or 1.0
            pts.append((q[0], q[1], t[1] / L, -t[0] / L))
        cx, cy = c.mean(0)
        pts = [(x, y, *((nx, ny) if (x - cx) * nx + (y - cy) * ny > 0 else (-nx, -ny))) for x, y, nx, ny in pts]
        _R[k] = pts
    return _R[k]


def _poner(o, x, y, r, claro, oscuro, al):
    lz, ma = _bola()
    d = max(3, int(2 * r))
    X, Y = int(round(x - d / 2)), int(round(y - d / 2))
    x0, y0, x1, y1 = max(0, X), max(0, Y), min(o.shape[1], X + d), min(o.shape[0], Y + d)
    if x1 <= x0 or y1 <= y0:
        return
    l_ = cv2.resize(lz, (d, d), interpolation=cv2.INTER_AREA)[y0 - Y:y1 - Y, x0 - X:x1 - X, None]
    m_ = cv2.resize(ma, (d, d), interpolation=cv2.INTER_AREA)[y0 - Y:y1 - Y, x0 - X:x1 - X, None] * al
    z = o[y0:y1, x0:x1]
    A = m_ + z[..., 3:] * (1 - m_)
    z[..., :3] = ((oscuro + (claro - oscuro) * l_) * m_ + z[..., :3] * z[..., 3:] * (1 - m_)) / np.maximum(A, 1e-4)
    z[..., 3:] = A


def vaho(im, tt, vx=0.0, noche=False):
    """Los copos de algodón que asoman por detrás de su contorno (respiran) y los que deja atrás al moverse.
    vx = velocidad en anchos por segundo (+ = a la derecha)."""
    w, h = im.size
    q = max(1.0, w / 420)
    a = np.asarray(im.getchannel("A").resize((max(2, int(w / q)), max(2, int(h / q))), Image.BILINEAR), np.float32) / 255
    arr = np.asarray(im.resize((48, max(4, 48 * h // w)), Image.BILINEAR))
    op = arr[arr[..., 3] > 240][:, :3]
    cu = np.median(op, 0).astype(np.float32) if len(op) else np.array([130, 195, 245], np.float32)
    H, W = a.shape
    p = int(0.30 * W)
    o = np.zeros((H + 2 * p, W + 2 * p, 4), np.float32)
    claro = cu * 0.20 + 0.80 * np.array([205, 218, 255] if noche else [255, 255, 255], np.float32)
    oscuro = cu * np.array([0.72, 0.80, 0.96], np.float32)
    v = max(-1.0, min(1.0, vx / 0.5))
    if abs(v) > 0.08:  # copitos que quedan atrás y se deshacen
        sg = -1 if v > 0 else 1
        for k in range(5):
            u = (tt * 0.9 + k / 5) % 1.0
            x = p + W * (0.5 + sg * (0.42 + 0.36 * u))
            y = p + H * (0.50 + 0.20 * math.sin(k * 2.4) - 0.10 * u)
            _poner(o, x, y, W * (0.055 - 0.025 * u), claro, oscuro, abs(v) * (1 - u) * min(1, u * 6))
    pts = _contorno(a)
    tam = (1.0, 0.62, 1.25, 0.72, 1.1, 0.58, 0.9, 1.3, 0.66, 1.05, 0.75, 1.2, 0.6, 1.0, 0.7, 1.15, 0.8)
    for vuelta in (0, 1):  # primero los grandes, después los chicos encima: racimos desparejos, no una guirnalda
        for j, (x, y, nx, ny) in enumerate(pts):
            g = tam[j % 17]
            if (g > 0.85) == bool(vuelta):
                continue
            base = 0.118 if ny < 0.25 else 0.085  # arriba y a los costados, más gordos; abajo, chatos
            r = W * base * g * (1 + 0.05 * math.sin(tt * 1.5 + j * 1.3))
            des = -(0.62 if ny < 0.25 else 0.78) * r + 0.045 * W * (g > 0.85) - 0.14 * r * v * nx
            _poner(o, p + x + nx * des, p + y + ny * des, r, claro, oscuro, 1.0)
    o = cv2.GaussianBlur(o, (0, 0), 0.6)
    u8 = np.dstack([o[..., :3], o[..., 3] * 255]).clip(0, 255).astype(np.uint8)
    out = Image.fromarray(u8, "RGBA").resize((round(o.shape[1] * q), round(o.shape[0] * q)), Image.BICUBIC)
    return out, -round(p * q), -round(p * q)
