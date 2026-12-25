"""Acelera el dibujo de cada cuadro con OpenCV, con el mismo resultado visual que Pillow.

- Giros y transformaciones afines de imágenes RGBA y ampliaciones (Image.transform / Image.resize).
- `vineta` y `mezclar`: la viñeta y la capa de personajes sobre el fondo.
Las reducciones siguen en Pillow, porque suavizan mejor. `BOMBOLIN_RAPIDO=0` lo apaga.
"""
import os

import numpy as np
from PIL import Image

try:
    import cv2
    cv2.setNumThreads(1)
except ImportError:
    cv2 = None
ON = cv2 is not None and os.environ.get("BOMBOLIN_RAPIDO", "1") != "0"
_T, _R = Image.Image.transform, Image.Image.resize


def _pre(im):
    return cv2.cvtColor(np.asarray(im), cv2.COLOR_RGBA2mRGBA)


def _transform(self, size, method, data=None, resample=0, fill=1, fillcolor=None):
    if (self.mode == "RGBA" and method == Image.Transform.AFFINE and fillcolor is None and data is not None
            and resample in (Image.BILINEAR, Image.BICUBIC) and min(self.size) > 1 and min(size) > 0):
        a, b, c, d, e, f = data[:6]
        M = np.array([[a, b, c + (a + b - 1) / 2], [d, e, f + (d + e - 1) / 2]], np.float64)
        q = cv2.INTER_LINEAR if resample == Image.BILINEAR else cv2.INTER_CUBIC
        o = cv2.warpAffine(_pre(self), M, tuple(size), flags=q | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_CONSTANT)
        if resample == Image.BICUBIC:  # el color ya multiplicado no puede pasar del alfa
            np.minimum(o[..., :3], o[..., 3:], out=o[..., :3])
        return Image.fromarray(cv2.cvtColor(o, cv2.COLOR_mRGBA2RGBA))
    return _T(self, size, method, data, resample, fill, fillcolor)


def _resize(self, size, resample=None, box=None, reducing_gap=None):
    if (box is None and resample in (Image.BILINEAR, Image.BICUBIC) and self.mode in ("RGB", "RGBA")
            and size[0] >= self.size[0] > 1 and size[1] >= self.size[1] > 1 and tuple(size) != self.size):
        q = cv2.INTER_LINEAR if resample == Image.BILINEAR else cv2.INTER_CUBIC
        if self.mode == "RGB":
            return Image.fromarray(cv2.resize(np.asarray(self), tuple(size), interpolation=q))
        o = cv2.resize(_pre(self), tuple(size), interpolation=q)
        if resample == Image.BICUBIC:
            np.minimum(o[..., :3], o[..., 3:], out=o[..., :3])
        return Image.fromarray(cv2.cvtColor(o, cv2.COLOR_mRGBA2RGBA))
    return _R(self, size, resample, box, reducing_gap)


def vineta(im, mask):
    """im RGB por la máscara (alto, ancho, 1) de 0 a 1."""
    m = _VM.get(id(mask))
    if m is None:
        m = _VM[id(mask)] = np.repeat(np.round(mask * 255).astype(np.uint8), 3, axis=2)
    return Image.fromarray(cv2.multiply(np.asarray(im.convert("RGB")), m, scale=1 / 255))


_VM = {}


def mezclar(fondo, capa, cx, cy, z, W, H):
    """La capa RGBA de los personajes, recortada y ampliada por la cámara, sobre el fondo. Devuelve RGB."""
    p = _pre(capa)
    if z > 1.001:
        cw, ch = W / z, H / z
        x0 = min(max(cx - cw / 2, 0), W - cw)
        y0 = min(max(cy - ch / 2, 0), H - ch)
        p = cv2.resize(p[int(y0):int(y0 + ch), int(x0):int(x0 + cw)], (W, H), interpolation=cv2.INTER_CUBIC)
    a = p[..., 3]
    inv = cv2.merge([255 - a] * 3)
    return Image.fromarray(cv2.add(cv2.multiply(np.asarray(fondo.convert("RGB")), inv, scale=1 / 255), cv2.cvtColor(p, cv2.COLOR_RGBA2RGB)))


if ON:
    Image.Image.transform, Image.Image.resize = _transform, _resize
