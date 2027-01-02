"""Fuego vivo de la chimenea de Abu (2/1/2027, pedido del usuario): las llamas del render eran conos quietos.
Se borran una vez (queda el hueco oscuro) y en cada cuadro se dibujan lenguas que suben, se parten y cambian de alto, con tres
colores, resplandor en los ladrillos y chispas que suben. Se tapa con lo que tenga delante. Apagar: BOMBOLIN_FUEGO=0."""
import math
import os

import cv2
import numpy as np

HOGARES = {"casaabu": (5.2, 7.82, 0.27, 0.62, 0.95)}  # x, y, z de la base, medio ancho, alto de la llama
HOGARES["casaabu_luna"] = HOGARES["casaabu"]
ON = os.environ.get("BOMBOLIN_FUEGO", "1") != "0"
LENGUAS = [(-0.72, 0.50, 0.30), (-0.42, 0.78, 0.34), (-0.12, 1.0, 0.38), (0.20, 0.92, 0.36), (0.48, 0.70, 0.33), (0.74, 0.46, 0.28)]  # dónde, alto, ancho


def preparar(V, big, theme, W, H, ox, D):
    """Lo fijo de la vista (o None si no se ve). big: fondo armado a ks veces W×H."""
    x, y, zb, an, al = HOGARES[theme]
    ks = big.width / W
    u, v, z = (float(q) for q in V.project((x, y, zb), W, H, ox))
    if z < 0.5:
        return None
    p = V.ppu(z, W, H)
    x0, x1 = max(0, int(u - 1.5 * p)), min(W, int(u + 1.5 * p))
    y0, y1 = max(0, int(v - 1.9 * p)), min(H, int(v + 0.35 * p))
    if x1 - x0 < 12 or y1 - y0 < 12:
        return None
    a = np.asarray(big.crop(tuple(int(round(q * ks)) for q in (x0, y0, x1, y1))).convert("RGB"))
    h, w = a.shape[:2]
    d = cv2.resize(np.nan_to_num(np.asarray(D)[y0:y1, x0:x1], posinf=99).astype(np.float32), (w, h), interpolation=cv2.INTER_NEAREST)
    P = p * ks
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    X, Y = (xx - (u - x0) * ks) / P, ((v - y0) * ks - yy) / P  # unidades del mundo desde el centro de la base
    f = a.astype(np.float32)
    caja = (abs(X) < an) & (Y > -0.02) & (Y < al + 0.10)
    m = (caja & (f[..., 0] > 190) & (f[..., 1] > 120) & (f[..., 1] > 1.15 * f[..., 2])).astype(np.uint8)
    m |= (caja & (abs(X) < 0.62 * an) & (f.min(-1) > 190)).astype(np.uint8)
    m = cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=max(1, int(round(0.03 * P))))
    q = max(1, int(ks * 2))
    ch = cv2.inpaint(cv2.resize(a, (w // q, h // q), interpolation=cv2.INTER_AREA), cv2.resize(m, (w // q, h // q), interpolation=cv2.INTER_NEAREST), 5, cv2.INPAINT_TELEA)
    mf = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.02 * P)[..., None]
    base = f * (1 - mf) + cv2.resize(ch, (w, h), interpolation=cv2.INTER_CUBIC).astype(np.float32) * mf
    ve = cv2.GaussianBlur((d > z - 0.55).astype(np.float32), (0, 0), 0.8)
    return dict(caja=(x0, y0, x1, y1), ks=ks, base=base, X=X, Y=Y, an=an, al=al, P=P, ve=ve[..., None],
                luz=np.exp(-((X / 0.95) ** 2 + ((Y - 0.35) / 0.85) ** 2))[..., None], centro=((u - x0) * ks, (v - y0) * ks))


def _llama(F, tt, esc):
    """Cuánto de llama hay en cada píxel: lenguas que se funden entre sí."""
    X, Y, an, al = F["X"] / F["an"], F["Y"] / F["al"], F["an"], F["al"]
    tot = np.zeros(X.shape, np.float32)
    for k, (c, h, w) in enumerate(LENGUAS):
        hh = esc * h * (0.86 + 0.20 * math.sin(5.3 * tt + 2.1 * k) + 0.11 * math.sin(11.7 * tt + 4.3 * k))
        t = np.clip(Y / max(0.05, hh), 0, 1.3)
        cx = 0.85 * c * (1 - 0.35 * t) + (0.10 * np.sin(6.1 * tt - 4.2 * t + 1.7 * k) + 0.05 * np.sin(10.3 * tt - 7 * t + k)) * t
        an_ = w * esc ** 0.5 * np.maximum(1 - t, 0) ** 0.72 * (1 + 0.55 * np.sqrt(t))
        r = (X - cx) / np.maximum(an_, 1e-3)
        tot = np.maximum(tot, np.clip((1.04 - abs(r)) * an_ * an * F["P"] / 1.6, 0, 1) * (Y > -0.03))
    return tot


def correr(F, tt):
    """El pedazo del fondo con el fuego en el instante tt (h×w×3 uint8)."""
    vivo = 0.5 + 0.28 * math.sin(7.1 * tt) * math.sin(3.3 * tt + 1) + 0.16 * math.sin(12.9 * tt)
    im = F["base"] * (1 + F["luz"] * (0.10 + 0.16 * vivo) * np.float32([1.0, 0.72, 0.38]))
    Y = np.clip(F["Y"] / F["al"], 0, 1)[..., None]
    for esc, abajo, arriba in ((1.0, (255, 150, 36), (246, 84, 22)), (0.72, (255, 214, 74), (255, 164, 40)), (0.42, (255, 250, 214), (255, 232, 130))):
        m = _llama(F, tt + 0.13 * (1 - esc), esc)[..., None]
        k = np.clip(Y / esc, 0, 1)
        im = im * (1 - m) + (np.float32(abajo) * (1 - k) + np.float32(arriba) * k) * m
    cx, cy = F["centro"]
    for j in range(7):  # chispas: suben en zigzag y se apagan
        T = 1.5 + 0.23 * j
        n, f = divmod(tt / T + 0.37 * j, 1.0)
        q = math.sin(12.9898 * (n + 7.3 * j)) * 43758.5453
        q -= math.floor(q)
        sx, sy = cx + ((q - 0.5) * 1.1 + 0.07 * math.sin(7 * f + 6 * q)) * F["an"] * F["P"], cy - (0.25 + 1.0 * f) * F["al"] * F["P"]
        r = max(0.8, 0.018 * F["P"] * (1 - 0.6 * f))
        a = min(1, f / 0.1) * (1 - f) ** 0.7
        g = np.exp(-(((F["X"] * F["P"] + cx - sx) ** 2 + (F["Y"] * F["P"] - (cy - sy)) ** 2) / (2 * r * r)))[..., None] * a
        im = im * (1 - g) + np.float32((255, 206, 96)) * g
    im = np.clip(im, 0, 255)
    return im


def aplicar(fr, F, big, win, tt):
    """Pega el fuego en el cuadro fr (PIL RGB), que muestra la ventana win del fondo."""
    from PIL import Image
    x0, y0, x1, y1 = F["caja"]
    wx0, wy0, wx1, wy1 = win
    kx, ky = fr.width / (wx1 - wx0), fr.height / (wy1 - wy0)
    a, b, c, d = (x0 - wx0) * kx, (y0 - wy0) * ky, (x1 - wx0) * kx, (y1 - wy0) * ky
    if c <= 0 or d <= 0 or a >= fr.width or b >= fr.height:
        return fr
    im = correr(F, tt)
    h, w = im.shape[:2]
    X0, Y0, X1, Y1 = max(0, int(a)), max(0, int(b)), min(fr.width, int(c)), min(fr.height, int(d))
    if X1 - X0 < 2 or Y1 - Y0 < 2:
        return fr
    sx, sy = w / (c - a), h / (d - b)
    M = np.float32([[sx, 0, (X0 + 0.5 - a) * sx - 0.5], [0, sy, (Y0 + 0.5 - b) * sy - 0.5]])
    fl = cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP
    borde = np.clip(np.minimum.reduce([F["X"] + 1.5, 1.5 - F["X"], F["Y"] + 0.35, 1.9 - F["Y"]]) / 0.25, 0, 1)  # el recuadro nunca se nota
    re = cv2.warpAffine(im.astype(np.float32), M, (X1 - X0, Y1 - Y0), flags=fl, borderMode=cv2.BORDER_REPLICATE)
    m = cv2.warpAffine((F["ve"][..., 0] * borde).astype(np.float32), M, (X1 - X0, Y1 - Y0), flags=fl, borderMode=cv2.BORDER_REPLICATE)[..., None]
    de = np.asarray(fr.convert("RGB"))[Y0:Y1, X0:X1].astype(np.float32)
    fr.paste(Image.fromarray(np.clip(de * (1 - m) + re * m, 0, 255).astype(np.uint8)), (X0, Y0))
    return fr
