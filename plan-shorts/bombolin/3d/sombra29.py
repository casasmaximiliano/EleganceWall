"""Sombra gigante de Zumbi (día 29): dibujada a mano para que se lea «abeja» (alas en gota, antenas con bolita, aguijón y
patitas) y no se parezca a ningún personaje de otros. Sale 3d/sombra29.png: silueta oscura con un borde de luz de linterna."""
import os

import cv2
import numpy as np

W, H, K = 1300, 1100, 2


def dibujar(nombre, sube):
    """sube = grados que levanta las alas."""
    a = np.zeros((H * K, W * K), np.uint8)
    P = lambda x, y: (int(x * K), int(y * K))  # noqa: E731
    cx = W / 2


    def ala(x, y, largo, ancho, ang):
        t = np.linspace(0, 2 * np.pi, 160)
        u = largo * (1 - np.cos(t)) / 2
        v = ancho * np.sin(t) * np.sin(t / 2) ** 1.2
        c, s = np.cos(ang), np.sin(ang)
        cv2.fillPoly(a, [np.stack([(x + u * c - v * s) * K, (y + u * s + v * c) * K], 1).astype(np.int32)], 255, cv2.LINE_AA)


    for s in (-1, 1):
        g = lambda d: np.radians(d if s > 0 else 180 - d)  # noqa: E731
        ala(cx + s * 170, 610, 430, 150, g(-24 - sube))
        ala(cx + s * 170, 690, 330, 115, g(14 - 0.7 * sube))
        pts = np.array([(cx + s * (70 + 95 * t + 70 * t * t), 430 - 270 * t + 60 * t * t) for t in np.linspace(0, 1, 40)])
        cv2.polylines(a, [(pts * K).astype(np.int32)], False, 255, 26 * K, cv2.LINE_AA)
        cv2.circle(a, P(*pts[-1]), 40 * K, 255, -1, cv2.LINE_AA)
        cv2.ellipse(a, P(cx + s * 95, 975), (46 * K, 30 * K), 0, 0, 360, 255, -1, cv2.LINE_AA)
    cv2.ellipse(a, P(cx, 680), (262 * K, 278 * K), 0, 0, 360, 255, -1, cv2.LINE_AA)
    sil = cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    g = cv2.GaussianBlur(cv2.dilate(sil, np.ones((25, 25))), (0, 0), 26)
    g = np.clip(g * 1.15, 0, 1) * 0.72 * (1 - sil)
    raya = np.zeros_like(sil)   # las rayas de abeja, apenas más claras
    for y in (600, 720, 840):
        cv2.ellipse(raya, (int(cx), y - 30), (300, 60), 0, 0, 180, 1, 34, cv2.LINE_AA)
    raya *= sil * ((np.hypot((np.arange(W) - cx) / 262, (np.arange(H)[:, None] - 680) / 278)) < 0.97)
    A = sil * 0.9 + g
    o = np.zeros((H, W, 4), np.float32)
    for i, (n, l_, r) in enumerate(((54, 120, 96), (28, 214, 70), (30, 255, 78))):
        o[..., i] = ((n * (1 - raya) + r * raya) * sil * 0.9 + l_ * g) / np.maximum(A, 1e-4)
    o[..., 3] = A * 255
    o = o[60:1060, 40:1260]   # siempre el mismo recorte: al aletear no salta
    cv2.imwrite(os.path.join(os.path.dirname(os.path.abspath(__file__)), nombre), o.clip(0, 255).astype(np.uint8))


dibujar("sombra29.png", 0)
for k in range(5):
    dibujar(f"sombra29_a{k}.png", 9 * k)
