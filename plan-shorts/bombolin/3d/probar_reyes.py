"""Pruebas rápidas de los invitados de Reyes. Uso: python3 probar_reyes.py SALIDA.png RES "Nombre|boca|emo|giro" ...   (giro en grados, opcional)"""
import os
import sys
import time

sal, res, pedidos = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
sys.argv = [sys.argv[0], "/tmp/claude-0/s/127443299000/scratchpad/prueba39"]
import invitados as I  # noqa: E402
import modelos as M  # noqa: E402
from PIL import Image  # noqa: E402
from rosaura import girar  # noqa: E402
import invitados39  # noqa: E402,F401
import bpy  # noqa: E402

cols = min(4, len(pedidos))
W = Image.new("RGB", (cols * res, (len(pedidos) + cols - 1) // cols * res), (150, 205, 245))
for i, p in enumerate(pedidos):
    n, b, e, g = (p.split("|") + ["", "", ""])[:4]
    t = time.time()
    M.EMO = e or None
    sc = I.ANIMALS[n](int(b or 0))
    if g:
        for o in [q for q in sc.objects if q.type in ("LIGHT", "CAMERA")]:
            bpy.data.objects.remove(o, do_unlink=True)
        girar([o for o in sc.objects if o.type in ("MESH", "CURVE")], float(g))
        I.frame(sc)
    sc.render.resolution_x = sc.render.resolution_y = res
    sc.eevee.taa_render_samples = 8
    t1 = time.time()
    M.render(sc, sal + ".tmp.png")
    im = Image.open(sal + ".tmp.png").convert("RGBA")
    W.paste(im, (i % cols * res, i // cols * res), im)
    print("OK", p, "armar %.1f render %.1f objetos %d" % (t1 - t, time.time() - t1, len(sc.objects)), flush=True)
W.save(sal)
