"""Láminas para colorear con varias piezas: personajes, invitados y objetos de las historias (y escenas de Navidad).
Cada pieza se renderiza sola con un color plano por parte (como colorear.py) y se arma la hoja tapando lo de atrás
con la silueta de lo de adelante. A4 vertical 2480x3508 a 300 ppp, más una versión 1080x1350 para Instagram.
Uso: python3 colorear2.py CARPETA_SALIDA [lamina ...]"""
import os, sys
OUT = sys.argv[1]
PEDIDAS = sys.argv[2:]
sys.argv = [sys.argv[0], os.path.join(OUT, "_tmp")]
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "3d"))
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import modelos as M
import colorear as C  # a_ids, F700 (no corre nada al importarse sin personajes: ver abajo)
from objetos4 import fit


def _obj(mod, fn):
    def f():
        m = __import__(mod)
        sc = getattr(m, fn)()
        fit(sc, 0.04)
        return sc
    return f


def _obj19(clave):
    def f():
        import objetos19
        sc = objetos19.OBJS[clave]()
        fit(sc, 0.04)
        return sc
    return f


def _inv(nombre):
    def f():
        import invitados
        return invitados.ANIMALS[nombre](0)
    return f


P = dict(PIPO=lambda: M.bombolin(0, 0), TOTO=lambda: M.toto(0, 0), LULA=lambda: M.lula(0, 0, "happy"),
         ZUMBI=lambda: M.zumbi(0, 0, 0), ABU=lambda: M.abu(0, 0),
         COPITO=_inv("Copito"), RENO=_inv("Reno"), KOALA=_inv("Koala"),
         ball=_obj("objetos14", "ball"), vase=_obj("objetos17", "vase_full"), flor=_obj("objetos13", "flower_magic"),
         regadera=_obj("objetos13", "watering_can"), atril=_obj("objetos15", "easel_rainbow"),
         arbol=_obj("objetos9", "xmas_tree"), regalo=_obj("objetos7", "gift"), adorno=_obj("objetos9", "ornament"),
         muneco=_obj19("snow_b6"), bola=_obj("objetos19", "snowball19"),
         gorro=_obj("objetos19", "woolhat19"), figurita=_obj("objetos16", "figurita"), osito=_obj("objetos2", "teddy"),
         cometa=_obj("objetos2", "kite"))

# lámina: título, piezas de atrás hacia adelante = (pieza, centro x 0..1, base y 0..1, alto 0..1 del área de dibujo)
LAMINAS = {
    "pelota": ("¡Bombolín y su pelota!", [("ball", 0.70, 0.98, 0.30), ("PIPO", 0.36, 1.0, 0.78)]),
    "jarron": ("¡Toto y el jarrón de Abu!", [("vase", 0.72, 0.98, 0.72), ("TOTO", 0.33, 1.0, 0.66)]),
    "flor": ("¡Zumbi y la flor mágica!", [("flor", 0.38, 1.0, 0.95), ("ZUMBI", 0.74, 0.50, 0.36)]),
    "arcoiris": ("¡Lula pinta un arcoíris!", [("atril", 0.68, 1.0, 0.90), ("LULA", 0.12, 0.55, 0.40)]),
    "copito": ("¡Colorea a Copito!", [("COPITO", 0.5, 1.0, 1.0)]),
    "ramito": ("¡Colorea a Ramito el reno!", [("RENO", 0.5, 1.0, 1.0)]),
    "arbol": ("¡El árbol de Navidad!", [("arbol", 0.60, 0.97, 1.0), ("regalo", 0.83, 1.0, 0.22),
                                         ("PIPO", 0.27, 1.0, 0.62)]),
    "regalos": ("¡Toto y los regalos!", [("regalo", 0.78, 0.80, 0.26), ("regalo", 0.70, 1.0, 0.32),
                                          ("TOTO", 0.33, 1.0, 0.70)]),
    "nieve": ("¡A jugar en la nieve!", [("muneco", 0.30, 0.97, 0.88), ("bola", 0.60, 1.0, 0.16),
                                         ("PIPO", 0.74, 1.0, 0.58)]),
    "abu": ("¡Abu Tortu y su osito!", [("ABU", 0.30, 1.0, 0.72), ("osito", 0.98, 1.0, 0.40)]),
}
NOMBRE_ARCH = {"pelota": "Pelota", "jarron": "Jarron", "flor": "Flor", "arcoiris": "Arcoiris", "copito": "Copito",
               "ramito": "Ramito", "arbol": "Arbol_Navidad", "regalos": "Regalos", "nieve": "Nieve", "abu": "Abu_Osito"}


def pieza(nombre, cache):
    """ids (RGB, colores planos) + alfa de la pieza, recortados a su caja."""
    p = os.path.join(cache, nombre + ".png")
    if not os.path.exists(p):
        M._mats.clear()
        sc = P[nombre]()
        C.a_ids(sc)
        sc.render.film_transparent = True
        sc.render.image_settings.color_mode = "RGBA"
        M.render(sc, p)
    im = Image.open(p).convert("RGBA")
    a = np.asarray(im)[..., 3]
    im = im.crop(Image.fromarray((a > 8).astype(np.uint8) * 255).getbbox())
    return im


def lineas_de(ids_rgba, grosor):
    """Dibujo en línea (L, blanco y negro) y máscara (silueta) de una pieza ya escalada."""
    a = np.asarray(ids_rgba).astype(np.int32)
    al = a[..., 3] > 127
    rgb = np.where(al[..., None], a[..., :3], 255)
    borde = np.zeros(al.shape, bool)
    borde[:, 1:] |= np.abs(rgb[:, 1:] - rgb[:, :-1]).sum(-1) > 24
    borde[1:, :] |= np.abs(rgb[1:, :] - rgb[:-1, :]).sum(-1) > 24
    negro = al & (rgb.sum(-1) < 30)
    im = Image.fromarray(np.where(borde, 0, 255).astype(np.uint8)).filter(ImageFilter.MinFilter(grosor))
    im = np.minimum(np.asarray(im), np.where(negro, 0, 255)).astype(np.uint8)
    im = Image.fromarray(im).filter(ImageFilter.GaussianBlur(1.6)).point(
        lambda v: 0 if v < 110 else (255 if v > 200 else int((v - 110) * 255 / 90)))
    mask = Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))
    return im, mask


def lamina(clave, cache):
    titulo, piezas = LAMINAS[clave]
    W, H = 2480, 3508
    aw, ah = 2200, 2400  # lienzo de armado
    lienzo = Image.new("RGBA", (3 * aw, ah), (255, 255, 255, 0))  # con margen: nada se corta
    for k, (nombre, cx, by, alto) in enumerate(piezas):
        im = pieza(nombre, cache)
        h = int(ah * alto)
        w = int(im.width * h / im.height)
        if w > aw:
            w, h = aw, int(im.height * aw / im.width)
        im = np.asarray(im.resize((w, h), Image.NEAREST)).copy()
        if k:  # otra paleta para cada pieza: dos piezas que se tocan nunca comparten color (y sale la línea)
            neg = im[..., :3].astype(int).sum(-1) < 30
            sh = np.array([53 * k, 97 * k, 151 * k]) % 256
            im[..., :3] = np.where(neg[..., None], im[..., :3], (im[..., :3].astype(int) + sh) % 256)
        im = Image.fromarray(im)
        x, y = int(aw + cx * aw - w / 2), int(by * ah - h)
        lienzo.alpha_composite(im, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))
    lienzo = lienzo.crop(lienzo.getbbox())
    lin, _ = lineas_de(Image.fromarray(np.pad(np.asarray(lienzo), ((20, 20), (20, 20), (0, 0)))), 9)
    lin = lin.crop(Image.eval(lin, lambda v: 255 - v).getbbox())
    pg = Image.new("L", (W, H), 255)
    kk = min((W - 300) / lin.width, (H - 1100) / lin.height)
    lin = lin.resize((int(lin.width * kk), int(lin.height * kk)), Image.LANCZOS)
    pg.paste(lin, ((W - lin.width) // 2, 600 + (H - 1100 - lin.height) // 2))
    d = ImageDraw.Draw(pg)
    f = ImageFont.truetype(C.F700, 170 if len(titulo) < 24 else 140)
    d.text((W // 2, 330), titulo, font=f, fill=255, stroke_width=9, stroke_fill=0, anchor="mm")
    d.text((W // 2, H - 200), "Bombolín y sus amigos · YouTube", font=ImageFont.truetype(C.F700, 70), fill=60,
           anchor="mm")
    pg = pg.convert("RGB")
    base = "Colorear_" + NOMBRE_ARCH[clave]
    pg.save(os.path.join(OUT, base + ".jpg"), dpi=(300, 300), quality=95)
    # Instagram 4:5: la hoja entera achicada sobre blanco
    ig = Image.new("RGB", (1080, 1350), "white")
    k = 1350 / H
    s = pg.resize((int(W * k), 1350), Image.LANCZOS)
    ig.paste(s, ((1080 - s.width) // 2, 0))
    ig.save(os.path.join(OUT, "IG_" + base + ".jpg"), quality=93)


if __name__ == "__main__":
    cache = os.path.join(OUT, "_piezas")
    os.makedirs(cache, exist_ok=True)
    for clave in (PEDIDAS or list(LAMINAS)):
        lamina(clave, cache)
        print("OK", clave, flush=True)
