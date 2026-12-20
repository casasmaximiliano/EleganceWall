"""Miniatura de la recopilación semanal (6/12): la plantilla del canal (fondo 3D, sin texto, sello «N MIN»)
con varios protagonistas de la semana juntos, para que se lea «muchas aventuras».
Uso: python3 mini_recop.py SALIDA.jpg FONDO.png MINUTOS [SEMANA]  (SEMANA 2 = días 12 a 17, 3 = días 19 a 23)"""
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
    if len(sys.argv) > 4 and sys.argv[4] == "canciones":  # recopilación de canciones (16/12): todos cantan
        T.place_prop(im, "music_notes", W * 0.14, H * 0.30, 330, tilt=-8)
        T.place_prop(im, "snowman", W * 0.11, H * 0.70, 380, tilt=-3)
        T.place_char(im, ("LULA", "happy"), W * 0.30, H * 0.30, T.FACE_H["LULA"] * H * 0.5, tilt=-6)
        T.place_char(im, "TOTO", W * 0.80, H * 0.62, T.FACE_H["TOTO"] * H * 0.6, tilt=8)
        T.place_prop(im, "gift", W * 0.66, H * 0.84, 220, tilt=6)
        T.place_char(im, "PIPO", W * 0.50, H * 0.47, T.FACE_H["PIPO"] * H * 0.95, tilt=-5)
        T.place_prop(im, "microphone", W * 0.33, H * 0.80, 260, tilt=-10)
    elif len(sys.argv) > 4 and sys.argv[4] == "2":  # semana 2: ordenar, esperar, compartir, enojo, figurita, jarrón
        T.place_prop(im, "flower_magic", W * 0.10, H * 0.55, 430, tilt=-3)
        T.place_char(im, ("LULA", "angry"), W * 0.24, H * 0.30, T.FACE_H["LULA"] * H * 0.55, tilt=-6)
        T.place_char(im, "TOTO", W * 0.80, H * 0.60, T.FACE_H["TOTO"] * H * 0.62, tilt=8)
        T.place_prop(im, "vase_fixed", W * 0.69, H * 0.80, 300, tilt=-4)
        T.place_char(im, "PIPO", W * 0.50, H * 0.45, T.FACE_H["PIPO"] * H * 0.95, tilt=-5)
        T.place_prop(im, "ball", W * 0.32, H * 0.82, 250, tilt=6)
    elif len(sys.argv) > 4 and sys.argv[4] == "3":  # semana 3 (días 19 a 23): Navidad
        T.place_prop(im, "snowman", W * 0.10, H * 0.55, 440, tilt=-3)
        T.place_prop(im, "guest:Reno", W * 0.27, H * 0.34, 330, tilt=-6)
        T.place_char(im, "TOTO", W * 0.81, H * 0.60, T.FACE_H["TOTO"] * H * 0.62, tilt=8)
        T.place_prop(im, "gift", W * 0.67, H * 0.84, 230, tilt=6)
        T.place_char(im, "PIPO", W * 0.50, H * 0.46, T.FACE_H["PIPO"] * H * 0.95, tilt=-5)
        T.place_prop(im, "guest:Jengibrito", W * 0.31, H * 0.78, 290, tilt=8)
    else:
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
