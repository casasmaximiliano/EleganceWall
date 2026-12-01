import os, sys
sys.path.insert(0, "/home/user/EleganceWall/plan-shorts/bombolin/episodios")
import thumbs as T
from PIL import Image
out, var = sys.argv[1], sys.argv[2]
W, H = T.W, T.H
def guest(name, h):
    im = Image.open(os.path.join(os.environ["BOMBOLIN_GUESTS3D"], name + "_0.png")).convert("RGBA")
    im = im.crop(im.getbbox()); k = h / im.height
    return T._sharp(im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS))
if var == "A":  # Toto enorme riendo, corriendo inclinado; guepardo detrás con viento
    cx, cy = W * 0.68, H * 0.52
    im = T.radial_bg("cian", cx, cy); T._glow(im, cx, cy, H * 0.45)
    g = guest("Guepardo", int(H * 0.55)); st, pad = T.sticker(g, 12)
    T._paste(im, st, int(W * 0.06) - pad, int(H * 0.98) - g.height - pad)
    T.place_prop(im, "wind", W * 0.40, H * 0.62, 230, tilt=0)
    T.place_char(im, "TOTO", cx, cy, T.FACE_H["TOTO"] * H * 1.05, tilt=-12)
    T.words(im, ["¡A", "CORRER!"], W * 0.27, H * 0.24, 150, maxw=W * 0.48)
else:  # Bombolín sorprendido + guepardo enorme pasando con viento
    cx, cy = W * 0.70, H * 0.50
    im = T.radial_bg("rojo", cx, cy); T._glow(im, cx, cy, H * 0.45)
    g = guest("Guepardo", int(H * 0.95)); st, pad = T.sticker(g, 14)
    T._paste(im, st, int(W * 0.56) - pad, int(H * 1.02) - g.height - pad)
    T.place_prop(im, "wind", W * 0.45, H * 0.50, 260)
    T.place_char(im, "PIPO", W * 0.27, H * 0.66, T.FACE_H["PIPO"] * H * 0.75, tilt=6)
    T.words(im, ["¡A", "CORRER!"], W * 0.27, H * 0.20, 140, maxw=W * 0.46)
T.finish(im).convert("RGB").save(out, quality=92)
