"""La casa de Abu de noche, sin volver a renderizar: lo que se ve por la ventana pasa a noche (cielo azul, luna y estrellas).
Uso: python3 3d/ventana_noche.py CARPETA_VISTAS [TEMA=casaabu] [NUEVO=casaabu_luna] [PARED=10]
Crea NUEVO_<vista>.png/_z.png/.json a partir de TEMA_<vista>; con la profundidad sabe qué píxeles están del otro lado de la
pared (y > PARED en el mundo). Correrlo de nuevo cada vez que cambien las vistas de TEMA."""
import glob
import json
import math
import os
import shutil
import sys

import cv2
import numpy as np


def rot(e):
    cx, sx, cy, sy, cz, sz = (f(a) for a in e for f in (math.cos, math.sin))
    return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])


def mundo(c, z, W, H):
    k = c["camara"]
    R, f, sh, mx = rot(k["rot_euler"]), k["lens_mm"] / k["sensor_w_mm"] * max(W, H), k["shift"], max(W, H)
    u, v = np.meshgrid(np.arange(W) + 0.5, np.arange(H) + 0.5)
    a, b = (u - W / 2 - sh[0] * mx) / f, -(v - H / 2 + sh[1] * mx) / f
    d = a[..., None] * R[:, 0] + b[..., None] * R[:, 1] - R[:, 2]
    return np.array(k["loc"]) + d * z[..., None], d


def main():
    car, tema, nuevo, pared = (sys.argv[1:] + ["casaabu", "casaabu_luna", "10"][len(sys.argv) - 2:])[:4]
    for j in sorted(glob.glob(f"{car}/{tema}_*.json")):
        c = json.load(open(j))
        if c["tema"] != tema:
            continue
        b = j[:-5]
        n = f"{car}/{nuevo}_{os.path.basename(b)[len(tema) + 1:]}"
        im = cv2.imread(b + ".png", cv2.IMREAD_UNCHANGED).astype(np.float32)
        z = cv2.imread(b + "_z.png", cv2.IMREAD_UNCHANGED)
        H, W = z.shape[:2]
        z = c["near"] + z.astype(np.float64) / 65535 * (c["far"] - c["near"])
        P, d = mundo(c, z, W, H)
        fuera = P[..., 1] > float(pared)
        m = cv2.GaussianBlur(fuera.astype(np.float32), (0, 0), 0.8)[..., None]
        bgr = im[..., :3]
        cielo = fuera & (bgr[..., 0] > 215) & (bgr[..., 0] > bgr[..., 2] + 60)
        cm = cv2.GaussianBlur(cielo.astype(np.float32), (0, 0), 0.9)[..., None]
        # dirección de la vista: el cielo es el mismo desde todas las cámaras
        az, el = np.arctan2(d[..., 0], d[..., 1]), np.arctan2(d[..., 2], np.hypot(d[..., 0], d[..., 1]))
        g = np.clip((el - 0.0) / 0.25, 0, 1)[..., None]
        noche = (1 - g) * np.array([150, 78, 92.0]) + g * np.array([104, 40, 30.0])
        rng = np.random.default_rng(7)
        for a0, e0, r in zip(rng.uniform(-1.2, 1.2, 420), rng.uniform(0.0, 0.5, 420), rng.uniform(0.0007, 0.0016, 420)):
            x = np.array([math.sin(a0) * math.cos(e0), math.cos(a0) * math.cos(e0), math.sin(e0)])
            R, k = rot(c["camara"]["rot_euler"]), c["camara"]
            w = -(x @ R[:, 2])
            if w < 0.1:
                continue
            f = k["lens_mm"] / k["sensor_w_mm"] * max(W, H)
            u, v = W / 2 + f * (x @ R[:, 0]) / w + k["shift"][0] * max(W, H), H / 2 - f * (x @ R[:, 1]) / w - k["shift"][1] * max(W, H)
            if 0 <= u < W and 0 <= v < H:
                cv2.circle(noche, (int(u * 8), int(v * 8)), int(r * f * 8 + 6), (255, 244, 226), -1, cv2.LINE_AA, 3)
        afuera = bgr * np.array([0.62, 0.36, 0.30]) + np.array([26, 10, 6])
        afuera = afuera * (1 - cm) + noche * cm
        im[..., :3] = bgr * (1 - m) + afuera * m
        cv2.imwrite(n + ".png", np.clip(im, 0, 255).astype(np.uint8))
        shutil.copy(b + "_z.png", n + "_z.png")
        c["tema"] = nuevo
        json.dump(c, open(n + ".json", "w"), ensure_ascii=False)
        print(n, f"afuera {fuera.mean():.3f} cielo {cielo.mean():.3f}")


main()
