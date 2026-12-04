"""Miniatura con la plantilla fija del canal (4/12): personaje enorme con emoción, objeto 3D grande,
logo chiquito en una esquina, sello redondo con los minutos y fondo de un color cálido.
Uso: python3 mini_plantilla.py SALIDA.jpg PERSONAJE OBJETO FONDO MINUTOS [PALABRA ...]
Sin palabras = versión sin texto (como ¿Dónde está Chicky?)."""
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import thumbs as T  # noqa: E402


def sello(im, cx, cy, r, mins):
    d = ImageDraw.Draw(im)
    d.ellipse([cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8], fill=(255, 255, 255))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(235, 40, 70))
    f1 = T.B.font(T.B.F700, int(r * 0.95))
    f2 = T.B.font(T.B.F700, int(r * 0.42))
    d.text((cx, cy - r * 0.12), str(mins), font=f1, fill="white", anchor="mm")
    d.text((cx, cy + r * 0.52), "MIN", font=f2, fill="white", anchor="mm")


def main():
    out, who, obj, bg, mins = sys.argv[1:6]
    words = sys.argv[6:]
    W, H = T.W, T.H
    cx, cy = W * 0.64, H * 0.46
    im = T.radial_bg(bg, cx, cy)
    T._glow(im, cx, cy, H * 0.45)
    T.place_prop(im, obj, W * 0.27 if words else W * 0.26, H * 0.62 if words else H * 0.55, 430 if not words else 360, tilt=-4)
    T.place_char(im, who, cx, cy, T.FACE_H[who.split(":")[0]] * H * 1.02, tilt=-6)
    if words:
        T.words(im, words, W * 0.27, H * 0.17, 140, maxw=W * 0.48)
    logo = Image.open(os.path.join(os.path.dirname(__file__), "..", "branding", "logo_1080.png")).convert("RGBA")
    logo.thumbnail((170, 170))
    im.alpha_composite(logo, (W - logo.width - 20, H - logo.height - 16))
    sello(im, W - 95, 95, 62, mins)
    T.finish(im).convert("RGB").save(out, quality=92)


if __name__ == "__main__":
    main()
