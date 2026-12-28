"""Números gigantes con relieve en el cielo para una cuenta regresiva: cada número salta justo cuando se dice.
Se activa solo si la frase tiene nada más que números («¡DIEZ! ¡NUEVE! ¡OCHO!»). Uso: numeros.pintar(P, fr, ev, tt, sr)."""
import re
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFilter, ImageFont

NUM = dict(diez=10, nueve=9, ocho=8, siete=7, seis=6, cinco=5, cuatro=4, tres=3, dos=2, uno=1)
COL = [((255, 214, 60), (214, 130, 20)), ((255, 122, 170), (190, 48, 110)), ((110, 214, 255), (30, 118, 196)), ((150, 232, 120), (52, 150, 62)), ((196, 150, 255), (112, 66, 196))]


def lista(texto):
    """[números] si la frase es solo una cuenta de 3 o más; si no, []."""
    p = re.findall(r"[a-záéíóúñü]+", texto.lower())
    return [NUM[x] for x in p] if len(p) >= 3 and all(x in NUM for x in p) else []


@lru_cache(maxsize=24)
def _cartel(n, alto, fuente):
    f = ImageFont.truetype(fuente, alto)
    cara, lado = COL[n % len(COL)]
    e, prof = max(4, alto // 22), max(6, alto // 9)
    l, t, r, b = f.getbbox(str(n), stroke_width=e)
    im = Image.new("RGBA", (r - l + prof + 4 * e, b - t + prof + 4 * e))
    d = ImageDraw.Draw(im)
    ox, oy = 2 * e - l, 2 * e - t
    for k in range(prof, 0, -1):  # el grosor, hacia abajo y a la derecha
        d.text((ox + 0.5 * k, oy + k), str(n), font=f, fill=lado + (255,), stroke_width=e, stroke_fill=lado + (255,))
    d.text((ox, oy), str(n), font=f, fill=cara + (255,), stroke_width=e, stroke_fill=(255, 255, 255, 255))
    m = Image.new("L", im.size)
    ImageDraw.Draw(m).text((ox, oy), str(n), font=f, fill=255)
    luz = Image.new("L", im.size)  # brillo suave arriba a la izquierda
    ImageDraw.Draw(luz).text((ox - e * 0.7, oy - e * 0.9), str(n), font=f, fill=255)
    from PIL import ImageChops
    borde = ImageChops.subtract(m, luz).filter(ImageFilter.GaussianBlur(e * 0.5))
    im.paste(Image.new("RGBA", im.size, lado + (255,)), (0, 0), borde.point(lambda v: v // 2))
    return im


def pintar(W, H, fr, ev, tt, sr, fuente):
    ns = lista(ev["text"])
    if not ns:
        return fr
    dur = len(ev["a"]) / sr
    u = (tt - ev["t"]) / max(0.1, dur) * len(ns)
    if u < 0 or tt > ev["t"] + dur + 0.12:
        return fr
    k = min(len(ns) - 1, int(u))
    ph = (tt - ev["t"]) - k * dur / len(ns)
    esc = 0.55 + 0.45 * min(1, ph / 0.09) + (0.14 * max(0, 1 - abs(ph - 0.12) / 0.07))
    c = _cartel(ns[k], int((0.34 if W > H else 0.2) * H), fuente)
    c = c.resize((max(1, int(c.width * esc)), max(1, int(c.height * esc))), Image.BICUBIC)
    base = fr.convert("RGBA")
    base.alpha_composite(c, (int(W / 2 - c.width / 2), max(0, int(0.22 * H - c.height / 2))))
    return base.convert("RGB")
