"""Números gigantes con relieve en el cielo para una cuenta regresiva: cada número salta justo cuando se dice.
Se activa solo si la frase tiene nada más que números («¡DIEZ! ¡NUEVE! ¡OCHO!»). Uso: numeros.pintar(P, fr, ev, tt, sr)."""
import re
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFilter, ImageFont

NUM = dict(diez=10, nueve=9, ocho=8, siete=7, seis=6, cinco=5, cuatro=4, tres=3, dos=2, uno=1)
COL = [((255, 214, 60), (214, 130, 20)), ((255, 122, 170), (190, 48, 110)), ((110, 214, 255), (30, 118, 196)), ((150, 232, 120), (52, 150, 62)), ((196, 150, 255), (112, 66, 196))]


PASO = 0.95  # segundos entre número y número en una cuenta hablada


def _pals(texto):
    """Palabras como las cuenta labios.py: lo que hay entre espacios y tiene alguna letra."""
    return [re.sub(r"[^a-záéíóúñü]", "", w.lower()) for w in texto.split() if re.search(r"\w", w)]


def cuenta(texto):
    """[(n.º de palabra, número)] de las cuentas seguidas de 3 o más («¡Tres, dos, uno! ¡Pum!», «un, dos, tres, a descubrir»)."""
    p, out, cur = _pals(texto), [], []
    for i, w in enumerate(p + [""]):
        n = NUM.get(w) or (1 if w == "un" and i + 1 < len(p) and p[i + 1] == "dos" else None)
        if n and (not cur or abs(n - cur[-1][1]) == 1):
            cur.append((i, n))
        elif not (w == "y" and cur):  # «un, dos y tres»
            out += cur if len(cur) >= 2 and len({x[1] for x in cur}) == len(cur) and (len(cur) >= 3 or cur[0][1] > 3) else []
            cur = [(i, n)] if n else []
    return out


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


def _lugar(W, H, w, h, cajas):
    """(x, y, escala) donde el número no tapa a nadie: arriba al centro si se puede; si no, a un costado o más chico."""
    mejor = None
    for esc in (1.0, 0.8, 0.62):
        for fx in (0.5, 0.35, 0.65, 0.2, 0.8, 0.12, 0.88):
            x, y = fx * W, max(0.22 * H, 0.03 * H + h * esc / 2)
            a = (x - w * esc / 2, y - h * esc / 2, x + w * esc / 2, y + h * esc / 2)
            if a[0] < 0 or a[2] > W:
                continue
            t = sum(max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1])) for b in cajas) / (w * h * esc * esc)
            if t < 0.02:
                return x, y, esc
            if mejor is None or t < mejor[0] - 0.05:
                mejor = (t, x, y, esc)
    return mejor[1:] if mejor else (W / 2, 0.22 * H, 1.0)


def pintar(W, H, fr, ev, tt, sr, fuente, cajas=(), P=None):
    """El número salta en el instante exacto de su palabra (labios.py) y se queda hasta el siguiente."""
    c = cuenta(ev["text"])
    ps = (ev.get("words") or ev.get("pals")) if c else None
    if not ps or len(ps) <= c[-1][0]:
        return fr
    k = next((j for j in range(len(c) - 1, -1, -1) if tt >= ps[c[j][0]][0] - 0.03), None)
    if k is None:
        return fr
    a = ps[c[k][0]][0] - 0.03
    b = ps[c[k + 1][0]][0] - 0.03 if k + 1 < len(c) else ps[c[k][0]][1] + 0.45
    if tt > b:
        return fr
    ph = tt - a
    esc = 0.6 + 0.4 * min(1, ph / 0.07) + 0.16 * max(0, 1 - abs(ph - 0.10) / 0.07)
    sale = min(1.0, max(0.0, (b - tt) / 0.08)) if k + 1 == len(c) else 1.0
    im = _cartel(c[k][1], int((0.34 if W > H else 0.2) * H), fuente)
    clave = (id(ev), k, tuple(round(x / W * 4) for b in cajas for x in b[:1]) if P is None else 0)
    if P is not None:  # el lugar se decide una vez por número (no anda saltando)
        if getattr(P, "_num_lugar", (None,))[0] != clave:
            P._num_lugar = (clave, _lugar(W, H, im.width, im.height, cajas))
        cx, cy, e2 = P._num_lugar[1]
    else:
        cx, cy, e2 = _lugar(W, H, im.width, im.height, cajas)
    esc *= e2
    im = im.resize((max(1, int(im.width * esc * sale)), max(1, int(im.height * esc * sale))), Image.BICUBIC)
    base = fr.convert("RGBA")
    d = ImageDraw.Draw(base, "RGBA")
    import math
    for j in range(14):  # chispas que salen del número al saltar
        u = ph / 0.45
        if u < 1:
            an, r0 = 2 * math.pi * j / 14 + 0.2, (0.13 + 0.15 * (1 - (1 - u) ** 2)) * H
            x, y, q = cx + 1.15 * r0 * math.cos(an), cy + 0.8 * r0 * math.sin(an), max(1, 0.011 * H * (1 - u))
            d.ellipse([x - q, y - q, x + q, y + q], fill=COL[(c[k][1] + j) % len(COL)][0] + (int(255 * (1 - u * u)),))
    base.alpha_composite(im, (int(cx - im.width / 2), max(0, int(cy - im.height / 2))))
    return base.convert("RGB")
