"""Gotas de lluvia con forma de gota: punta fina arriba, panza redonda, brillo y borde más oscuro (2/1/2027)."""
import math
from functools import lru_cache

from PIL import Image, ImageDraw


@lru_cache(maxsize=256)
def gota(alto, col=(120, 195, 255), alfa=10):
    """Imagen de una gota de `alto` px; alfa de 0 a 10 (para que se apague de a poco)."""
    k, h = 4, max(6, int(alto)) * 4
    r = 0.27 * h
    w = int(2 * r) + 2 * k
    im = Image.new("RGBA", (w, h + k), (*col, 0))
    d = ImageDraw.Draw(im)
    cx, cy = w / 2, h - r
    borde = [(cx + r * (math.sin(a) * math.sin(a / 2) ** 1.6), cy + (r * -math.cos(a) if a > math.pi / 2 and a < 1.5 * math.pi else -math.cos(a) * (h - r)))
             for a in [i * math.pi / 40 for i in range(81)]]
    osc = tuple(int(c * 0.72) for c in col)
    cla = tuple(int(c + (255 - c) * 0.45) for c in col)
    d.polygon(borde, fill=(*osc, 235))
    d.polygon([(cx + (x - cx) * 0.78 - 0.04 * r, cy + (y - cy) * 0.84) for x, y in borde], fill=(*col, 240))
    d.ellipse([cx - 0.62 * r, cy - 0.45 * r, cx + 0.35 * r, cy + 0.62 * r], fill=(*cla, 215))
    d.ellipse([cx - 0.52 * r, cy - 0.42 * r, cx - 0.10 * r, cy + 0.10 * r], fill=(255, 255, 255, 240))
    im = im.resize((max(2, w // k), max(3, (h + k) // k)), Image.LANCZOS)
    if alfa < 10:
        im.putalpha(im.getchannel("A").point(lambda v: v * alfa // 10))
    return im


def poner(layer, x, y, alto, col=(120, 195, 255), alfa=1.0):
    al = int(round(10 * max(0.0, min(1.0, alfa))))
    if al <= 0:
        return
    g = gota(int(alto), tuple(col), al)
    px, py = int(round(x - g.width / 2)), int(round(y))
    if px < 0 or py < 0:
        return
    if px < layer.width and py < layer.height:
        layer.alpha_composite(g, (px, py))
