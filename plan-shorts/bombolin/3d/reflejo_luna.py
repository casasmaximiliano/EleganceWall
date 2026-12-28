"""El reflejo de la luna en el arroyo (vista «puente» del bosque de noche): de bola blanca dura a rayitas de luz sobre el agua.
Uso: python3 3d/reflejo_luna.py CARPETA_VISTAS   (después de vistas.py y capa_puente.py)"""
import sys
import cv2, numpy as np
from PIL import Image
b = sys.argv[1] + "/noche_bosque_puente"
X, Y, R = 1676, 1174, 96
for f in (".png", "_sinpuente.png"):
    a = np.asarray(Image.open(b + f)).copy()
    y0, x0 = Y - 170, X - 230
    r = a[y0:Y + 170, x0:X + 230, :3].astype(np.float32)
    yy, xx = np.mgrid[0:r.shape[0], 0:r.shape[1]].astype(np.float32)
    dx, dy = xx - (X - x0), yy - (Y - y0)
    d = np.hypot(dx, dy)
    orilla = (dy > 78 + 0.27 * dx) | (((dx + 126) / 117) ** 2 + ((dy - 111) / 74) ** 2 < 1)
    aro = (d > R + 4) & (d < R + 60) & (r[..., 2] - r[..., 0] > 40) & ~orilla
    M = np.stack([np.ones_like(dx), dx, dy], -1)
    c, *_ = np.linalg.lstsq(M[aro], r[aro], rcond=None)
    m = cv2.GaussianBlur(((d < R) & ~orilla).astype(np.float32), (0, 0), 1.5)[..., None]
    r = r * (1 - m) + (M @ c) * m
    lz = np.zeros(d.shape, np.float32)
    for j, (e, w, h, al) in enumerate([(-66, 24, 3, .4), (-48, 44, 5, .6), (-28, 60, 7, .8), (-5, 68, 8, .95), (17, 56, 7, .8), (37, 42, 5, .55), (54, 26, 3, .35)]):
        ex = (-1) ** j * 8
        lz = np.maximum(lz, al * np.clip(1.25 - ((dx - ex) / w) ** 2 - ((dy - e - 0.1 * (dx - ex)) / h) ** 2, 0, 1))
    lz = cv2.GaussianBlur(lz * ~orilla, (0, 0), 1.8)[..., None] * 0.8
    a[y0:Y + 170, x0:X + 230, :3] = np.clip(r * (1 - lz) + np.array([255, 246, 214]) * lz, 0, 255)
    Image.fromarray(a).save(b + f)
