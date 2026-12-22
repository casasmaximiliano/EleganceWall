"""Miniatura con la plantilla fija del canal (4/12): personaje enorme con emoción, objeto 3D grande,
logo chiquito en una esquina, sello redondo con los minutos y fondo de un color cálido.
Uso: python3 mini_plantilla.py SALIDA.jpg PERSONAJE OBJETO FONDO MINUTOS [PALABRA ...]
(FONDO = nombre de color de thumbs.BG4 o ruta a una vista del mundo 3D, p. ej. $BOMBOLIN_VISTAS/snow_general.png)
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
    if os.path.exists(bg):  # fondo 3D del escenario de la historia (como Sheriff Labrador o Peppa)
        from PIL import ImageEnhance, ImageFilter
        f0 = Image.open(bg).convert("RGBA")
        cielo = Image.new("RGBA", f0.size)
        dc = ImageDraw.Draw(cielo)
        for y in range(f0.height):  # el cielo de las vistas es transparente: degradé celeste
            t = y / f0.height
            dc.line([(0, y), (f0.width, y)], fill=(int(120 + 110 * t), int(190 + 50 * t), 255, 255))
        cielo.alpha_composite(f0)
        f = cielo.convert("RGB")
        _st = T.sticker
        T.sticker = lambda src, px=14, shadow=True: _st(src, 4, shadow)  # en escena, sin borde blanco grueso
        k = max(W / f.width, H / f.height)
        f = f.resize((int(f.width * k), int(f.height * k)), Image.LANCZOS)
        f = f.crop(((f.width - W) // 2, (f.height - H) // 2, (f.width - W) // 2 + W, (f.height - H) // 2 + H))
        f = ImageEnhance.Color(f.filter(ImageFilter.GaussianBlur(3))).enhance(1.3)
        im = f.convert("RGBA")
        T._glow(im, cx, cy, H * 0.40, alpha=90)
    else:
        im = T.radial_bg(bg, cx, cy)
        T._glow(im, cx, cy, H * 0.45)
    alto = int(os.environ.get("MINI_OBJ_ALTO", "0"))
    if alto:  # objeto grande del escenario (el árbol más alto que el personaje)
        T.place_prop(im, obj, W * 0.27, H - alto / 2 - 10, alto, tilt=0)
    else:
        if os.environ.get("MINI_VIENTO"):  # ráfaga de viento detrás del objeto (algo que se vuela)
            T.place_prop(im, "wind", W * 0.12, H * 0.50, 330, tilt=0)
        tilt = float(os.environ.get("MINI_OBJ_TILT", "-4"))
        T.place_prop(im, obj, W * 0.27 if words else W * 0.26, H * 0.62 if words else H * 0.55, 430 if not words else 360, tilt=tilt)
    if who.startswith("guest:"):  # invitado en primer plano («guest:Papá Noel achis»): cabeza y hombros enormes
        g = Image.open(os.path.join(os.environ["BOMBOLIN_GUESTS3D"], who[6:] + "_1.png")).convert("RGBA")
        g = g.crop(g.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox())
        k = float(os.environ.get("MINI_INVITADO_ALTO", "1.6")) * H / g.height
        g = T.sticker(g.resize((int(g.width * k), int(g.height * k)), Image.LANCZOS))[0]
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        capa.paste(g, (int(cx - g.width / 2), int(0.03 * H)))
        im.alpha_composite(capa)
    else:
        spec = tuple(who.split(":")) if ":" in who else who  # «LULA:angry» = Lula enojada
        T.place_char(im, spec, cx, cy, T.FACE_H[who.split(":")[0]] * H * 1.02, tilt=-6)
    if words:
        T.words(im, words, W * 0.27, H * 0.17, 140, maxw=W * 0.48)
    logo = Image.open(os.path.join(os.path.dirname(__file__), "..", "branding", "logo_1080.png")).convert("RGBA")
    logo.thumbnail((170, 170))
    im.alpha_composite(logo, (W - logo.width - 20, H - logo.height - 16))
    sello(im, W - 95, 95, 62, mins)
    T.finish(im).convert("RGB").save(out, quality=92)


if __name__ == "__main__":
    main()
