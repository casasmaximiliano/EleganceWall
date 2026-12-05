"""Busca cuadros sueltos que saltan y vuelven («parpadeos»: la cámara o un personaje cambian 1/60 s y vuelven).

Uso: python3 detectar_saltos.py VIDEO.mp4 [--umbral 1.5] [--desde SEG] [--hasta SEG]

Para cada cuadro n compara n-1 → n (cuánto cambió) y n-1 → n+1 (si volvió a como estaba). Un salto es un cuadro
que cambia mucho y al siguiente vuelve casi igual. «cambio» = % de píxeles (a 192x108, en gris) que cambian más de
40 niveles. Se informan todos los saltos; los que pasan el umbral (por defecto 0,5 %) son GRANDES: se ven a simple
vista. Termina con código 1 si hay saltos grandes (para usarlo antes de subir) y 0 si no.
"""
import argparse
import subprocess
import sys

import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("video")
ap.add_argument("--umbral", type=float, default=0.5, help="%% de píxeles cambiados desde el que un salto es grande")
ap.add_argument("--desde", type=float, default=0.0)
ap.add_argument("--hasta", type=float, default=None)
a = ap.parse_args()
W, H = 192, 108
cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(a.desde)] if a.desde else []) + ["-i", a.video]
if a.hasta is not None:
    cmd += ["-t", str(a.hasta - a.desde)]
cmd += ["-vf", f"scale={W}:{H}", "-pix_fmt", "gray", "-f", "rawvideo", "-"]
p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
fps = 60.0
prev2 = prev = None
i = 0
hits = []
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H:
        break
    f = np.frombuffer(b, np.uint8).astype(np.int16)
    if prev2 is not None:
        m1 = (np.abs(prev - prev2) > 40).mean()
        m02 = (np.abs(f - prev2) > 40).mean()
        if m1 > 0.004 and m02 < m1 * 0.25:
            hits.append((i - 1, m1))
    prev2, prev = prev, f
    i += 1
grandes = 0
for n, m in hits:
    t = a.desde + n / fps
    g = m * 100 >= a.umbral
    grandes += g
    print(f"{int(t // 60)}:{t % 60:05.2f}  cuadro {int(round(t * fps))}  cambio {m * 100:.1f} %"
          f"  {'GRANDE' if g else 'chico'}")
print(f"TOTAL {len(hits)} saltos ({grandes} grandes, umbral {a.umbral} %) en {i} cuadros")
if grandes:
    print("NO SUBIR: hay saltos grandes (parpadeos de cámara o de personajes)")
sys.exit(1 if grandes else 0)
