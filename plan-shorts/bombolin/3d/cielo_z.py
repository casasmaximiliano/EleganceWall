"""Profundidad del cielo al día: al cambiar las nubes de un fondo, el piso conserva la profundidad vieja (los personajes quedan donde están),
pero el cielo tiene que llevar la nueva; si no, las nubes de antes quedan como manchas oscuras delante de los fuegos artificiales.
Uso: python3 cielo_z.py VISTAS_VIEJAS TRABAJO VISTAS_NUEVAS [nombre …]   (toma _z.png de las dos primeras y escribe en la tercera)"""
import glob, os, sys
import numpy as np
from PIL import Image


def unir(vieja, nueva, sale):
    a, b = (np.asarray(Image.open(p)).astype(np.int32) for p in (vieja, nueva))
    if a.shape != b.shape:
        return None
    lejos = (a > 14000) & (b > 14000)                       # a más de ~25 m: nada de lo que pisan los personajes
    cambia = lejos & (np.abs(a - b) > 0.04 * np.maximum(a, b))
    # un borde de 2 px alrededor de lo que cambió, para que no quede el filo de la nube vieja
    m = cambia.copy()
    for dy, dx in ((0, 2), (0, -2), (2, 0), (-2, 0)):
        m |= np.roll(cambia, (dy, dx), (0, 1))
    m &= lejos
    Image.fromarray(np.where(m, b, a).astype(np.uint16)).save(sale)
    return m.mean()


if __name__ == "__main__":
    V, T, N = sys.argv[1:4]
    for p in sorted(glob.glob(os.path.join(T, "*_z.png"))):
        n = os.path.basename(p)
        if (sys.argv[4:] and n[:-6] not in sys.argv[4:]) or not os.path.exists(os.path.join(V, n)) or not os.path.exists(os.path.join(N, n)):
            continue
        r = unir(os.path.join(V, n), p, os.path.join(N, n))
        print(n, "sin tocar (otro tamaño)" if r is None else f"{100 * r:.1f} % del cuadro")
