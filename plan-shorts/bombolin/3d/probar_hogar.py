"""Prueba rápida de las habitaciones con vida (hogar.py) sin armar un episodio.
Uso: probar_hogar.py SALIDA.jpg tema_vista [tema_vista ...]     -> una fila por vista: t = 0 y 2 instantes más
     probar_hogar.py SALIDA.mp4 tema_vista segundos [x0 y0 x1 y1 en 0..1]   -> video"""
import os
import subprocess
import sys
import time

import numpy as np
from PIL import Image, ImageEnhance

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "episodios"))
import episode as E  # noqa: E402
import hogar  # noqa: E402
import mundo  # noqa: E402

W, H = 1920, 1080


class F:  # lo mínimo del episodio que usa _bola_suave
    pass


def abrir(n):
    tema, vn = n.rsplit("_", 1)
    V = mundo.Vista(os.path.join(mundo.VISTAS_DIR, n + ".json"))
    im = Image.new("RGBA", (W, H), (150, 208, 255, 255))
    im.alpha_composite(V.color(W, H, 0))
    im = ImageEnhance.Color(im.convert("RGB")).enhance(1.12)
    t = time.time()
    h = hogar.Hogar(V, tema, im, W, H, 0)
    print(n, "preparar %.1f s" % (time.time() - t), "sol:", h.Bl is not None, "cortinas:", len(h.cor), "afuera:", h.af is not None)
    f = F(); f.W, f.H = W, H
    return h, im, f


def cuadro(h, im, f, tt):
    a = Image.fromarray(h.fondo(np.array(im), (0, 0), tt))
    h.brillos(lambda *q: E.Painter._bola_suave(f, a, *q), lambda x, y: (x, y, 1.0), tt)
    return a


if __name__ == "__main__":
    out = sys.argv[1]
    if out.endswith(".mp4"):
        h, im, f = abrir(sys.argv[2])
        c = [float(v) for v in sys.argv[4:8]] or [0, 0, 1, 1]
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1280x720", "-r", "30", "-i", "-",
                              "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        t = time.time()
        n = int(float(sys.argv[3]) * 30)
        for k in range(n):
            a = cuadro(h, im, f, k / 30)
            a = a.crop((int(c[0] * W), int(c[1] * H), int(c[2] * W), int(c[3] * H))).resize((1280, 720), Image.LANCZOS)
            p.stdin.write(a.tobytes())
        p.stdin.close(); p.wait()
        print("%.0f ms por cuadro" % ((time.time() - t) / n * 1000))
    else:
        filas = sys.argv[2:]
        hoja = Image.new("RGB", (3 * 800, 450 * len(filas)))
        for j, n in enumerate(filas):
            h, im, f = abrir(n)
            for i, tt in enumerate((None, 2.0, 11.4)):
                a = im if tt is None else cuadro(h, im, f, tt)
                hoja.paste(a.resize((800, 450), Image.LANCZOS), (800 * i, 450 * j))
        hoja.save(out, quality=90)
