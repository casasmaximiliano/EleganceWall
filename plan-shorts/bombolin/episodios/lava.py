"""Lava que corre (2/1/2027, pedido del usuario). El volcán está renderizado una sola vez; sus ríos se reconocen por el color y la distancia,
y en cada cuadro la textura baja por la ladera (dos copias desfasadas que se funden: nunca salta), con pulsos de luz que también bajan,
burbujas en la boca y chispas que saltan y caen. No cuesta renders. Apagar: BOMBOLIN_LAVA=0."""
import math
import os

import cv2
import numpy as np

VOLCAN = (-6.5, 44.0, 13.5)  # eje y altura de la boca (3d/valle.py)
ON = os.environ.get("BOMBOLIN_LAVA", "1") != "0"


def preparar(V, big, W, H, ox, D):
    """big: fondo armado (PIL) a ks veces W×H. Devuelve lo fijo de la vista, o None si no se ve la lava."""
    ks = big.width / W
    uc, vc, z = (float(q) for q in V.project(VOLCAN, W, H, ox))
    if z < 5 or not (-0.4 * W < uc < 1.4 * W):
        return None
    p = V.ppu(z, W, H)
    x0, x1 = max(0, int(uc - 11 * p)), min(W, int(uc + 11 * p))
    y0, y1 = max(0, int(vc - 1.6 * p)), min(H, int(vc + 13 * p))
    if x1 - x0 < 12 or y1 - y0 < 12:
        return None
    a = np.asarray(big.crop(tuple(int(q * ks) for q in (x0, y0, x1, y1))).convert("RGB")).astype(np.float32)
    h, w = a.shape[:2]
    d = cv2.resize(np.nan_to_num(np.asarray(D)[y0:y1, x0:x1], posinf=999).astype(np.float32), (w, h), interpolation=cv2.INTER_NEAREST)
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    fuego = (d > 32) & (R > 185) & (B < 0.60 * R) & (R > 1.04 * G)
    costra = (d > 32) & (R > 70) & (B < 0.56 * R) & (G < 0.62 * R)
    k = max(3, int(0.45 * p * ks)) | 1
    cerca = cv2.dilate(fuego.astype(np.uint8), np.ones((k, k), np.uint8))
    m = (fuego | (costra & (cerca > 0))).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    for j in range(1, n):  # manchitas sueltas que no son ríos
        if st[j, cv2.CC_STAT_AREA] < (0.55 * p * ks) ** 2:
            m[lab == j] = 0
    if m.sum() < 200:
        return None
    # textura de lava extendida hacia afuera: al correrse nunca trae roca
    f = m.astype(np.float32)
    ac, pc = a * f[..., None], f.copy()
    tex, tiene = a * f[..., None], f.copy()
    for s in (2, 5, 12, 30):
        sg = s * ks
        num, den = cv2.GaussianBlur(ac, (0, 0), sg), cv2.GaussianBlur(pc, (0, 0), sg)
        nuevo = (tiene < 0.5) & (den > 0.02)
        tex[nuevo] = (num / np.maximum(den, 1e-4)[..., None])[nuevo]
        tiene[nuevo] = 1
    m_ = cv2.GaussianBlur(cv2.erode(f, np.ones((3, 3))), (0, 0), 0.9 * ks)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    ax, ay = (uc - x0) * ks, (vc - y0 - 9.0 * p) * ks  # las líneas de la ladera salen de un punto arriba de la boca
    dx, dy = xx - ax, np.maximum(yy - ay, 1)
    q = np.hypot(dx, dy)
    alto = (yy - (vc - y0) * ks) / (p * ks)  # unidades del mundo por debajo de la boca
    return dict(caja=(x0, y0, x1, y1), ks=ks, tex=tex, m=m_, xx=xx, yy=yy, dx=dx / q, dy=dy / q, alto=alto, p=p * ks,
                brillo=np.clip((tex[..., 0] + tex[..., 1] - 210) / 230, 0, 1), a=a, lado=xx / (p * ks))


def correr(L, tt):
    """El pedazo del fondo (h×w×3 uint8) con la lava en el instante tt."""
    T, largo = 3.2, 1.15 * L["p"]
    sal, tot = 0.0, 0.0
    for j in range(2):
        f = (tt / T + 0.5 * j) % 1.0
        w = 1 - abs(2 * f - 1)
        mx = (L["xx"] - L["dx"] * largo * (f - 0.5)).astype(np.float32)
        my = (L["yy"] - L["dy"] * largo * (f - 0.5)).astype(np.float32)
        sal = sal + w * cv2.remap(L["tex"], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        tot += w
    sal = sal / tot
    onda = np.sin(2 * math.pi * (L["alto"] / 3.4 - tt * 0.42) + 1.6 * np.sin(1.3 * L["lado"])) ** 3  # pulsos que bajan
    b = 0.35 + 0.65 * L["brillo"]
    g = (0.16 * onda + 0.05 * math.sin(tt * 5.1) * np.sin(3 * L["lado"])) * b
    sube, baja = np.maximum(g, 0), np.maximum(-g, 0)  # lo que se apaga va hacia el naranja, no hacia el gris
    sal = sal * np.dstack([1 + sube - 0.05 * baja, 1 + sube - 1.5 * baja, 1 + 1.2 * sube - 2.6 * baja])
    m = L["m"][..., None]
    return np.clip(L["a"] * (1 - m) + sal * m, 0, 255).astype(np.uint8)


def dibujar(P, fr, L, win, V, ox, tt):
    """Pega la lava viva sobre el cuadro (PIL RGB ya recortado a win) y agrega burbujas y chispas."""
    from PIL import Image, ImageDraw
    W, H = P.W, P.H
    x0, y0, x1, y1 = win
    sx, sy = W / max(1.0, x1 - x0), H / max(1.0, y1 - y0)
    cx0, cy0, cx1, cy1 = L["caja"]
    if cx1 <= x0 or cx0 >= x1 or cy1 <= y0 or cy0 >= y1:
        return fr
    viva = correr(L, tt)
    h, w = viva.shape[:2]
    ks = L["ks"]
    ex0, ey0 = (cx0 - x0) * sx, (cy0 - y0) * sy
    X0, Y0, X1, Y1 = max(0, int(ex0)), max(0, int(ey0)), min(W, int(math.ceil((cx1 - x0) * sx))), min(H, int(math.ceil((cy1 - y0) * sy)))
    if X1 - X0 < 4 or Y1 - Y0 < 4:
        return fr
    M = np.float32([[ks / sx, 0, (X0 + 0.5 - ex0) * ks / sx - 0.5], [0, ks / sy, (Y0 + 0.5 - ey0) * ks / sy - 0.5]])
    fl = cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP
    im = cv2.warpAffine(viva, M, (X1 - X0, Y1 - Y0), flags=fl, borderMode=cv2.BORDER_REPLICATE)
    ma = cv2.warpAffine(L["m"], M, (X1 - X0, Y1 - Y0), flags=fl)
    fr.paste(Image.fromarray(im), (X0, Y0), Image.fromarray((255 * np.clip(ma * 1.5, 0, 1)).astype(np.uint8)))
    d = ImageDraw.Draw(fr, "RGBA")

    def pt(x, y, hh):
        u, v, z = (float(q) for q in V.project((x, y, hh), W, H, ox))
        return (u - x0) * sx, (v - y0) * sy, V.ppu(z, W, H) * sx
    vx, vy, vh = VOLCAN
    r = lambda n, k: (math.sin(n * 127.1 + k * 311.7) * 43758.5453) % 1.0  # noqa: E731
    for k in range(5):  # burbujas: se inflan en la boca y revientan
        f = tt / 1.9 + r(k, 1)
        n, q = int(f) * 17 + k, f % 1.0
        px, py, u = pt(vx - 1.9 + 3.8 * r(n, 2), vy - 2.0, vh + 0.30)
        R = u * (0.13 + 0.15 * r(n, 3)) * min(1, q / 0.75) ** 0.7
        if q < 0.78 and R > 1:  # media burbuja que asoma del borde, sin contorno
            d.pieslice([px - R, py - R, px + R, py + R], 180, 360, fill=(255, 190, 52, 255))
            d.ellipse([px - 0.55 * R, py - 0.74 * R, px - 0.05 * R, py - 0.36 * R], fill=(255, 244, 176, 230))
        elif q < 0.95:  # revienta: tres gotitas
            for j in (-1, 0, 1):
                e = (q - 0.78) / 0.17
                gx, gy, gr = px + j * 1.3 * R * e, py - R * (1.0 + (1.5 - 0.5 * abs(j)) * e * (1.6 - e)), max(1, 0.2 * R)
                d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(255, 196, 60, int(255 * (1 - e))))
    for k in range(16):  # chispas: saltan de la boca y caen apagándose
        f = tt / (1.5 + 0.8 * r(k, 4)) + r(k, 5)
        n, q = int(f) * 29 + k, f % 1.0
        ve, va = 3.2 + 3.0 * r(n, 6), (r(n, 7) - 0.5) * 4.6
        s = 1.6 * q
        px, py, u = pt(vx - 1.5 + 3.0 * r(n, 8) + va * s, vy - 2.2, vh + 0.3 + ve * s - 0.5 * 6.2 * s * s)
        R = max(1.1, u * 0.085 * (1 - 0.5 * q))
        a = 1 - q ** 2
        P._bola_suave(fr, px, py, 3.2 * R, (255, 130, 40), 90 * a)
        d.ellipse([px - R, py - R, px + R, py + R], fill=(255, int(236 - 130 * q), int(120 - 90 * q), int(255 * a)))
    return fr
