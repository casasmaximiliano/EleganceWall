"""Miniatura del día 12 «¡Toto no quiere ordenar!» (plantilla del canal: fondo 3D, sin texto, sello «N MIN»):
Toto enorme y sorprendido en medio de una montaña de juguetes del cuarto, y la cometa perdida asomando.
Uso: python3 mini_lio.py SALIDA.jpg FONDO.png MINUTOS"""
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
    T._glow(im, W * 0.52, H * 0.45, H * 0.45, alpha=90)
    # la cometa perdida asoma arriba a la izquierda (la promesa del título)
    T.place_prop(im, "🪁", W * 0.16, H * 0.30, 330, tilt=-18)
    # Toto enorme con la boca abierta, medio tapado por la montaña de juguetes
    T.place_char(im, "TOTO", W * 0.52, H * 0.40, T.FACE_H["TOTO"] * H * 0.95, tilt=-6)
    for em, x, y, s, r in (("🎸", 0.30, 0.80, 330, 22), ("🧸", 0.71, 0.78, 320, -10), ("🚗", 0.46, 0.90, 270, 6),
                           ("🧦", 0.62, 0.92, 220, -20), ("🎲", 0.20, 0.92, 200, 0)):
        T.place_prop(im, em, W * x, H * y, s, tilt=r)
    logo = Image.open(os.path.join(os.path.dirname(__file__), "..", "branding", "logo_1080.png")).convert("RGBA")
    logo.thumbnail((170, 170))
    im.alpha_composite(logo, (W - logo.width - 20, H - logo.height - 16))
    sello(im, W - 95, 95, 62, mins)
    T.finish(im).convert("RGB").save(out, quality=92)


if __name__ == "__main__":
    main()
