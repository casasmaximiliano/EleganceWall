"""Bombolín estornudando en el codo (día 26): el brazo derecho cruza la cara y tapa la nariz y la boca.
Salida: PIPO-codo_<boca>_<ojos>.png (variante: dict(mode="variant", who="PIPO", name="codo")).
Uso: python3 poses26.py CARPETA_SALIDA"""
import os

import bpy

import modelos as M
from modelos import mat, sphere
from invitados import chain, bez


def main():
    for m, c in ((0, 0), (0, 1), (1, 0), (1, 1)):
        p = os.path.join(M.OUT, f"PIPO-codo_{m}_{c}.png")
        if os.path.exists(p):
            continue
        M._mats.clear()
        sc = M.bombolin(0, 1 if m == 0 else c)
        G = mat("pipo", (70, 215, 150), 0.5, sss=0.05)
        for o in list(bpy.data.objects):
            if o.name.startswith("arm") and o.location.x > 0:
                bpy.data.objects.remove(o, do_unlink=True)
        chain(bez((0.5, -0.12, 0.86), (0.72, -0.62, 0.9), (0.42, -0.86, 1.2)), lambda u: 0.15, G, name="brazo")
        chain(bez((0.42, -0.86, 1.2), (0.1, -0.96, 1.26), (-0.3, -0.8, 1.3)), lambda u: 0.15 - 0.01 * u, G, name="brazo")
        sphere((-0.34, -0.78, 1.3), (0.15, 0.13, 0.14), G, name="brazo")
        if os.environ.get("PRUEBA"):
            sc.render.resolution_x = sc.render.resolution_y = 450
            sc.eevee.taa_render_samples = 8
        M.render(sc, p)
        print("OK", p, flush=True)


main()
