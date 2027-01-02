"""Busca caras cuya boca cerrada (m0) y abierta (m1) están en lugares distintos (al hablar, la boca «saltaría»).
Uso: python3 herramientas/bocas_en_su_lugar.py CARPETA_RIG [HOJA.jpg]
Compara m0 con m1: lo que cambia entre las dos es la boca. Si son dos manchas separadas, avisa.
(2/1/2027: a Lula asustada, de costado, la boca le quedaba debajo del cachete.)"""
import glob
import os
import sys

import cv2
import numpy as np
from PIL import Image

rig = sys.argv[1]
malas = []
fs = sorted(f for f in glob.glob(rig + "/*/**/*_m0_c0.png", recursive=True) if "/hd/" not in f)
n = 0
for f in fs:
    g = f.replace("_m0_", "_m1_")
    if not os.path.exists(g):
        continue
    a, b = (np.asarray(Image.open(x).convert("RGBA").resize((600, 600))).astype(int) for x in (f, g))
    if a.shape != b.shape:
        continue
    n += 1
    d = (np.abs(a - b).max(-1) > 60).astype(np.uint8)
    d = cv2.dilate(d, np.ones((9, 9), np.uint8))
    k, _, st, ce = cv2.connectedComponentsWithStats(d)
    g2 = [i for i in range(1, k) if st[i, 4] > 250]
    if len(g2) > 1:
        sep = max(abs(ce[i][0] - ce[j][0]) + abs(ce[i][1] - ce[j][1]) for i in g2 for j in g2)
        if sep > 30:
            malas.append((sep, f))
malas.sort(reverse=True)
for s, f in malas:
    print(f"REVISAR {s:4.0f} px  {os.path.relpath(f, rig)}")
print(f"{n} caras comparadas, {len(malas)} para revisar")
if len(sys.argv) > 2 and malas:
    im = Image.new("RGB", (4 * 480, 260 * ((min(len(malas), 24) + 1) // 2)), (150, 170, 200))
    for i, (_, f) in enumerate(malas[:24]):
        for j, x in enumerate((f, f.replace("_m0_", "_m1_"))):
            q = Image.open(x).convert("RGBA")
            q = q.crop(q.getbbox())
            q.thumbnail((470, 250))
            im.paste(q, (480 * (2 * (i % 2) + j), 260 * (i // 2)), q)
    im.save(sys.argv[2])
