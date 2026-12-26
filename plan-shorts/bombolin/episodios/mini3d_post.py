"""Pasa a miniatura final la imagen de 3d/mini3d.py: 1280x720, color vivo, sello de minutos y logo chiquito.
Uso: python3 mini3d_post.py ENTRADA.png SALIDA.jpg MINUTOS [--sello der|izq] [--logo der|izq] [--logo-arriba] [--sin-logo]"""
import os
import sys

from PIL import Image, ImageEnhance, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mini_plantilla import sello  # noqa: E402

a = sys.argv
lado = lambda k: a[a.index(k) + 1] if k in a else "der"  # noqa: E731
im = Image.open(a[1]).convert("RGB").resize((1280, 720), Image.LANCZOS)
im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.12)).enhance(1.05)
im = im.filter(ImageFilter.UnsharpMask(1.5, 60, 2)).convert("RGBA")
if "--sin-logo" not in a:
    logo = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "branding", "logo_1080.png")).convert("RGBA")
    logo.thumbnail((140, 140))
    im.alpha_composite(logo, (1280 - logo.width - 16 if lado("--logo") == "der" else 16, 12 if "--logo-arriba" in a else 720 - logo.height - 12))
sello(im, 1280 - 88 if lado("--sello") == "der" else 88, 88, 58, a[3])
im.convert("RGB").save(a[2], quality=93)
