"""Hoja rápida de caras: python3 probar_caras.py CARPETA [PERSONAJE...] (una fila por personaje; m0 y m1 de cada emoción)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modelos as M
from PIL import Image
F = {"PIPO": lambda m, c: M.bombolin(m, c), "TOTO": lambda m, c: M.toto(m, c), "ZUMBI": lambda m, c: M.zumbi(m, c, 1),
     "ABU": lambda m, c: M.abu(m, c), "LULA": lambda m, c: M.lula(m, c, "calm")}
E = [None, "risa", "miedo", "enojo", "verguenza"]
for w in M.ONLY or list(F):
    H = Image.new("RGB", (320 * 10, 320), (120, 175, 120))
    for i, e in enumerate(E):
        for m in (0, 1):
            M._mats.clear()
            M.EMO = e
            sc = F[w](m, 1 if e == "risa" else 0)
            sc.render.resolution_x = sc.render.resolution_y = 320
            sc.eevee.taa_render_samples = 8
            p = os.path.join(M.OUT, "_t_" + w + ".png")
            M.render(sc, p)
            im = Image.open(p).convert("RGBA")
            H.paste(im, ((i * 2 + m) * 320, 0), im)
    H.save(os.path.join(M.OUT, "caras_" + w + ".jpg"))
