"""Pedacito de video mudo para mirar un movimiento antes de renderizar el capítulo.
Uso: python3 herramientas/pedacito.py DIA VOCES CACHE SALIDA.mp4 T0 T1 [procesos=4]   (1280x720, 60 cuadros)"""
import os
import subprocess
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "episodios"))
a = sys.argv[1:]
sys.argv = sys.argv[:1]
import taller as T  # noqa: E402

if __name__ == "__main__":
    n, sal, t0, t1, k = int(a[0]), a[3], float(a[4]), float(a[5]), int(a[6]) if len(a) > 6 else 4
    c = [int(60 * (t0 + (t1 - t0) * i / k)) for i in range(k + 1)]
    r = [f"{sal[:-4]}_p{i}.mp4" for i in range(k)]
    for q in r:
        if os.path.exists(q):
            os.remove(q)
    with Pool(k) as p:
        p.map(T._parte_job, [(n, a[1], a[2], c[i], c[i + 1], r[i], 1280, 720) for i in range(k)], chunksize=1)
    open(sal + ".txt", "w").write("".join(f"file '{q}'\n" for q in r))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", sal + ".txt", "-c", "copy", sal], check=True)
    for q in r + [sal + ".txt"]:
        os.remove(q)
    print("LISTO", sal)
