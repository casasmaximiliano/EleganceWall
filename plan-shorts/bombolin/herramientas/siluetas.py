"""Siluetas para las adivinanzas de sombras: el dibujo 3D de un invitado, todo de un color oscuro y con un borde de luz.
Uso: python3 herramientas/siluetas.py GUESTS3D OBJ3D "Rorro" "Tricerátops" …   -> OBJ3D/sil_Rorro.png (rápido, sin Blender; se rehace siempre)"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter


def silueta(g, o, n):
    im = Image.open(os.path.join(g, n + "_0.png")).convert("RGBA")
    a = im.getchannel("A")
    w, h = im.size
    alto = np.linspace(0, 1, h)[:, None]
    base = np.stack([np.repeat(c0 + (c1 - c0) * alto, w, 1) for c0, c1 in ((74, 40), (52, 28), (128, 78))], -1)
    adentro = np.asarray(a.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(max(2, w / 90))), float) / 255
    luz = np.clip(1 - adentro, 0, 1)[..., None] * 0.9          # filo claro alrededor: se separa del fondo
    rgb = base * (1 - luz) + np.array([176, 150, 255.]) * luz
    out = Image.fromarray(np.dstack([rgb, np.asarray(a, float)]).clip(0, 255).astype("uint8"), "RGBA").crop(a.getbbox())
    p = os.path.join(o, "sil_" + n.replace(" ", "_") + ".png")
    out.save(p)
    print("OK", p, out.size)


if __name__ == "__main__":
    for n in sys.argv[3:]:
        silueta(sys.argv[1], sys.argv[2], n)
