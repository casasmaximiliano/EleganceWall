"""Miniatura de la recopilación semanal (6/12): la plantilla del canal (fondo 3D, sin texto, sello «N MIN»)
con varios protagonistas de la semana juntos, para que se lea «muchas aventuras».
Uso: python3 mini_recop.py SALIDA.jpg FONDO.png MINUTOS"""
import os
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import thumbs as T  # noqa: E402
from mini_plantilla import sello  # noqa: E402


def main():
    out, bg, mins = sys.argv[1:4]
    W, H = T.W, T.H
    f0 = Image.open(bg).convert("RGBA")
    cielo = Image.new("RGBA", f0.size)
    dc = ImageDraw.Draw(cielo)
    for y in range(f0.height):
        t = y / f0.height
        dc.line([(0, y), (f0.width, y)], fill=(int(120 + 110 * t), int(190 + 50 * t), 255, 255))
    cielo.alpha_composite(f0)
    f = cielo.convert("RGB")
    _st = T.sticker
    T.sticker = lambda src, px=14, shadow=True: _st(src, 4, shadow)
    k = max(W / f.width, H / f.height)
    f = f.resize((int(f.width * k), int(f.height * k)), Image.LANCZOS)
    f = f.crop(((f.width - W) // 2, (f.height - H) // 2, (f.width - W) // 2 + W, (f.height - H) // 2 + H))
    im = ImageEnhance.Color(f.filter(ImageFilter.GaussianBlur(3))).enhance(1.3).convert("RGBA")
    T._glow(im, W * 0.55, H * 0.5, H * 0.45, alpha=90)
    T.place_prop(im, "🦌", W * 0.17, H * 0.58, 520, tilt=-4)      # Ramito
    T.place_char(im, "TOTO", W * 0.84, H * 0.62, T.FACE_H["TOTO"] * H * 0.62, tilt=8)
    T.place_char(im, "PIPO", W * 0.50, H * 0.45, T.FACE_H["PIPO"] * H * 0.95, tilt=-5)
    T.place_prop(im, "🐧", W * 0.33, H * 0.80, 300, tilt=6)       # pingüino
    logo = Image.open(os.path.join(os.path.dirname(__file__), "..", "branding", "logo_1080.png")).convert("RGBA")
    logo.thumbnail((170, 170))
    im.alpha_composite(logo, (W - logo.width - 20, H - logo.height - 16))
    sello(im, W - 95, 95, 62, mins)
    T.finish(im).convert("RGB").save(out, quality=92)


if __name__ == "__main__":
    main()
