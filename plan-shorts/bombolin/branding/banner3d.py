"""Banner de YouTube 3D (desde el 10/12/2026): los personajes 3D de ahora sobre el jardín del mundo 3D.

Uso: python3 banner3d.py SALIDA.jpg [VISTA.png]
Usa los sprites de BOMBOLIN_SPRITES3D (sp3d_v3) y, de fondo, la vista general del jardín (BOMBOLIN_VISTAS).
Zona segura de YouTube: 1546x423 en el centro de 2560x1440 (lo único que se ve en el celular).
"""
import os
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
F700 = os.path.join(HERE, "fonts", "fredoka-latin-700-normal.woff")
F600 = os.path.join(HERE, "fonts", "fredoka-latin-600-normal.woff")
INK = (40, 40, 70)
GREEN = (60, 175, 110)
RAINBOW = [(255, 95, 95), (255, 170, 60), (255, 225, 80), (110, 205, 110), (90, 160, 255), (170, 115, 230)]
W, H = 2560, 1440
SX0, SY0, SX1, SY1 = (W - 1546) // 2, (H - 423) // 2, (W + 1546) // 2, (H + 423) // 2


def fondo(vista):
    f0 = Image.open(vista).convert("RGBA")
    cielo = Image.new("RGBA", f0.size)
    dc = ImageDraw.Draw(cielo)
    for y in range(f0.height):  # el cielo de las vistas es transparente
        t = y / f0.height
        dc.line([(0, y), (f0.width, y)], fill=(int(120 + 110 * t), int(190 + 50 * t), 255, 255))
    cielo.alpha_composite(f0)
    k = max(W / cielo.width, H / cielo.height)
    f = cielo.resize((int(cielo.width * k), int(cielo.height * k)), Image.LANCZOS)
    f = f.crop(((f.width - W) // 2, (f.height - H) // 2, (f.width - W) // 2 + W, (f.height - H) // 2 + H))
    f = ImageEnhance.Color(f.convert("RGB").filter(ImageFilter.GaussianBlur(4))).enhance(1.25)
    return f.convert("RGBA")


def sprite(name, h):
    d = os.environ["BOMBOLIN_SPRITES3D"]
    im = Image.open(os.path.join(d, name + ".png")).convert("RGBA")
    im = im.crop(im.getbbox())
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


def sombra(im, cx, base, w):
    s = Image.new("RGBA", (int(w), int(w * 0.22)), (0, 0, 0, 0))
    ImageDraw.Draw(s).ellipse([0, 0, s.width - 1, s.height - 1], fill=(20, 60, 20, 90))
    s = s.filter(ImageFilter.GaussianBlur(10))
    im.alpha_composite(s, (int(cx - s.width / 2), int(base - s.height / 2)))


def main():
    out = sys.argv[1]
    vista = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.environ["BOMBOLIN_VISTAS"], "meadow_general.png")
    im = fondo(vista)
    d = ImageDraw.Draw(im, "RGBA")
    for i, c in enumerate(RAINBOW):  # arcoíris detrás de la placa
        d.arc([300 + i * 30, 230 + i * 30, W - 300 - i * 30, 3000 - i * 30], 180, 360, fill=c + (170,), width=30)
    # placa blanca con el nombre
    d.rounded_rectangle([SX0 + 300, SY0 + 18, SX1 - 300, SY1 - 18], 60, fill=(255, 255, 255, 232),
                        outline=(255, 255, 255, 255), width=6)
    f1 = ImageFont.truetype(F700, 118)
    t0, t1 = "Bombolín", " y sus amigos"
    while d.textlength(t0 + t1, font=f1) > 880:
        f1 = ImageFont.truetype(F700, f1.size - 4)
    tw = d.textlength(t0 + t1, font=f1)
    x, y = W / 2 - tw / 2, SY0 + 125
    d.text((x, y), t0, font=f1, fill=GREEN, anchor="lm", stroke_width=6, stroke_fill=(255, 255, 255))
    d.text((x + d.textlength(t0, font=f1), y), t1, font=f1, fill=(70, 120, 220), anchor="lm",
           stroke_width=6, stroke_fill=(255, 255, 255))
    d.text((W / 2, SY0 + 238), "Aventuras y canciones sobre emociones y rutinas", font=ImageFont.truetype(F600, 36),
           fill=INK, anchor="mm")
    f3 = ImageFont.truetype(F700, 44)
    pill = "¡Un episodio nuevo cada día!"
    pw = d.textlength(pill, font=f3) + 90
    d.rounded_rectangle([W / 2 - pw / 2, SY0 + 292, W / 2 + pw / 2, SY0 + 372], 40, fill=(255, 110, 140))
    d.text((W / 2, SY0 + 332), pill, font=f3, fill=(255, 255, 255), anchor="mm")
    # personajes 3D: Bombolín y Toto dentro de la zona segura; los demás en la zona de PC y TV
    for name, cx, base, h in [("ABU_0_0", SX0 - 230, SY1 + 230, 400), ("ZUMBI_0_0_0", SX0 - 250, SY0 + 10, 230),
                              ("LULA_happy_0_0", SX1 + 330, SY0 + 120, 250), ("PIPO_0_0", SX0 + 150, SY1 + 10, 380),
                              ("TOTO_0_0", SX1 - 150, SY1 + 10, 320)]:
        sp = sprite(name, h)
        if not name.startswith(("LULA", "ZUMBI")):
            sombra(im, cx, base - 8, sp.width * 0.8)
        im.alpha_composite(sp, (int(cx - sp.width / 2), int(base - sp.height)))
    im.convert("RGB").save(out, quality=93)
    # vista previa con la zona segura marcada (solo para revisar)
    pv = im.copy()
    ImageDraw.Draw(pv).rectangle([SX0, SY0, SX1, SY1], outline=(255, 0, 0, 255), width=6)
    pv.convert("RGB").resize((1280, 720)).save(out.replace(".jpg", "_zona.jpg"), quality=85)


if __name__ == "__main__":
    main()
