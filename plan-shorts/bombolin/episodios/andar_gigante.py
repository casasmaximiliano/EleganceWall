"""Rosaura camina de verdad (28/12): 48 cuadros de un paso completo (3d/rosaura.py CARPETA 0-47) en guests3d/«Rosaura camina_NN.png».
El cuadro se elige por la distancia recorrida, así la pata apoyada no patina. Mira a la izquierda; a la derecha se espeja."""
import os
from functools import lru_cache

from PIL import Image

N = 48
CICLO = 0.42   # largo de un paso completo (dos pisadas) en altos de Rosaura


@lru_cache(maxsize=2)
def _cuadros(carpeta):
    import episode as E
    from PIL import ImageEnhance
    ps = [os.path.join(carpeta, f"Rosaura camina_{k:02d}.png") for k in range(N)]
    if not all(os.path.exists(p) for p in ps):
        return None
    ims, cajas = [], []
    for p in ps:
        im = Image.open(p).convert("RGBA")
        if im.width == 900:  # cuadro viejo: se centra en el lienzo nuevo (misma escala)
            l_ = Image.new("RGBA", (1080, 1080))
            l_.paste(im, (90, 90))
            im = l_
        a = im.getchannel("A").point(lambda v: 0 if v < 60 else v)
        im = ImageEnhance.Contrast(ImageEnhance.Color(im.convert("RGB")).enhance(1.15)).enhance(1.08).convert("RGBA")
        im.putalpha(a)
        ims.append(im)
        cajas.append(a.point(lambda v: 255 if v > 40 else 0).getbbox())
    alto = sorted(b[3] - b[1] for b in cajas)[N // 2]
    x0, y0, x1, y1 = min(b[0] for b in cajas), min(b[1] for b in cajas), max(b[2] for b in cajas), max(b[3] for b in cajas)
    m = max(559 - x0, x1 - 559)  # centro de siempre: la cola entera no corre el cuerpo ni la soga del carrito
    x0, x1 = 559 - m, 559 + m
    return [E.outline(im.crop((x0, y0, x1, y1))) for im in ims], alto


@lru_cache(maxsize=160)
def _escalado(carpeta, k, gh, der):
    ims, alto = _cuadros(carpeta)
    e = gh / alto
    im = ims[k].resize((max(1, round(ims[k].width * e)), max(1, round(ims[k].height * e))), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if der else im


def cuadro(carpeta, recorrido, alto, gh, der=False):
    """Imagen del paso para lo que ya caminó (unidades del mundo), o None si no están los cuadros."""
    if _cuadros(carpeta) is None:
        return None
    return _escalado(carpeta, int(recorrido / (CICLO * alto) * N) % N, int(gh), bool(der))
