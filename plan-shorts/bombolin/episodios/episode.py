"""Genera los episodios largos (horizontal 1920x1080, subtítulos en .srt aparte) y los shorts verticales
(1080x1920, subtítulos grabados) de «Bombolín y sus amigos».

Uso:
  python3 episode.py --voices DIR --out DIR --lang es|en [--eps 1,2,3] [--what ep,short] [--jobs 4]
"""
import argparse
import math
import os
import re
import subprocess
import sys
import unicodedata
import wave
import zlib
from multiprocessing import Pool

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from PIL import ImageFilter as _IF

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "video"))
sys.path.insert(0, HERE)
import render as R  # noqa: E402  (voces, música, efectos, emojis)
from characters import build_sprites  # noqa: E402
import rapido  # noqa: E402  (giros, ampliaciones, viñeta y mezcla con OpenCV)
import labios as LB  # noqa: E402  (bocas y palabras a tiempo con la voz)
import gestos as GE  # noqa: E402  (el cuerpo sigue cada palabra)
import mundo as MW  # noqa: E402  (mundo 3D: vistas con profundidad, caminatas y cámaras por frase)
import vivos as VV  # noqa: E402  (objetos con vida propia: agarrar, llevar, guardar)
import unicodedata  # noqa: E402
import escena3d as E3  # noqa: E402  (objetos renderizados dentro del escenario, con su luz y su sombra)
import acciones as AC  # noqa: E402  (acciones de la puesta en escena: dormir, señalar, caer, girar...)
import lluvia as LLUVIA  # noqa: E402  (gotas con forma de gota)
import bailes as BL  # noqa: E402
import trabajos as TJ  # noqa: E402  (trabajos con las manos: amasar, recortar, pintar... y el objeto que cambia)
from eps_1_5 import EPS_A  # noqa: E402
from eps_6_9 import EPS_B  # noqa: E402
from eps_10_13 import EPS_C  # noqa: E402

EPISODES = {e["n"]: e for e in EPS_A + EPS_B + EPS_C}
# Bloques fijos de cada episodio: una canción (formato F) y un juego (formato E) de la biblioteca de shorts
EXTRAS = {1: ("D09", "F03", "E13"), 2: ("C09", "F02", "E01"), 3: ("B05", "F05", "E06"), 4: ("D10", "F07", "E03"),
          5: ("C14", "F01", "E10"), 6: ("B08", "F04", "E05"), 7: ("C18", "F08", "E11"), 8: ("D07", "F12", "E04"),
          9: ("C05", "F11", "E07"), 10: ("D08", "F15", "E02"), 11: ("D03", "F10", "E09"), 12: ("B02", "F09", "E08"),
          13: ("B11", "F06", "E12")}
THEME_MAP = {"moon": "night", "sea": "sea", "show": "show"}


def library_segments(sid):
    """Convierte un short de la biblioteca (render.py) en escenas horizontales."""
    x = R.get_short(sid)
    out = []
    allv = R.norm(" ".join(sc.split("|")[0] for sc in x["s"]))
    fallback = []
    for kw, em in R.EMOJI_KW:
        mm = re.search(r"(?<![a-záéíóúñ])" + re.escape(kw.strip()), allv)
        if mm:
            fallback.append((mm.start(), em))
    fallback = [e for _, e in sorted(fallback)][:2]
    last_props, acc = [], []  # lo nombrado se va sumando a lo largo de todo el bloque (como en una pizarra)
    for sc in x["s"]:
        vis, txt = [p.strip() for p in sc.split("|", 1)]
        lines, chars, guests = [], [], []
        for raw, text in R.LINE_RE.findall(txt):
            key, name, qual = R.speaker_key(raw)
            sp = key
            lines.append((sp, text.strip()))
            if key in ("PIPO", "TOTO", "LULA", "ZUMBI") and key not in chars:
                chars.append(key)
            if key == "ABU" and "voz" not in qual and key not in chars:
                chars.append(key)
            if key == "ALL":
                for c in x["ch"]:
                    if c != "ABU" and c not in chars:
                        chars.append(c)
            if key.startswith("G:") and R.GUESTS.get(key[2:], (None,))[0] and key[2:] not in guests:
                guests.append(key[2:])
        v = R.norm(vis)
        nm = {"PIPO": "bombolín", "TOTO": "toto", "LULA": "lula", "ZUMBI": "zumbi"}
        for c in x["ch"]:
            if c in nm and nm[c] in v and c not in chars:
                chars.append(c)
        props = []
        for kw, em in R.EMOJI_KW:
            mm = re.search(r"(?<![a-záéíóúñ])" + re.escape(kw.strip()), v)
            if mm and em not in [e for _, e in props]:
                props.append((mm.start(), em))
        props = [e for _, e in sorted(props)][:3] or fallback
        # objetos frase por frase: se muestra lo que se está nombrando (y lo ya nombrado en la escena)
        per = []
        for _, text in lines:
            t = R.norm(text)
            found = []
            for kw, em in R.EMOJI_KW:
                mm = re.search(r"(?<![a-záéíóúñ])" + re.escape(kw.strip()), t)
                if mm and em not in [e for _, e in found]:
                    found.append((mm.start(), em))
            per.append([e for _, e in sorted(found)])
        line_props = []
        for i, f in enumerate(per):
            for e in f:
                if e not in acc:
                    acc.append(e)
            if acc:
                line_props.append(acc[-3:])
            elif last_props:  # sin nada nuevo que nombrar: sigue lo último que se mostró
                line_props.append(last_props)
            else:
                later = {e for g in per[i + 1:] for e in g}
                line_props.append([e for e in props if e not in later][:3])
            last_props = line_props[-1]
        th = R.theme_of(vis, x["f"])
        th = THEME_MAP.get(th, th)
        if "pizarra" in v:
            th = "board"
        if th not in ("meadow", "night", "xmas", "cave", "snow", "room", "board", "sea", "show"):
            th = "meadow"
        out.append(dict(kind="scene", theme=th, props=props, chars=chars or ["PIPO"], guests=guests,
                        mood=R.lula_mood(x, vis), lines=lines, idx=-2, line_props=line_props))
    return out
R.LABEL_EN["Reno"] = "Reindeer"
FPS, SR = 24, R.SR
F700 = os.path.join(ROOT, "branding", "fonts", "fredoka-latin-700-normal.woff")
F600 = os.path.join(ROOT, "branding", "fonts", "fredoka-latin-600-normal.woff")
LOGO = os.path.join(ROOT, "branding", "logo_1080.png")
INK = (40, 35, 60)
TXT = {
    "es": dict(show="Bombolín y sus amigos", ep="Episodio", learned="¡Hoy aprendimos que {l}!", banner="¡HOY APRENDIMOS!",
               sticker="¡Una figurita nueva para mi Libro de Descubrimientos!", next="En el próximo episodio: {t}.",
               last="¡Nos vemos en la próxima temporada!", bye="¡Hasta la próxima!", jingle="¡Un, dos, tres, a descubrir otra vez!",
               intro="¡Bombolín y sus amigos!", full="¡El episodio completo está en el canal!",
               sing="¡Hora de cantar!", play="¡Hora de jugar!", know="¿Sabías qué?", tale="¡Un cuento cortito!"),
    "en": dict(show="Bombolín & Friends", ep="Episode", learned="Today we learned that {l}!", banner="TODAY WE LEARNED!",
               sticker="A new sticker for my Discovery Book!", next="In the next episode: {t}.",
               last="See you next season!", bye="See you next time!", jingle="One, two, three, come discover with me!",
               intro="Bombolín and friends!", full="Watch the full episode on the channel!",
               sing="Time to sing!", play="Time to play!", know="Did you know?", tale="A little story!"),
}
_fc = {}
_em_master, _em = {}, {}


MISSING_3D = set()  # emojis que se dibujaron sin modelo 3D (la auditoría los lista)


# dónde llevan las cosas los que no tienen manos (fracción de ancho y alto de su caja): al costado, abajo, por delante
# emociones de la cara según lo que se dice (10/12; ver Composer.emo)
EMO_TRISTE = ("triste", "lo siento", "qué pena", "me rindo", "nada me sale", "me pesa", "lloro", "llorar",
              "no lo encontré", "me siento raro", "extraño", "solito", "buaa")
EMO_SORPRESA = ("¡ay, no", "¡oh, no", "¡uy", "¡crash", "¡pum", "¿qué", "¡cuidado", "¡ay!", "¡oh!",
                "¡aaa", "¡guau", "¡mira", "¡miren", "¡sorpresa", "¡achís", "¿eh?")


# caras nuevas (26/12, 3d/caras.py): se piden con CARA(quién, "risa" | "miedo" | "enojo" | "verguenza") y salen solas
# con estas palabras
EMO_NUEVAS = ("risa", "miedo", "enojo", "verguenza")
EMO_MIEDO = ("¡qué miedo", "tengo miedo", "me da miedo", "me asust", "me tiembl", "no me animo", "¡no puedo", "¡socorro", "¡auxilio")
EMO_DURA = os.environ.get("BOMBOLIN_EMO_DURA", "1") != "0"  # 1/1/2027: la emoción dura y los que escuchan se preocupan (nadie sonríe si otro sufre)
CARA_DURA = True  # (2/1) antes la cara pedida volvía a la sonrisa al terminar la voz
EMO_ALIVIO = ("¡bravo", "¡lo log", "¡sí", "¡viva", "gracias", "ja, ja", "ji, ji", "je, je", "¡qué rico", "¡hurra", "ya pasó", "¡qué bien", "¡genial", "¡bien")
EMO_ENOJO = ("estoy enojad", "me enojé", "¡es mío", "¡es mía", "¡no es justo", "¡basta")
EMO_VERGUENZA = ("fue sin querer", "fui yo", "me da vergüenza", "perdón, ", "¡ups")
EMO_SUENO = ("sueño", "bostez", "aaauh", "me duermo", "a dormir", "cansad", "zzz…")
EMO_RISA = ("ja, ja", "ji, ji", "je, je", "jo, jo", "ji… ji", "jaja", "jiji")


def emo_texto(txt):
    t = (txt or "").lower()
    if any(k in t for k in EMO_TRISTE):
        return "triste"
    for e, ks in (("miedo", EMO_MIEDO), ("enojo", EMO_ENOJO), ("verguenza", EMO_VERGUENZA)):
        if any(k in t for k in ks):
            return e
    if any(k in t for k in EMO_SORPRESA):
        return "sorpresa"
    return None


SIN_MANOS = {"TOTO": (0.42, 0.72), "LULA": (0.40, 0.80), "ZUMBI": (0.38, 0.85)}


def visible_props(lst):
    """Saca de la lista los emojis que son ideas y no objetos (EMOJI3D = ("none", "")): no se dibujan."""
    from props3d import EMOJI3D
    return [e for e in lst if EMOJI3D.get(e, ("",))[0] != "none"]


def emoji(ch, size):
    """Emoji en caché: se dibuja una vez y se reescala a tamaños cuantizados (rápido).
    En estilo 2 se usa el modelo 3D equivalente si existe (regla del canal: nada de emojis en pantalla)."""
    size = max(16, int(size) // 8 * 8)
    if STYLE2:
        from props3d import EMOJI3D
        m3 = EMOJI3D.get(ch)
        if m3 and m3[0] == "none":  # idea, no objeto: imagen transparente (no se ve nada)
            return Image.new("RGBA", (size, size), (0, 0, 0, 0))
        key3 = ("3d", ch, size)
        if key3 in _em:
            return _em[key3]
        im = None
        if m3 and m3[0] == "prop" and OBJ3D_DIR and os.path.exists(os.path.join(OBJ3D_DIR, m3[1] + ".png")):
            im = prop_img(m3[1], h=size)
        elif m3 and m3[0] == "guest":
            im = guest_img(m3[1], 0, size)
        if im is not None:
            if im.width > size * 1.3:  # que entre en el mismo recuadro que el emoji
                im = im.resize((int(size * 1.3), max(1, int(im.height * size * 1.3 / im.width))), Image.LANCZOS)
            _em[key3] = im
            return im
        MISSING_3D.add(ch)
    key = (ch, size)
    if key not in _em:
        if ch not in _em_master:
            _em_master[ch] = R.emoji(ch, 160)
        m = _em_master[ch]
        sc = size / max(m.size)
        _em[key] = m.resize((max(1, int(m.width * sc)), max(1, int(m.height * sc))), Image.LANCZOS)
    return _em[key]


_bgc = {}


def cached_bg(theme, W, H, seed):
    k = (theme, W, H, seed)
    if k not in _bgc:
        _bgc[k] = background(theme, W, H, seed)
    return _bgc[k]


def font(p, s):
    if (p, s) not in _fc:
        _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]


def vgrad(W, H, c1, c2):
    a = np.linspace(0, 1, H)[:, None, None]
    g = (np.array(c1)[None, None] * (1 - a) + np.array(c2)[None, None] * a).astype(np.uint8)
    return Image.fromarray(np.repeat(g, W, axis=1), "RGB")


# ------------------------------------------------------------------ fondos (coordenadas relativas)
SPRITE_DIR = os.environ.get("BOMBOLIN_SPRITES3D")
BG3D_DIR = os.environ.get("BOMBOLIN_BG3D")
# Estilo 2 (desde el día 2, 27/11): colores vivos, contorno, profundidad de campo, entradas, gestos y chispas
MEJORAS = os.environ.get("BOMBOLIN_MEJORAS", "1") != "0"  # las 6 mejoras de imagen del 14/12 (luz, sombras, pasos, fondo vivo, bocas, desenfoque)
STYLE2 = os.environ.get("BOMBOLIN_ESTILO") == "2"
OBJ3D_DIR = os.environ.get("BOMBOLIN_OBJ3D")
# Alto relativo de las variantes 3D (personaje + objeto en una sola imagen) respecto del personaje solo
VAR_H = {"TOTO-sucio": 1.117, "TOTO-sucioenojo": 1.117, "TOTO-suciosorpresa": 1.117, "TOTO-banera": 1.401, "TOTO-cama": 1.62, "TOTO-limpio": 1.131}
_PROPS = {}


def _realzar(im):
    """El mismo realce de color que prop_img (para las capas de los contenedores)."""
    from PIL import ImageEnhance
    a = im.getchannel("A").point(lambda v: 0 if v < 60 else v)
    im = ImageEnhance.Contrast(ImageEnhance.Color(im.convert("RGB")).enhance(1.15)).enhance(1.08).convert("RGBA")
    im.putalpha(a)
    return im


_LADOS_OBJ = {}


def prop_lado(sp, grados):
    """Objetos en 360 (3d/girar.py): el nombre del render que muestra ese lado (0 = de frente, 90 = su derecha hacia
    la cámara…), o sp si el objeto no tiene sus vueltas."""
    n = _LADOS_OBJ.get(sp)
    if n is None:
        n = 0
        while os.path.exists(os.path.join(OBJ3D_DIR or "", f"{sp}_g{n:02d}.png")):
            n += 1
        _LADOS_OBJ[sp] = n
    return sp if n < 8 or grados is None else f"{sp}_g{int(round(grados / (360 / n))) % n:02d}"


def prop_img(name, h=None, w=None):
    """Objeto 3D (cama, bañera, fideos…) recortado, con el mismo color y contorno que los personajes."""
    key = (name, h, w)
    if key in _PROPS:
        return _PROPS[key]
    base = _PROPS.get((name, None, None))
    if base is None:
        from PIL import ImageEnhance
        im = Image.open(os.path.join(OBJ3D_DIR, name + ".png")).convert("RGBA")
        # la sombra tenue que trae el render (alfa bajo) se recortaba en un rectángulo gris bajo los pies: afuera
        a = im.getchannel("A").point(lambda v: 0 if v < 60 else v)
        im = ImageEnhance.Contrast(ImageEnhance.Color(im.convert("RGB")).enhance(1.15)).enhance(1.08).convert("RGBA")
        im.putalpha(a)
        im = im.crop(a.point(lambda v: 255 if v > 40 else 0).getbbox())
        base = im if name.startswith("glitter") else outline(im, px=5)
        _PROPS[(name, None, None)] = base
    if (h or w) and re.search(r"_g\d\d$", name) and not name.endswith("_g00"):
        # objeto en 360: todos los lados a la misma escala que el de frente (que no crezca ni se achique al girar)
        r0 = prop_img(name[:-2] + "00")
        k_ = h / r0.height if h else w / r0.width
        out = base.resize((max(1, int(base.width * k_)), max(1, int(base.height * k_))), Image.LANCZOS)
    elif h:
        out = base.resize((max(1, int(base.width * h / base.height)), int(h)), Image.LANCZOS)
    elif w:
        out = base.resize((int(w), max(1, int(base.height * w / base.width))), Image.LANCZOS)
    else:
        out = base
    if len(_PROPS) > 400:
        _PROPS.clear()
        _PROPS[(name, None, None)] = base
    _PROPS[key] = out
    return out


_ETAPAS = {}


def prop_img_etapas(name, etapas, h):
    """Etapa de un objeto que cambia (trabajos.py): todas las etapas se recortan con la MISMA caja (la unión de sus
    contornos en el lienzo de Blender, renderizadas con la misma cámara), así el objeto no salta de tamaño ni de
    lugar al pasar de una etapa a la otra; h = alto en px de esa caja."""
    key = tuple(etapas)
    if key not in _ETAPAS:
        from PIL import ImageEnhance
        ims, box = {}, None
        for sp in etapas:
            pth = os.path.join(OBJ3D_DIR or "", sp + ".png")
            if not os.path.exists(pth):
                continue
            im = Image.open(pth).convert("RGBA")
            a = im.getchannel("A").point(lambda v: 0 if v < 60 else v)
            im = ImageEnhance.Contrast(ImageEnhance.Color(im.convert("RGB")).enhance(1.15)).enhance(1.08).convert("RGBA")
            im.putalpha(a)
            bb = a.point(lambda v: 255 if v > 40 else 0).getbbox()
            if bb:
                box = bb if box is None else (min(box[0], bb[0]), min(box[1], bb[1]), max(box[2], bb[2]), max(box[3], bb[3]))
            ims[sp] = im
        _ETAPAS[key] = {sp: outline(im.crop(box), px=5) for sp, im in ims.items()} if box else {}
    base = _ETAPAS[key].get(name)
    if base is None:
        return prop_img(name, h=h)
    k2 = (key, name, int(h))
    if k2 not in _ETAPAS:
        if len(_ETAPAS) > 300:
            _ETAPAS.clear()
            return prop_img_etapas(name, etapas, h)
        _ETAPAS[k2] = base.resize((max(1, int(base.width * h / base.height)), int(h)), Image.LANCZOS)
    return _ETAPAS[k2]


GUEST3D_DIR = os.environ.get("BOMBOLIN_GUESTS3D")
GUEST_ALIAS = {"Gatito": ("Gato", 1.0), "Pajarito": ("Pájaro", 1.0), "Mamá Avestruz": ("Avestruz", 1.15),
               "Avestruz bebé": ("Avestruz", 0.7), "Mamá Cocodrilo": ("Cocodrilo", 1.1),
               "Mamá Reno": ("Reno", 1.22)}
_GST = {}
# Tamaño relativo de cada invitado (1 = alto normal de un invitado, parecido a Toto): una hormiga no mide como un elefante
GUEST_SIZE = {"Hormiga": 0.38, "Mariquita": 0.42, "Caracol": 0.45, "Colibrí": 0.45, "Abeja": 0.45, "Mariposa": 0.5,
              "Pájaro": 0.55, "Pez": 0.55, "Rana": 0.55, "Camaleón": 0.6, "Murciélago": 0.6, "Ardilla": 0.6,
              "Tortuga": 0.6, "Pato": 0.65, "Búho": 0.7, "Conejo": 0.7, "Gallina": 0.75, "Gato": 0.75, "Cerdito": 0.75,
              "Castor": 0.75, "Perrito": 0.8, "Koala": 0.8, "Pulpo": 0.8, "Pingüino": 0.85, "Oveja": 0.9, "Mono": 0.9,
              "Cocodrilo": 0.9, "Perezoso": 0.9, "León": 0.95, "Guepardo": 1.0, "Canguro": 1.1, "Vaca": 1.15,
              "Ballena": 1.15, "Copito": 1.41, "Jengibrito": 0.44, "Rugi": 1.0, "Rosaura": 2.6, "Rosaura dormida": 1.5, "Rorro": 0.82, "Melchor": 1.25, "Gaspar": 1.25, "Baltasar": 1.25, "Camilo": 1.30, "Camilo corona": 1.43, "Camilo echado": 1.07, "Camilo corona echado": 1.17, "Camilo corona patita": 1.43, "Camilo panza": 1.30, "Melchor sin corona": 1.14, "Camilo dormido": 0.72, "Nino": 0.78, "Nino llora": 0.78, "Nino dormido": 0.78, "Añito": 0.72, "Añito dormido": 0.72, "Añito orejeras": 0.72, "Lolo": 0.62, "Lolo dormido": 0.62, "Lolo escondido": 0.5, "Papá Noel": 1.55, "Papá Noel resfriado": 1.55, "Papá Noel codo": 1.55, "Papá Noel dormido": 1.55, "Papá Noel achis": 1.55, "Tricerátops": 1.2, "Flamenco": 1.2, "Elefante": 1.3, "Avestruz": 1.4, "Jirafa": 1.6,
              "Braquiosaurio": 1.7}


MW.ALTO_INVITADO = lambda key: GUEST_SIZE.get(GUEST_ALIAS.get(key, (key,))[0], 1.0)  # noqa: E731


def _aspecto_objeto(sp):
    """Ancho/alto del objeto 3D (para que la cámara sepa cuánto ocupa)."""
    if sp and OBJ3D_DIR and os.path.exists(os.path.join(OBJ3D_DIR, sp + ".png")):
        im = prop_img(sp)
        return im.width / max(1, im.height)
    return 1.0


MW.ASPECTO_OBJETO = _aspecto_objeto


# alto de cada pose respecto del modelo base (mismo tamaño del cuerpo)
POSE_ALTO = {"Rosaura acostada": 1.234, "Rosaura lengua": 0.964}


def guest_img(name, mouth, h):
    """Invitado modelado en 3D (si existe), con contorno como los personajes; None si no hay."""
    if not GUEST3D_DIR:
        return None
    base, k = GUEST_ALIAS.get(name, (name, 1.0))
    key = (base, mouth)
    if key not in _GST:
        fab = re.search(r"1([AEO]\d)$", str(mouth))  # boca fabricada según la voz (labios.py)
        raiz = str(mouth)[:fab.start()] if fab else ""
        p = os.path.join(GUEST3D_DIR, f"{base}_{raiz + '1' if fab else mouth}.png")
        p0 = os.path.join(GUEST3D_DIR, f"{base}_{raiz}0.png")
        if fab and not (os.path.exists(p) and os.path.exists(p0)):
            fab, p = None, p0
        if not os.path.exists(p):
            p = os.path.join(GUEST3D_DIR, f"{base}_0.png")
        if not os.path.exists(p):
            _GST[key] = None
        else:
            from PIL import ImageEnhance
            im = Image.open(p).convert("RGBA")
            if fab:
                im = LB.sintetizar(Image.open(p0).convert("RGBA"), im, fab.group(1))
                viejas = [k_ for k_ in _GST if re.search(r"1[AEO]\d$", str(k_[1]))]
                for k_ in viejas[:max(0, len(viejas) - 40)]:  # memoria: solo las últimas
                    del _GST[k_]
            a = im.getchannel("A").point(lambda v: 0 if v < 60 else v)  # sin la sombra tenue (caja gris)
            im = ImageEnhance.Contrast(ImageEnhance.Color(im.convert("RGB")).enhance(1.15)).enhance(1.08).convert("RGBA")
            im.putalpha(a)
            _GST[key] = outline(im.crop(a.point(lambda v: 255 if v > 40 else 0).getbbox()))
    im = _GST[key]
    if im is None:
        return None
    hh = int(h * k)
    ww = max(1, int(im.width * hh / im.height))
    if ww > hh * 1.6 and not name.startswith("Rosaura"):  # ballena, murciélago, mariposa: que no ocupen media pantalla
        hh = int(hh * hh * 1.6 / ww)
        ww = max(1, int(im.width * hh / im.height))
    return im.resize((ww, hh), Image.BILINEAR)


def has_prop(it):
    return bool(it.get("sp") and OBJ3D_DIR and os.path.exists(os.path.join(OBJ3D_DIR, it["sp"] + ".png")))
SKY = {"plaza_tarde": ((255, 204, 190), (255, 226, 170)), "meadow_tarde": ((255, 204, 190), (255, 226, 170)), "meadow": ((120, 195, 255), (215, 240, 255)), "night": ((25, 35, 95), (95, 80, 160)),
       "xmas": ((25, 35, 95), (95, 80, 160)), "pueblo_navidad": ((25, 35, 95), (95, 80, 160)), "pueblo_sinestrella": ((25, 35, 95), (95, 80, 160)), "snow": ((165, 205, 250), (235, 245, 255)), "valle_dinos": ((84, 178, 255), (206, 240, 255)),
       "plaza": ((96, 186, 255), (214, 243, 255)), "noche_bosque": ((25, 35, 95), (95, 80, 160)), "bosque": ((112, 196, 250), (226, 247, 240)), "playa": ((84, 184, 255), (222, 246, 255)), "desierto": ((70, 176, 255), (255, 236, 196)), "desierto_seco": ((70, 176, 255), (255, 236, 196)), "noche_desierto": ((16, 22, 82), (116, 84, 160)), "noche_desierto_seco": ((16, 22, 82), (116, 84, 160)), "noche_playa": ((14, 20, 72), (92, 74, 156)), "noche_nieve": ((18, 28, 88), (92, 96, 178)), "noche_plaza": ((22, 32, 92), (95, 80, 160)), "valle_tarde": ((120, 120, 215), (255, 196, 140)), "valle_noche": ((18, 28, 88), (88, 84, 170)),
       "cave": ((60, 40, 95), (30, 20, 50)), "sea": ((110, 200, 250), (25, 90, 175)),
       "show": ((110, 55, 190), (60, 20, 120)), "room": ((255, 230, 210), (255, 220, 190))}


def outline(im, px=7, col=(45, 35, 70)):
    """Sin borde negro (26/12): los objetos e invitados llevan apenas una sombra fina de su propio color, por dentro, y la
    luz del escenario (_luz), igual que los personajes. BOMBOLIN_CONTORNO=1 vuelve al contorno oscuro de antes."""
    from PIL import ImageFilter
    if os.environ.get("BOMBOLIN_CONTORNO") != "1":
        a = im.getchannel("A")
        g = max(1.5, 0.012 * max(im.size))
        den = np.asarray(a.filter(ImageFilter.GaussianBlur(g)), np.float32) / 255
        k = 1 - 0.30 * np.clip(1 - den, 0, 0.6) / 0.6  # 30 % más oscuro justo en el borde
        arr = np.asarray(im.convert("RGBA")).copy()
        arr[..., :3] = (arr[..., :3] * k[..., None]).astype(np.uint8)
        return Image.fromarray(arr, "RGBA")
    a = im.getchannel("A").point(lambda v: 255 if v > 90 else 0)
    big = a.filter(ImageFilter.MaxFilter(px * 2 + 1)).filter(ImageFilter.GaussianBlur(1.5))
    out = Image.new("RGBA", im.size, col + (0,))
    out.putalpha(big.point(lambda v: int(v * 0.85)))
    out.alpha_composite(im)
    return out


def load_3d_sprites(d):
    """Carga los sprites 3D y los recorta con el mismo cuadro por personaje (sin saltos entre estados)."""
    import glob as _g
    files = {}
    for p in _g.glob(os.path.join(d, "*.png")):
        parts = os.path.basename(p)[:-4].split("_")
        files[tuple(parts)] = p
    by_char = {}
    for k in files:
        by_char.setdefault(k[0], []).append(k)
    sp = {}
    for c, keys in by_char.items():
        from PIL import ImageEnhance
        ims = {}
        for k in keys:
            im = Image.open(files[k]).convert("RGBA")
            a = im.getchannel("A")
            if STYLE2:
                rgb = ImageEnhance.Contrast(ImageEnhance.Color(im.convert("RGB")).enhance(1.15)).enhance(1.08)
                im = rgb.convert("RGBA")
                im.putalpha(a)
                im = outline(im)
            else:
                rgb = ImageEnhance.Contrast(ImageEnhance.Color(im.convert("RGB")).enhance(1.35)).enhance(1.06)
                im = rgb.convert("RGBA")
                im.putalpha(a)
            ims[k] = im
        boxes = [im.getchannel("A").point(lambda v: 255 if v > 60 else 0).getbbox() for im in ims.values()]
        boxes = [b for b in boxes if b]
        box = (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))
        for k, im in ims.items():
            im = im.crop(box)
            if c == "LULA":
                sp[(c, k[1], int(k[2]), int(k[3]))] = im
            elif c == "ZUMBI":
                sp[(c, int(k[1]), int(k[2]), int(k[3]))] = im
            else:
                sp[(c, int(k[1]), int(k[2]))] = im
    return sp


_SHD = {}


def soft_shadow(w, strength):
    """Sombra elíptica difuminada (cacheada por tamaño): oscura al centro, suave en los bordes."""
    from PIL import ImageFilter
    w = max(20, int(w) // 8 * 8)
    q = round(strength * 10) / 10
    k = (w, q)
    if k not in _SHD:
        h = max(8, int(w * 0.16))
        pad = max(int(w * 0.12), 12)  # (2/1) las chicas se cortaban en cuadrado
        m = Image.new("L", (w * 2 + pad * 2, h * 2 + pad * 2), 0)
        ImageDraw.Draw(m).ellipse([pad, pad, pad + w * 2, pad + h * 2], fill=int(255 * q))
        m = m.filter(ImageFilter.GaussianBlur(max(3, w * 0.07)))
        core = Image.new("L", m.size, 0)
        ImageDraw.Draw(core).ellipse([pad + w * 0.45, pad + h * 0.55, pad + w * 1.55, pad + h * 1.45], fill=int(255 * q * 0.6))
        core = core.filter(ImageFilter.GaussianBlur(max(2, w * 0.03)))
        from PIL import ImageChops
        a = ImageChops.add(m, core)
        im = Image.new("RGBA", m.size, (30, 25, 40, 0))
        im.putalpha(a)
        _SHD[k] = im
    return _SHD[k]


def vignette(im, k=0.28):
    W, H = im.size
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    m = 1 - k * np.clip(r - 0.6, 0, 1) ** 1.6
    arr = (np.asarray(im.convert("RGB")).astype(np.float32) * m[..., None]).clip(0, 255).astype(np.uint8)
    return Image.fromarray(arr)


_VIG = {}


def vignette_fast(im, k=0.28):
    """La misma viñeta, con la máscara en caché por tamaño (se aplica cuadro a cuadro en el mundo 3D)."""
    W, H = im.size
    if (W, H, k) not in _VIG:
        yy, xx = np.mgrid[0:H, 0:W]
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        _VIG[(W, H, k)] = (1 - k * np.clip(r - 0.6, 0, 1) ** 1.6).astype(np.float32)[..., None]
    if rapido.ON:
        return rapido.vineta(im, _VIG[(W, H, k)])
    arr = (np.asarray(im.convert("RGB")).astype(np.float32) * _VIG[(W, H, k)]).clip(0, 255).astype(np.uint8)
    return Image.fromarray(arr)


_TRACK = {}


def track_layers(W, H):
    """Capas de la pista de carrera (3d/carrera.py): cerca (rápida) y lejos (lenta), repetidas sin costura."""
    if (W, H) in _TRACK:
        return _TRACK[(W, H)]
    res = None
    pn = os.path.join(BG3D_DIR or "", "track_near_h.png")
    pf = os.path.join(BG3D_DIR or "", "track_far_h.png")
    if W > H and os.path.exists(pn) and os.path.exists(pf):
        from PIL import ImageEnhance, ImageFilter

        def prep(p, blur):
            im = Image.open(p).convert("RGBA").resize((2 * W, H), Image.LANCZOS)
            im = ImageEnhance.Color(im).enhance(1.12 if STYLE2 else 1.2)
            if blur:  # desenfoque suave premultiplicado (sin bordes oscuros contra el cielo)
                a = np.asarray(im).astype(np.float32) / 255
                pm = a.copy()
                pm[..., :3] *= pm[..., 3:4]
                bl = np.asarray(Image.fromarray((pm * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(blur)))
                bl = bl.astype(np.float32) / 255
                al = np.maximum(bl[..., 3:4], 1e-4)
                out = np.concatenate([np.clip(bl[..., :3] / al, 0, 1), bl[..., 3:4]], -1)
                im = Image.fromarray((out * 255).astype(np.uint8), "RGBA")
            dbl = Image.new("RGBA", (4 * W, H))
            dbl.paste(im, (0, 0))
            dbl.paste(im, (2 * W, 0))
            return dbl
        c1, c2 = SKY["meadow"]
        sky = vgrad(W, H, c1, c2).convert("RGBA")
        yy, xx = np.mgrid[0:H, 0:W]
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        vig = (1 - 0.28 * np.clip(r - 0.6, 0, 1) ** 1.6).astype(np.float32)[..., None]
        res = dict(near=prep(pn, 2.2 if STYLE2 else 0), far=prep(pf, 3.0 if STYLE2 else 0), sky=sky, vig=vig)
    _TRACK[(W, H)] = res
    return res


def background(theme, W, H, seed):
    key = {"board": "meadow", "title": "meadow", "track": "meadow"}.get(theme, theme)
    if BG3D_DIR:
        p = os.path.join(BG3D_DIR, f"{key}_{'h' if W > H else 'v'}.png")
        if os.path.exists(p):
            c1, c2 = SKY.get(key, SKY["meadow"])
            im = vgrad(W, H, c1, c2).convert("RGBA")
            if key in ("night", "xmas"):
                rng = np.random.default_rng(seed)
                dd = ImageDraw.Draw(im)
                for _ in range(int(W * H / 9000)):
                    x, y = rng.integers(0, W), rng.integers(0, int(H * 0.5))
                    r = rng.integers(2, 5)
                    dd.ellipse([x, y, x + r, y + r], fill=(255, 250, 210, 255))
            im.alpha_composite(Image.open(p).convert("RGBA").resize((W, H)))
            from PIL import ImageEnhance
            im = ImageEnhance.Color(im.convert("RGB")).enhance(1.12 if STYLE2 else 1.2)
            if STYLE2 and theme not in ("title", "board"):
                from PIL import ImageFilter
                im = im.filter(ImageFilter.GaussianBlur(2.2))
                im = vignette(im)
            if theme == "title":
                from PIL import ImageFilter
                im = im.filter(ImageFilter.GaussianBlur(6))
            if theme == "board":
                d = ImageDraw.Draw(im, "RGBA")
                bx0, by0, bx1, by1 = board_box(W, H)
                d.rounded_rectangle([bx0 - 4, by0 + 14, bx1 + 30, by1 + 44], 30, fill=(0, 0, 0, 70))
                d.rounded_rectangle([bx0 - 18, by0 - 18, bx1 + 18, by1 + 18], 30, fill=(150, 100, 60))
                d.rounded_rectangle([bx0 - 18, by0 - 18, bx1 + 18, by0 - 4], 20, fill=(185, 130, 80))
                d.rounded_rectangle([bx0, by0, bx1, by1], 20, fill=(40, 90, 70))
                rng = np.random.default_rng(seed)
                for _ in range(6):
                    x, y = rng.uniform(bx0 + 40, bx1 - 200), rng.uniform(by0 + 30, by1 - 60)
                    d.arc([x, y, x + 150, y + 50], 180, 360, fill=(220, 240, 220, 120), width=4)
            return im
    return background2d(theme, W, H, seed)


def background2d(theme, W, H, seed):
    rng = np.random.default_rng(seed)
    gy = 0.72 * H if W > H else 0.70 * H  # horizonte
    if theme in ("night", "xmas"):
        im = vgrad(W, H, (35, 45, 115), (105, 90, 170))
    elif theme == "cave":
        im = vgrad(W, H, (70, 50, 110), (30, 20, 50))
    elif theme == "snow":
        im = vgrad(W, H, (175, 215, 255), (235, 245, 255))
    elif theme == "room":
        im = vgrad(W, H, (255, 236, 210), (255, 220, 190))
    elif theme == "sea":
        im = vgrad(W, H, (120, 210, 255), (25, 90, 175))
    elif theme == "show":
        im = vgrad(W, H, (125, 65, 205), (60, 20, 120))
    elif theme == "title":
        im = vgrad(W, H, (130, 205, 255), (255, 240, 200))
    else:
        im = vgrad(W, H, (125, 200, 255), (205, 240, 255))
    d = ImageDraw.Draw(im, "RGBA")
    m = min(W, H)
    if theme in ("meadow", "board", "title"):
        d.ellipse([0.80 * W, 0.06 * H, 0.80 * W + 0.17 * m, 0.06 * H + 0.17 * m], fill=(255, 225, 90))
        for cx, cy in [(0.12, 0.14), (0.45, 0.08), (0.68, 0.18)]:
            for dx, dy, r in [(0, 0, 0.055), (0.06, -0.02, 0.065), (0.125, 0, 0.05)]:
                x, y, rr = (cx + dx * m / W) * W, (cy + dy) * H, r * m
                d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, 235))
        d.ellipse([-0.35 * W, gy - 0.06 * H, 0.65 * W, gy + 1.4 * H], fill=(125, 210, 115))
        d.ellipse([0.35 * W, gy - 0.02 * H, 1.35 * W, gy + 1.4 * H], fill=(100, 192, 98))
        for _ in range(int(W / 25)):
            x, y = rng.integers(0, W), rng.integers(int(gy + 0.04 * H), H)
            c = [(255, 120, 150), (255, 230, 90), (255, 255, 255), (180, 140, 255)][rng.integers(0, 4)]
            r = m * 0.008
            d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    if theme in ("night", "xmas"):
        for _ in range(int(W * H / 12000)):
            x, y = rng.integers(0, W), rng.integers(0, int(gy))
            r = rng.integers(2, 5)
            d.ellipse([x, y, x + r, y + r], fill=(255, 250, 200, 220))
        d.ellipse([0.80 * W, 0.07 * H, 0.80 * W + 0.15 * m, 0.07 * H + 0.15 * m], fill=(255, 245, 190))
        d.ellipse([0.78 * W, 0.05 * H, 0.78 * W + 0.13 * m, 0.05 * H + 0.13 * m], fill=(35, 45, 115))
        ground = (240, 245, 255) if theme == "xmas" else (70, 60, 130)
        d.ellipse([-0.3 * W, gy - 0.03 * H, 1.3 * W, gy + 1.5 * H], fill=ground)
        if theme == "xmas":
            for _ in range(int(W * H / 9000)):
                x, y = rng.integers(0, W), rng.integers(0, H)
                d.ellipse([x, y, x + 6, y + 6], fill=(255, 255, 255, 200))
            for i in range(14):  # guirnalda de luces
                x = W * (i + 0.5) / 14
                y = 0.04 * H + 0.03 * H * math.sin(i * 0.9)
                c = [(255, 90, 90), (255, 220, 80), (110, 210, 110), (90, 160, 255)][i % 4]
                d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=c)
    if theme == "sea":
        for _ in range(30):
            x, y, r = rng.integers(0, W), rng.integers(0, int(gy)), rng.integers(8, 28)
            d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 255, 255, 120), width=4)
        d.rectangle([0, gy + 0.04 * H, W, H], fill=(240, 210, 140))
        for x in range(40, W, int(W / 10)):
            d.polygon([(x, gy + 0.04 * H), (x + 30, gy - 0.12 * H), (x + 60, gy + 0.04 * H)], fill=(60, 180, 110))
    if theme == "show":
        for i in range(14):
            a = i / 14 * 2 * math.pi
            d.polygon([(W / 2, H * 0.45), (W / 2 + 2 * W * math.cos(a), H * 0.45 + 2 * W * math.sin(a)),
                       (W / 2 + 2 * W * math.cos(a + 0.2), H * 0.45 + 2 * W * math.sin(a + 0.2))], fill=(255, 255, 255, 25))
        d.ellipse([0.15 * W, gy + 0.02 * H, 0.85 * W, gy + 0.22 * H], fill=(255, 200, 80), outline=(255, 255, 255), width=8)
    if theme == "snow":
        d.ellipse([-0.3 * W, gy - 0.05 * H, 1.3 * W, gy + 1.5 * H], fill=(255, 255, 255))
        for _ in range(int(W * H / 8000)):
            x, y = rng.integers(0, W), rng.integers(0, int(gy))
            d.ellipse([x, y, x + 7, y + 7], fill=(255, 255, 255, 230))
    if theme == "cave":
        for x in range(0, W, int(W / 20)):
            h = rng.integers(int(0.06 * H), int(0.2 * H))
            d.polygon([(x, 0), (x + W / 40, h), (x + W / 20, 0)], fill=(120, 100, 160))
        for _ in range(16):
            x, y = rng.integers(0, W), rng.integers(int(0.15 * H), int(gy))
            c = [(120, 255, 230, 200), (255, 150, 230, 200), (255, 240, 120, 200)][rng.integers(0, 3)]
            s = m * 0.02
            d.polygon([(x, y), (x + s, y + 2 * s), (x, y + 4 * s), (x - s, y + 2 * s)], fill=c)
        d.rectangle([0, gy + 0.02 * H, W, H], fill=(90, 70, 120))
    if theme == "room":
        d.rectangle([0, gy + 0.02 * H, W, H], fill=(200, 150, 110))
        for x in range(0, W, int(W / 14)):
            d.line([x, gy + 0.02 * H, x, H], fill=(180, 130, 95), width=4)
        wx = 0.70 * W
        d.rounded_rectangle([wx, 0.12 * H, wx + 0.18 * W, 0.12 * H + 0.30 * H], 20, fill=(170, 220, 255),
                            outline=(255, 255, 255), width=12)
        d.line([wx + 0.09 * W, 0.12 * H, wx + 0.09 * W, 0.42 * H], fill=(255, 255, 255), width=8)
        d.rounded_rectangle([0.08 * W, 0.18 * H, 0.22 * W, 0.40 * H], 14, fill=(170, 222, 255), outline=(200, 140, 90), width=8)
        # el cuadro tiene un dibujo (antes era un rectángulo vacío): sol y colinas
        cu = Image.new("RGBA", (int(0.14 * W) - 16, int(0.22 * H) - 16), (0, 0, 0, 0))
        dc, cw_, ch_ = ImageDraw.Draw(cu), int(0.14 * W) - 16, int(0.22 * H) - 16
        dc.ellipse([0.64 * cw_, 0.12 * ch_, 0.64 * cw_ + 0.3 * ch_, 0.42 * ch_], fill=(255, 205, 50, 255))
        dc.ellipse([-0.35 * cw_, 0.62 * ch_, 0.75 * cw_, 1.7 * ch_], fill=(120, 205, 90, 255))
        dc.ellipse([0.35 * cw_, 0.72 * ch_, 1.4 * cw_, 1.8 * ch_], fill=(90, 180, 80, 255))
        d._image.paste(cu, (int(0.08 * W) + 8, int(0.18 * H) + 8), cu)
    if theme == "board":
        bx0, by0, bx1, by1 = (0.25 * W, 0.06 * H, 0.75 * W, 0.50 * H) if W > H else (0.06 * W, 0.20 * H, 0.94 * W, 0.52 * H)
        d.rounded_rectangle([bx0 - 18, by0 - 18, bx1 + 18, by1 + 18], 30, fill=(150, 100, 60))
        d.rounded_rectangle([bx0, by0, bx1, by1], 20, fill=(40, 90, 70))
        for _ in range(6):
            x, y = rng.uniform(bx0 + 40, bx1 - 200), rng.uniform(by0 + 30, by1 - 60)
            d.arc([x, y, x + 150, y + 50], 180, 360, fill=(220, 240, 220, 120), width=4)
    return im


def cam_crop(img, cx, cy, z, W, H, modo=Image.BILINEAR):
    if z <= 1.001:
        return img
    cw, ch = W / z, H / z
    x0 = min(max(cx - cw / 2, 0), W - cw)
    y0 = min(max(cy - ch / 2, 0), H - ch)
    return img.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), modo)


def board_box(W, H):
    return (0.25 * W, 0.06 * H, 0.75 * W, 0.50 * H) if W > H else (0.06 * W, 0.20 * H, 0.94 * W, 0.52 * H)


# ------------------------------------------------------------------ armado del episodio (audio + línea de tiempo)
def cielo_tarde(im):
    """Atardecer de la plaza y el jardín: lila arriba, rosa al medio y dorado en el horizonte, con resplandor del sol
    que baja (2/1: antes eran dos colores casi iguales y se veía como un papel naranja)."""
    w, h = im.size
    f = np.linspace(0.0, 1.0, h)
    pasos = (0.0, 0.20, 0.36, 0.48, 1.0)
    cols = ((150, 138, 236), (226, 160, 226), (255, 178, 178), (255, 226, 158), (255, 232, 176))
    g = np.stack([np.interp(f, pasos, [c[i] for c in cols]) for i in range(3)], -1)[:, None, :].repeat(w, 1)
    xx, yy = np.meshgrid(np.linspace(0, 1, w), f)
    r = np.exp(-(((xx - 0.74) / 0.30) ** 2 + ((yy - 0.42) / 0.20) ** 2))[..., None] * 0.55
    g = g * (1 - r) + np.float32((255, 244, 196)) * r
    return Image.fromarray(g.clip(0, 255).astype(np.uint8)).convert("RGBA")


def cielo_noche(im):
    """Estrellas de distinto tamaño, color y brillo con halo, y una franja suave de vía láctea (28/12; antes, puntos iguales)."""
    W, H = im.size
    a = np.asarray(im.convert("RGB"), np.float32)
    rng = np.random.default_rng(7)
    lz, k = np.zeros((H, W, 3), np.float32), H / 1440
    tonos = np.array([(255, 250, 225), (215, 230, 255), (255, 226, 196), (240, 220, 255)], np.float32)
    for n, r0, r1, b0, b1 in ((520, 0.6, 1.0, 0.25, 0.7), (150, 1.2, 1.9, 0.5, 0.95), (26, 2.4, 3.4, 0.9, 1.0)):
        for _ in range(n):
            x, y = int(rng.integers(0, W)), int(H * 0.62 * rng.random() ** 1.25)
            r, b, c = float(rng.uniform(r0, r1)) * k * 1.25, float(rng.uniform(b0, b1)), tonos[rng.integers(0, 4)]
            m = int(r * 6) + 2
            x0, x1, y0, y1 = max(0, x - m), min(W, x + m + 1), max(0, y - m), min(H, y + m + 1)
            gy, gx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
            d2 = (gx - x) ** 2 + (gy - y) ** 2
            lz[y0:y1, x0:x1] += (np.exp(-d2 / (2 * r * r)) * b + np.exp(-d2 / (2 * (2.6 * r) ** 2)) * b * 0.22)[..., None] * c
    import cv2
    n = np.zeros((H // 8, W // 8), np.float32)
    for q, w in ((3, 1.0), (7, 0.6), (15, 0.35)):
        n += cv2.resize(rng.random((q, q * 2)).astype(np.float32), (W // 8, H // 8), interpolation=cv2.INTER_CUBIC) * w
    n = np.clip((n - n.min()) / (n.max() - n.min()) * 1.5 - 0.35, 0, 1)
    gy, gx = np.mgrid[0:H // 8, 0:W // 8].astype(np.float32)
    d = (gy / (H // 8) - (0.42 - 0.34 * gx / (W // 8))) / 0.15
    lz += cv2.resize(n * np.exp(-d * d), (W, H), interpolation=cv2.INTER_CUBIC)[..., None] * np.array([58, 50, 92], np.float32)
    return Image.fromarray(np.clip(a + lz, 0, 255).astype(np.uint8)).convert("RGBA")


def parse_cast(cast):
    chars, guests, mood = [], [], "calm"
    for tok in cast.replace("Añito orejeras", "Añito_orejeras").split():
        if tok.startswith("G:"):
            guests.append(tok[2:].replace("_", " "))
        else:
            k, _, md = tok.partition(":")
            chars.append(k)
            if k == "LULA" and md:
                mood = md
    return chars, guests, mood


def build_timeline(ep, lang, vdir, cache, scene_range=None, short=False):
    """Devuelve (segmentos, eventos, audio_voz, duración). Cada segmento es una escena o tarjeta."""
    t = TXT[lang]
    li = 1 if lang == "es" else 2
    segs = []
    if scene_range is None:
        story = list(range(len(ep["s"])))
    else:
        story = list(range(scene_range[0], scene_range[1] + 1))

    def scene_seg(i):
        th, props, cast, lines = ep["s"][i]
        chars, guests, mood = parse_cast(cast)
        return dict(kind="scene", theme=th, props=props, chars=chars, guests=guests, mood=mood,
                    lines=[(x[0].replace("_", " "), x[1] if lang == "es" else x[2]) for x in lines],
                    idx=i)

    if short:
        for i in story:
            segs.append(scene_seg(i))
        segs.append(dict(kind="scene", theme=ep["s"][story[0]][0], props=[ep["sticker"]], chars=["PIPO", "ABU"],
                         guests=[], mood="happy", lines=[("ABU", t["full"]), ("ALL", t["jingle"])], idx=-1, closing=True))
    else:
        segs.append(scene_seg(story[0]))  # arranque directo (gancho), sin presentación antes
        segs.append(dict(kind="title", lines=[("ALL", t["intro"]), ("ABU", ep["tes"] if lang == "es" else ep["ten"])]))
        for i in story[1:]:
            segs.append(scene_seg(i))
        mini, song, game = EXTRAS[ep["n"]]
        lbl = t["know"] if mini.startswith("B") else t["tale"]
        segs.append(dict(kind="bumper", icon="📚" if not mini.startswith("B") else "💡", label=lbl, lines=[("ABU", lbl)]))
        segs += library_segments(mini)
        segs.append(dict(kind="bumper", icon="🎵", label=t["sing"], lines=[("ABU", t["sing"])]))
        segs += library_segments(song)
        segs.append(dict(kind="bumper", icon="🎲", label=t["play"], lines=[("ABU", t["play"])]))
        segs += library_segments(game)
        nxt = EPISODES.get(ep["n"] + 1)
        tease = t["next"].format(t=(nxt["tes"] if lang == "es" else nxt["ten"])) if nxt else t["last"]
        segs.append(dict(kind="album", lines=[("PIPO", t["sticker"]),
                                              ("ABU", t["learned"].format(l=(ep["les"] if lang == "es" else ep["len"]))),
                                              ("ALL", t["jingle"]), ("ABU", tease)]))
        segs.append(dict(kind="end", lines=[]))

    events = []
    tt = 0.05
    for si, sg in enumerate(segs):
        sg["t0"] = tt if si else 0.0
        if si == 0:
            sg["sin_entrada"] = True  # el primer cuadro = la miniatura: los personajes ya están en su lugar
        if sg["kind"] in ("title",):
            tt += 0.6
        for sp, text in sg["lines"]:
            if sp == "ALL":
                a = R.chorus(text, vdir, cache)
            elif sp.startswith("G:"):
                g = sp[2:]
                a = R.tts(R.GUESTS.get(g, (None, "GM"))[1], text, vdir, cache, echo=(g == "Eco"))
            else:
                a = R.tts(sp, text, vdir, cache)
            events.append(dict(t=tt, a=a, sp=sp, text=text, seg=si))
            tt += len(a) / SR + 0.6
        if sg["kind"] == "end":
            tt += 4.0
        elif sg["kind"] == "title":
            tt = max(tt, sg["t0"] + 5.5)
        elif sg["kind"] == "bumper":
            tt = max(tt, sg["t0"] + 2.6)
        else:
            tt = max(tt, sg["t0"] + 3.0) + (1.2 if not short else 0.2)
        sg["t1"] = tt
    total = tt + 0.3
    return segs, events, total


def mix_audio(segs, events, total, fmt_short):
    n = int(total * SR) + SR
    voice = np.zeros(n, np.float32)
    for ev in events:
        if ev.get("mute"):
            continue
        a = int(ev["t"] * SR)
        voice[a:a + len(ev["a"])] += ev["a"][: n - a]
    for sg in segs:  # canciones: el audio completo del pedacito
        bed = (sg.get("clip") or {}).get("bed")
        if bed is not None:
            a = int(sg["t0"] * SR)
            voice[a:a + len(bed)] += bed[: max(0, n - a)] * 0.9
    mus = R.music(total + 1, "F" if fmt_short else "A", False)[:n]
    # la música sube en la presentación, en las transiciones y en el final; baja con las voces
    env = np.full(n, 0.06, np.float32)
    for sg in segs:
        if sg["kind"] in ("title", "end", "bumper"):
            env[int(sg["t0"] * SR):int(sg["t1"] * SR)] = 0.16
        if sg.get("clip"):
            env[int(sg["t0"] * SR):int(sg["t1"] * SR)] = 0.0
    k = int(0.5 * SR)
    c = np.cumsum(np.concatenate([[0.0], env.astype(np.float64)]))
    lo = np.clip(np.arange(n) - k // 2, 0, n)
    hi = np.clip(np.arange(n) + k // 2, 0, n)
    env = ((c[hi] - c[lo]) / np.maximum(hi - lo, 1)).astype(np.float32)
    mix = voice + mus[:n] * env
    for sg in segs:
        if sg.get("kind") == "scene" and sg.get("theme") == "board":
            s = R.sfx("tin") * 0.3
            a = int((sg["t0"] + 0.1) * SR)
            mix[a:a + len(s)] += s[: max(0, n - a)]
        if sg.get("kind") == "album":
            s = R.sfx("yay") * 0.25
            a = int((sg["t0"] + 0.2) * SR)
            mix[a:a + len(s)] += s[: max(0, n - a)]
    for ev in events:
        if ev["sp"] == "TOTO" and ev["text"].startswith(("¡Uy", "Uh-oh")):
            s = R.sfx("boing") * 0.25
            a = int(ev["t"] * SR)
            mix[a:a + len(s)] += s[: max(0, n - a)]
    return np.tanh(mix * 1.1) * 0.95


def talk_env(events, nf):
    talk = {}
    hop = SR // FPS
    for ev in events:
        keys = ["PIPO", "TOTO", "LULA", "ZUMBI"] if ev["sp"] == "ALL" else [ev["sp"]]
        sq = ev["a"].astype(np.float64) ** 2
        nb = len(sq) // hop
        rms = np.sqrt(sq[:nb * hop].reshape(nb, hop).mean(1)) if nb else np.zeros(0)
        f0 = int(ev["t"] * FPS)
        for k in keys:
            arr = talk.setdefault(k, np.zeros(nf, np.float32))
            m = max(0, min(len(rms), nf - f0))
            arr[f0:f0 + m] = np.maximum(arr[f0:f0 + m], rms[:m])
    return talk


# ------------------------------------------------------------------ dibujo de cuadros
BASE_H = {"PIPO": 0.50, "TOTO": 0.45, "LULA": 0.31, "ZUMBI": 0.25, "ABU": 0.50}
LIFT = {"LULA": 0.33, "ZUMBI": 0.30}
# hacia dónde mira cada sprite en reposo (-1 = izquierda de la pantalla, 0 = de frente): al caminar hacia el otro
# lado se espeja (Bombolín y Abu Tortu están de tres cuartos; Toto, Lula y Zumbi de frente no se espejan)
FACING = {"PIPO": -1, "ABU": -1}


def gira_en_el_piso(e, ang):
    """Inclina un dibujo sin despegarlo del piso (2/1): rotate(expand) agrega aire abajo y el invitado quedaba flotando,
    tanto más cuanto más ancho (el camello, 5 % de su alto)."""
    e = e.rotate(ang, resample=Image.BICUBIC, expand=True)
    b = e.getchannel("A").point(lambda v: 255 if v > 60 else 0).getbbox()
    return e.crop((0, 0, e.width, b[3])) if b else e


class Painter:
    def __init__(self, W, H, ep, lang, segs, events, nf, short):
        self.W, self.H, self.ep, self.lang, self.segs, self.events, self.short = W, H, ep, lang, segs, events, short
        LB.poner(events, SR)  # el tiempo de cada letra de cada voz: bocas, números, acciones en una palabra
        self.sp = load_3d_sprites(SPRITE_DIR) if SPRITE_DIR else build_sprites()
        from rig import load_rigs, load_guest_rigs
        self.rigs = load_rigs(os.environ.get("BOMBOLIN_RIG"), self.sp) if STYLE2 else {}
        self.grigs = load_guest_rigs(os.environ.get("BOMBOLIN_RIG")) if STYLE2 else {}
        self.heads = {}
        self.talk = talk_env(events, nf)
        self.nf = nf
        self.bgs = {}
        rng = np.random.default_rng(ep["n"])
        # parpadeos cada 2,2 a 5 s (26/12): sorteados sueltos caían a veces tres en un segundo
        self.blink = {c: set((np.cumsum(rng.uniform(2.2, 5.0, int(nf / FPS / 3) + 2)) * FPS).astype(int)) for c in BASE_H}
        self.logo = Image.open(LOGO).convert("RGBA") if os.path.exists(LOGO) else None
        self.prev_last = None
        self.cur_ev = None
        self.last_pos = {}
        self.hide = {}
        self.box = {}
        self.cbox = {}  # caja para la cámara: sin el giro de las acciones (caer, girar), así la cámara no salta
        self.variant = {}
        self.race, self.race_cur, self.race_v, self.race_off, self.race_li = {}, None, 0.0, 0.0, (-1, 9.0)
        off = 0.0
        for si, s in enumerate(segs):
            r = s.get("race")
            if not r or not STYLE2 or not track_layers(W, H):
                continue
            f0, f1 = int(s["t0"] * FPS), int(s["t1"] * FPS) + 2
            evs = [e["t"] for e in events if e["seg"] == si]
            v, vs, offs, start = r.get("v0", 0.0), [], [], off
            for f in range(f0, f1):
                t = f / FPS
                if "stop_at" in r:  # llegada: frena hasta quedar quieto en la meta
                    v = r.get("v0", 0.0) * max(0.0, 1 - (t - s["t0"]) / r["stop_at"])
                else:
                    li = sum(1 for x in evs if x <= t) - 1
                    vl = r.get("v", [0.0])
                    tgt = r.get("v0", 0.0) if li < 0 else vl[min(li, len(vl) - 1)]
                    v += (tgt - v) * min(1.0, (1 / FPS) / 0.35)
                off += v * W / FPS
                vs.append(v)
                offs.append(off)
            self.race[si] = dict(f0=f0, v=np.array(vs), off=np.array(offs), start=start, end=off, cfg=r)
        # mundo 3D: escenas con dict(mode="mundo") cuyo tema tiene vistas renderizadas (si no, como siempre)
        self.mundo, self.mcur, self._mbg, self._mground = {}, None, {}, {}
        self._seg_luz = False
        self.vivos, self._vivo_peg, self._zd_prev = {}, {}, {}
        self._cielo, self._pirotecnia = None, any(it.get("mode") == "fuegos" for sg in self.segs for it in list(sg.get("ret") or []) + list(sg.get("stage") or []))
        self.zd, self.foot, self._flip = {}, {}, {}
        self.manos = {}
        self._tema_now = ""
        self._lado_prev = {}
        self._yaw_obj = {}  # hacia dónde mira cada uno (para lo que lleva en la mano)
        self._sv = {}  # valores suavizados en el tiempo (ver _suave)
        self._fi = -9
        self._cam_st = None
        self._inv = {}  # quién está cabeza abajo (su cara queda abajo de la caja)
        self._acc, self._acc_cam, self._si = [], None, 0
        for si, s in enumerate(segs):
            if not s.get("mundo") or s.get("kind") != "scene" or s.get("race"):
                continue
            items = s["chars"] + ["G:" + g for g in s["guests"]]
            evs = [dict(t=e["t"], dur=len(e["a"]) / SR, sp=e["sp"], text=e["text"]) for e in events if e["seg"] == si]
            cfg = dict(s["mundo"], accion=[it for it in (s.get("stage") or []) if it.get("mode") == "accion"],
                       stage=s.get("stage") or [])
            esc = MW.Escena(s["theme"], cfg, items, evs, s["t0"], W, H, label=str(s.get("key", si)))
            esc.desde_inicio = bool(s.get("plano_desde_inicio"))  # el plano de la 1.ª frase rige desde el cuadro 0
            if esc.ok:
                self.mundo[si] = esc
                st_ = s.get("stage") or []
                if any(it.get("mode") in ("vivo", "caja", "momento") for it in st_):  # objetos con vida propia (vivos.py)
                    self.vivos[si] = VV.Vivos(st_, evs, esc, OBJ3D_DIR, outline=lambda im: outline(im, px=5),
                                              realzar=_realzar)

    def _labios(self, c, fi):
        """Boca según las letras de la voz (labios.py, 1/1/2027): 0, «1A3»… o None si ninguna voz suya con tiempos suena ahora.
        En los coros («ALL») cantan y cuentan todos los que están, también Abu y los invitados."""
        if not hasattr(self, "_voces"):
            self._voces = sorted((e["t"] - 0.1, e["t"] + len(e["a"]) / SR + 0.3, k, e) for k, e in enumerate(self.events) if e.get("text"))
        t, v = fi / FPS, None
        for a, b, _, e in self._voces:
            if a > t:
                break
            if b > t and (e["sp"] == c or e["sp"] == "ALL" and "dormid" not in c):
                m = LB.boca(e, t, SR)
                v = m if v is None or (m and not v) else v
        return v

    def boca(self, c, fi, is_sp):
        """Boca abierta o cerrada: se abre en tramos de 1/8 s (uno sí, uno no) mientras suena su voz. Se decide
        por tramo entero con el volumen promedio del tramo (antes, cuadro por cuadro: al final de una frase el
        volumen cruzaba el umbral un solo cuadro y la boca se abría 1/60 s sin sonido)."""
        v = self._labios(c, fi)
        if v is not None:
            return v
        arr = self.talk.get(c)
        if not is_sp or arr is None:
            return 0
        slot = int(fi * 8 // FPS)
        if slot % 2:
            return 0
        a, b = int(math.ceil(slot * FPS / 8)), int(math.ceil((slot + 1) * FPS / 8))
        seg = arr[max(0, a):min(len(arr), b)]
        abre = 1 if len(seg) and float(seg.mean()) > 0.06 else 0
        if not hasattr(self, "_forma"):
            self._forma = {}
        self._forma[c] = self._vocal((slot + 0.5) / 8) if abre and MEJORAS else None
        return abre

    def _sombra_sol(self, frame, s2, px, foot_y, z, air, theme):
        """Mejora 2 (14/12): sombra alargada del personaje, como la proyecta el sol de los escenarios de Blender
        (3d/escenarios.py, sun rot=(0.9, 0.2, 0.6)): sale de los pies hacia atrás y a la izquierda. Es la silueta
        achatada y torcida, borrosa y transparente; la profundidad del escenario la tapa como al personaje."""
        a = s2.getchannel("A")
        k = 3
        noche, tarde = "noche" in (theme or "") or theme in ("xmas", "night", "pueblo_navidad", "cave"), "tarde" in (theme or "")
        w, h = max(2, a.width // k), max(2, int(a.height * (0.40 if tarde else 0.28)) // k)  # sol bajo = sombra larga
        sm = a.resize((w, h), Image.BILINEAR)
        sh = 1.5  # corrimiento a la izquierda por cada píxel de alto
        W2 = w + int(h * sh) + 2
        sm = sm.transform((W2, h), Image.AFFINE, (1, -sh, 0, 0, 1, 0), resample=Image.BILINEAR)
        mg = max(3, int(w * 0.18))  # margen: el borde difuso no se corta en línea recta
        lienzo = Image.new("L", (sm.width + 2 * mg, h + 2 * mg), 0)
        lienzo.paste(sm, (mg, mg))
        sm = lienzo
        # nítida junto a los pies y cada vez más difusa y clara a lo lejos (25/12), como una sombra de verdad
        cerca = np.asarray(sm.filter(ImageFilter.GaussianBlur(max(0.8, w * 0.012))), dtype=np.float32)
        lejos = np.asarray(sm.filter(ImageFilter.GaussianBlur(max(1.5, w * 0.06))), dtype=np.float32)
        t = np.clip((np.arange(sm.height, dtype=np.float32) - mg) / max(1, h - 1), 0, 1)[:, None]  # 1 = los pies
        if air >= 1:
            return  # en el aire (los globos, el camello en brazos): sin sombra dibujada en el cielo
        fuerza = 0.38 * (1 - air) * (0.55 if noche else 1.0)
        al = (cerca * t + lejos * (1 - t)) * (0.55 + 0.45 * t) * fuerza
        img = Image.new("RGBA", sm.size, (14, 20, 60, 0) if noche else (52, 26, 48, 0) if tarde else (25, 25, 55, 0))
        img.putalpha(Image.fromarray(al.clip(0, 255).astype(np.uint8)))
        img = img.resize((img.width * k, img.height * k), Image.BILINEAR)
        xy = (int(px - img.width + mg * k + w * k / 2), int(foot_y - img.height + mg * k + 0.02 * h * k))
        self._put(frame, img, xy, z, eps=max(0.08, 0.6 * self._eps_piso(w * k, z)))

    def _caida(self, frame, c, tt, alto, lift, px, by, z, hh, ww, theme):
        """El piso contesta (2/1/2027, estudio de videos completos): al caer de un salto sale una nubecita baja a los dos costados, y
        vuelan granitos de arena, nieve o pastitos según el lugar. El salto se reconoce solo, por la altura que tenía."""
        if any(x in theme for x in ("room", "cocina", "cuarto", "casaabu", "bath", "show")):
            return
        h = self.__dict__.setdefault("_saltos", {}).setdefault(c, dict(t=-9.0, pico=0.0, ev=[]))
        if not 0 < tt - h["t"] < 0.12:
            h["pico"], h["ev"] = 0.0, []
        h["t"] = tt
        if lift > 0.02 * hh:
            h["pico"] = max(h["pico"], 0.16)
        h["pico"] = max(h["pico"], alto)
        if h["pico"] > 0.05 and alto < 0.3 * h["pico"] and lift <= 0.02 * hh:
            h["ev"].append((tt, px, min(1.0, h["pico"] / 0.16)))
            h["pico"] = 0.0
        elif alto < 0.01 and lift <= 0:
            h["pico"] = 0.0
        h["ev"] = [e for e in h["ev"] if tt - e[0] < 0.5]
        if not h["ev"]:
            return
        noche, nieve = any(x in theme for x in ("noche", "night", "xmas", "pueblo")), any(x in theme for x in ("snow", "nieve", "xmas", "pueblo"))
        arena = "desierto" in theme or "playa" in theme
        col = (238, 244, 255) if nieve else (250, 226, 176) if arena else (232, 226, 196)
        gr = (255, 255, 255) if nieve else (214, 166, 96) if arena else (96, 176, 60)
        if noche:
            col, gr = tuple(int(q * f) for q, f in zip(col, (0.72, 0.74, 0.95))), tuple(int(q * 0.7) for q in gr)
        b0 = 0.36 * ww  # el borde de los pies
        R = int(b0 + 0.42 * hh)
        im = Image.new("RGBA", (2 * R, R), col + (0,))
        d = ImageDraw.Draw(im)
        suelo = R * 0.72
        for t0, x0, f in h["ev"]:
            q = (tt - t0) / 0.5
            s_ = 1 - (1 - q) ** 2
            for j in range(6):
                lado = -1 if j % 2 else 1
                n = math.sin(j * 12.9 + t0 * 78.2) * 43758.5 % 1.0
                x = R + (x0 - px) + lado * (b0 + hh * (0.02 + (0.10 + 0.13 * n) * s_))
                r = hh * (0.030 + 0.055 * s_ * (0.7 + 0.5 * n)) * (0.55 + 0.45 * f)
                y = suelo - r * 0.55 - hh * 0.03 * s_ * n
                d.ellipse([x - r * 1.25, y - r * 0.8, x + r * 1.25, y + r * 0.8], fill=col + (int((235 if arena or nieve else 165) * (0.4 + 0.6 * f) * (1 - q)),))
        im = im.filter(ImageFilter.GaussianBlur(max(0.8, 0.010 * hh)))
        d = ImageDraw.Draw(im)
        for t0, x0, f in h["ev"]:
            e = tt - t0
            for j in range(7):
                n, m = math.sin(j * 7.3 + t0 * 31.7) * 9758.5 % 1.0, math.sin(j * 3.1 + t0 * 57.1) * 5758.5 % 1.0
                lado = -1 if j % 2 else 1
                x = R + (x0 - px) + lado * (b0 + hh * (0.35 + 0.55 * n) * e)
                y = suelo - hh * f * ((0.55 + 0.75 * m) * e - 2.1 * e * e)
                if y > suelo + 0.02 * hh:
                    continue
                r = hh * (0.008 + 0.008 * n)
                d.ellipse([x - r, y - r, x + r, y + r], fill=gr + (int(230 * min(1.0, (0.5 - e) * 6)),))
        self._put(frame, im, (int(px - R), int(by - suelo)), z, eps=0.3)

    def _eps_piso(self, ancho, z=None):
        """Margen de profundidad de una sombra en el piso: su mitad de adelante está más cerca de la cámara que los pies
        (sin este margen el propio piso la cortaba en línea recta)."""
        if self.mcur is None:
            return None
        m = ancho / max(1e-6, self.mcur["V"].ppu(z or 8.0, self.W, self.H))
        return min(1.6, 0.35 * m) if m < 1.2 else min(5.0, 1.6 * m)  # la de un gigante (Rosaura) baja mucho más en la pantalla

    LUZ = {"tarde": ((255, 190, 110), 0.55), "noche": ((150, 190, 255), 0.45), "": ((255, 246, 205), 0.34)}

    def _luz(self, im, theme, quien=None):
        """La luz del escenario sobre el personaje u objeto (25/12): el borde del lado del sol (derecha) brilla, el otro
        lado queda apenas más oscuro y por abajo sube el color del piso. No cambia sus colores ni sus rasgos."""
        if not (MEJORAS and self.mcur is not None) or im.width < 24 or im.height < 24:
            return im
        import cv2
        th = theme or ""
        col, f = self.LUZ["tarde" if "tarde" in th else "noche" if "noche" in th or th in ("night", "xmas") else ""]
        if self.mcur["V"].cfg.get("interior") or "cuarto" in th or "room" in th or "cocina" in th or th in ("bath", "casaabu"):
            f *= 0.5
        key = ("piso", th, self.mcur["vn"])
        if key not in self._mbg:
            big = self.mundo_bg(theme, self.mcur["vn"], self.mcur["V"], self.mcur["ox"])[0]
            m = np.asarray(big.crop((0, int(0.72 * big.height), big.width, big.height)).resize((8, 4)).convert("RGB"), np.float32)
            self._mbg[key] = m.reshape(-1, 3).mean(0)
        piso = self._mbg[key]
        arr = np.array(im)
        h, w = arr.shape[:2]
        q = max(1, int(round(max(w, h) / 320)))
        a = cv2.resize(arr[..., 3], (max(2, w // q), max(2, h // q)), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
        hh_, ww_ = a.shape
        d = 0.022 * max(ww_, hh_)
        M = np.float32([[1, 0, -d], [0, 1, d * 0.8]])
        bl = cv2.GaussianBlur(a, (0, 0), 0.9 * d)
        borde = np.clip(a - cv2.warpAffine(bl, M, (ww_, hh_)), 0, 1)
        opu = np.clip(a - cv2.warpAffine(bl, np.float32([[1, 0, 2 * d], [0, 1, -1.2 * d]]), (ww_, hh_)), 0, 1)
        abajo = np.clip(np.linspace(-0.9, 1, hh_, dtype=np.float32), 0, 1)[:, None] ** 1.5 * 0.14
        sombra = cv2.GaussianBlur(opu, (0, 0), 0.7 * d) * 0.16
        # camuflaje (1/1/2027): si las patas son del mismo color que el piso (Abu en el pasto) no reciben su reflejo y van más oscuras
        cam = 0.0
        if quien:
            kc = ("camu", th, self.mcur["vn"], quien)
            if kc not in self._mbg:
                zo = arr[int(0.72 * h):][arr[int(0.72 * h):, :, 3] > 200][:, :3]
                self._mbg[kc] = float(np.clip(1.5 - np.abs(zo.mean(0) - piso).mean() / 40, 0, 1)) if len(zo) > 50 else 0.0
            cam = self._mbg[kc]
        rgb = np.empty((hh_, ww_, 3), np.float32)  # suma de luz
        pata = np.clip((np.linspace(0, 1, hh_, dtype=np.float32) - 0.55) / 0.3, 0, 1)[:, None] * 0.34 * cam
        gan = (1 - sombra - borde * f * 0.55 - abajo) * (1 - pata)
        abajo = abajo * (1 - cam)
        # volumen (1/1/2027): todo el lado contrario a la luz y la panza quedan en sombra ancha y suave, teñida del ambiente; de noche
        # además baja la luz general. Antes estaban iluminados parejo, como de día en un estudio, y parecían pegados sobre el fondo
        noche = "noche" in th or th in ("night", "xmas")
        g2 = 0.17 * max(ww_, hh_)
        ancho = np.clip(a - cv2.warpAffine(cv2.GaussianBlur(a, (0, 0), g2), np.float32([[1, 0, 0.75 * g2], [0, 1, -0.8 * g2]]), (ww_, hh_)), 0, 1)
        vol = cv2.GaussianBlur(ancho, (0, 0), 0.35 * g2) * (0.44 if noche else 0.40)
        tin = np.float32((0.62, 0.72, 1.0) if noche else (0.86, 0.80, 0.88) if "tarde" in th else (0.80, 0.88, 1.0))
        gen = np.float32((0.87, 0.90, 1.0) if noche else (1.0, 1.0, 1.0))
        g3 = np.empty((hh_, ww_, 3), np.float32)
        for j in range(3):
            rgb[..., j] = borde * f * 0.55 * min(255.0, col[j] * 1.08) + abajo * min(255.0, piso[j] * 1.1)
            g3[..., j] = gan * gen[j] * (1 - vol * (1.45 - 0.9 * tin[j]))
        g3 = cv2.resize(g3, (w, h), interpolation=cv2.INTER_LINEAR)
        rgb = cv2.resize(rgb, (w, h), interpolation=cv2.INTER_LINEAR)
        arr[..., :3] = cv2.add(cv2.multiply(arr[..., :3].astype(np.float32), g3), rgb).clip(0, 255).astype(np.uint8)
        return Image.fromarray(arr, "RGBA")

    def _reluz(self, layer, theme, vn, big, cx, cy, z):
        """Mejora 1 (14/12): los personajes y objetos toman un poco del color y la luz del escenario (el rosado
        del cuarto, el azul de la nieve, la noche), así no parecen pegados encima."""
        key = ("tinte", theme, vn)
        if key not in self._mbg:
            m = np.asarray(big.resize((64, 36)).convert("RGB"), dtype=np.float32).reshape(-1, 3).mean(0)
            col = m / max(1.0, m.max())
            lum = float(m.mean()) / 255
            b = min(1.0, 0.86 + 0.22 * lum)
            self._mbg[key] = np.clip((0.82 + 0.18 * col) * b, 0.6, 1.0).astype(np.float32)
        t = self._mbg[key]
        if float(np.min(t)) > 0.995:
            return layer
        arr = np.asarray(layer).copy()
        bb = layer.getbbox()
        if bb is None:
            return layer
        x0, y0, x1, y1 = bb
        if rapido.ON and t.size == 3:
            lut = np.empty((1, 256, 4), np.uint8)
            lut[0, :, :3] = np.clip(np.arange(256)[:, None] * t.reshape(1, 3), 0, 255)
            lut[0, :, 3] = np.arange(256)
            arr[y0:y1, x0:x1] = rapido.cv2.LUT(arr[y0:y1, x0:x1], lut)
            return Image.fromarray(arr, "RGBA")
        sub = arr[y0:y1, x0:x1, :3].astype(np.float32) * t
        arr[y0:y1, x0:x1, :3] = sub.clip(0, 255).astype(np.uint8)
        return Image.fromarray(arr, "RGBA")

    def _luces(self, fr, theme, vn, big, ks, win, tt):
        """Mejora 4 (14/12): el escenario con vida: las lucecitas del árbol y de las guirnaldas titilan (cada una a
        su ritmo) y en el pueblo de la Navidad cae nieve."""
        W, H = self.W, self.H
        x0, y0, x1, y1 = win
        sx = W / max(1.0, x1 - x0)
        d = ImageDraw.Draw(fr, "RGBA")
        if theme in ("cuarto_navidad", "pueblo_navidad", "xmas"):
            key = ("luces", theme, vn)
            if key not in self._mbg:
                small = big.resize((480, int(480 * big.height / big.width))).convert("HSV")
                hsv = np.asarray(small, dtype=np.float32) / 255
                v, sat = hsv[..., 2], hsv[..., 1]
                vm = np.asarray(small.getchannel("V").filter(ImageFilter.MaxFilter(7)), dtype=np.float32) / 255
                cand = (v >= vm - 1e-3) & (v > 0.86) & (sat > 0.28)
                ys, xs = np.nonzero(cand)
                orden = np.argsort(-(v[ys, xs] + 0.5 * sat[ys, xs]))
                pts, rgb = [], np.asarray(small.convert("RGB"))
                for j in orden:
                    x_, y_ = int(xs[j]), int(ys[j])
                    if all((x_ - a_) ** 2 + (y_ - b_) ** 2 > 64 for a_, b_, _ in pts):
                        pts.append((x_, y_, tuple(int(q) for q in rgb[y_, x_])))
                    if len(pts) >= 70:
                        break
                kb = big.width / 480
                self._mbg[key] = [(x_ * kb / ks, y_ * kb / ks, c_) for x_, y_, c_ in pts]
            for n, (X, Y, c_) in enumerate(self._mbg[key]):
                px, py = (X - x0) * sx, (Y - y0) * sx
                if not (-20 < px < W + 20 and -20 < py < H + 20):
                    continue
                on = 0.5 + 0.5 * math.sin(tt * (1.6 + (n * 0.37) % 1.8) + n * 2.3)
                a = int(170 * on ** 2)
                r = 0.006 * H * sx
                cl = tuple(min(255, int(q * 0.6 + 110)) for q in c_)
                d.ellipse([px - 2.6 * r, py - 2.6 * r, px + 2.6 * r, py + 2.6 * r], fill=cl + (a // 5,))
                d.ellipse([px - r, py - r, px + r, py + r], fill=(255, 255, 240, a))
        if theme == "pueblo_navidad":
            for k in range(46):
                x = W * ((k * 0.618) % 1.0) + 30 * math.sin(tt * 1.2 + k)
                y = (H * ((k * 0.377) % 1.0) + tt * 0.06 * H * (1 + (k % 3) * 0.4)) % H
                r = 0.004 * H * (1 + k % 3)
                d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 220))

        if theme.startswith("valle_"):
            self._vida_valle(fr, theme, (x0, y0, sx), tt)
        import vida
        if theme in vida.VIDA and not self.mcur["V"].tira:  # jardín, plaza, bosque y playa (vida.py)
            vida.vida(self, fr, theme, (x0, y0, sx), tt, emoji)

    def _hogar(self, theme, big, ks):
        """(Hogar de la vista activa, corrimiento del fondo entero en x, y) o None si el tema no es una habitación."""
        import hogar
        V, vn = self.mcur["V"], self.mcur["vn"]
        if theme not in hogar.CASAS or V.tira:
            return None
        s_, x0, y0 = V.mapping(big.width, big.height, self.mcur["ox"])
        ent = (round(V.Wv * s_), round(V.Hv * s_))
        key = ("hogar", theme, vn, ent)
        if key not in self._mbg:
            full = big if ent == big.size else self._mbg.get((theme, vn, "tira"), (None,))[0]
            try:
                self._mbg[key] = hogar.Hogar(V, theme, full, self.W, self.H, 0) if full is not None else None
            except Exception as e:  # noqa: BLE001
                print("AVISO hogar:", theme, vn, repr(e), flush=True)
                self._mbg[key] = None
        h_ = self._mbg[key]
        return None if h_ is None else (h_, -int(round(x0)), -int(round(y0)))

    def _bola_suave_rgba(self, r, col, a):
        """La misma mancha suave, como imagen suelta."""
        r = int(max(2, r))
        if getattr(self, "_bola", None) is None:
            self._bola_suave(Image.new("RGB", (4, 4)), 0, 0, 2, (0, 0, 0), 9)
        m = self._bola.resize((2 * r, 2 * r), Image.BILINEAR).point([int(k * min(a, 255) / 255) for k in range(256)])
        o = Image.new("RGBA", m.size, tuple(col) + (0,))
        o.putalpha(m)
        return o

    def _bola_suave(self, fr, px, py, r, col, a):
        """Mancha de luz o de humo con borde suave sobre el cuadro."""
        r = int(max(2, min(r, 0.6 * self.H)))
        if a < 3 or px + r < 0 or px - r > self.W or py + r < 0 or py - r > self.H:
            return
        if getattr(self, "_bola", None) is None:
            yy, xx = np.mgrid[-1:1:128j, -1:1:128j]
            q = np.clip(1.0 - np.sqrt(xx ** 2 + yy ** 2), 0, 1)
            self._bola = Image.fromarray((255 * np.clip(q * 2.2, 0, 1) ** 1.3).astype(np.uint8))
        m = self._bola.resize((2 * r, 2 * r), Image.BILINEAR).point([int(k * min(a, 255) / 255) for k in range(256)])
        fr.paste(Image.new("RGB", m.size, col), (int(px - r), int(py - r)), m)

    def _viento(self, fr, theme, win, tt):
        """Las plantas del escenario se hamacan con el viento (viento.py)."""
        V = self.mcur["V"]
        if V.tira:
            return fr
        key = ("viento", theme, self.mcur["vn"], round(float(self.mcur["ox"] or 0)), self._seg_luz)  # (de tarde el cielo es otro)
        if key not in self._mbg:
            vs = [k_ for k_ in self._mbg if k_[0] == "viento"]
            if len(vs) > 2:  # cada vista ocupa unos 40 MB: se guardan las tres últimas
                del self._mbg[vs[0]]
            import viento
            try:
                self._mbg[key] = viento.campos(V, theme, self.W, self.H, self.mcur["ox"], self.mcur["D"], self.mundo_bg(theme, self.mcur["vn"], V, self.mcur["ox"])[0])
            except Exception as e:  # noqa: BLE001
                print("AVISO viento:", theme, self.mcur["vn"], repr(e), flush=True)
                self._mbg[key] = None
        F = self._mbg[key]
        if F is None:
            return fr
        import viento
        im = np.ascontiguousarray(np.asarray(fr.convert("RGB")))
        return Image.fromarray(viento.soplar(im, F, win, self.W, self.H, tt, self._roces(F, tt)))

    def _roces(self, F, tt):
        """[(planta, segundos desde el roce)]: las plantas que alguien rozó al pasar en el último segundo y medio (2/1/2027)."""
        import viento
        esc = self.mcur["esc"]
        if not getattr(esc, "tracks", None):
            return []
        k0 = (self._si, id(F))
        if getattr(self, "_rz", (None,))[0] != k0:
            self._rz = (k0, viento.lista_roces(F["pl"], esc))
        return [(k, tt - t) for t, k, _ in self._rz[1] if 0 <= tt - t < 1.6]

    def _fuego(self, fr, theme, big, win, tt):
        """Las llamas de la chimenea de Abu (fuego.py, 2/1/2027)."""
        import fuego
        V = self.mcur["V"]
        if not fuego.ON or theme not in fuego.HOGARES or V.tira:
            return fr
        key = ("fuego", theme, self.mcur["vn"], round(float(self.mcur["ox"] or 0)))
        if key not in self._mbg:
            try:
                self._mbg[key] = fuego.preparar(V, big, theme, self.W, self.H, self.mcur["ox"], self.mcur["D"])
            except Exception as e:  # noqa: BLE001
                print("AVISO fuego:", theme, self.mcur["vn"], repr(e), flush=True)
                self._mbg[key] = None
        return fr if self._mbg[key] is None else fuego.aplicar(fr, self._mbg[key], big, win, tt)

    def _lava(self, fr, theme, big, win, tt):
        """Los ríos del volcán corren (lava.py, 2/1/2027)."""
        import lava
        V = self.mcur["V"]
        if not (lava.ON and theme.startswith("valle_")) or V.tira:
            return fr
        key = ("lava", theme, self.mcur["vn"], round(float(self.mcur["ox"] or 0)))
        if key not in self._mbg:
            self._mbg[key] = lava.preparar(V, big, self.W, self.H, self.mcur["ox"], self.mcur["D"])
        L = self._mbg[key]
        return fr if L is None else lava.dibujar(self, fr.convert("RGB"), L, win, V, self.mcur["ox"], tt)

    def _vida_valle(self, fr, theme, win, tt):
        """Vida del valle (25/12), en su lugar del mundo 3D (los muebles y las plantas la tapan): el volcán echa humito
        que sube y se abre, la lava late, tres mariposas van de flor en flor y de noche hay luciérnagas."""
        W, H = self.W, self.H
        x0, y0, sx = win
        V, ox, D = self.mcur["V"], self.mcur["ox"], self.mcur["D"]
        noche, tarde = theme == "valle_noche", theme == "valle_tarde"

        def punto(x, y, h):
            u, v, z = V.project((x, y, h), W, H, ox)
            ve = z > 0.5 and -0.3 * W < u < 1.3 * W and -0.5 * H < v < 1.3 * H
            tap = ve and 0 <= u < W and 0 <= v < H and float(D[int(v), int(u)]) < z - 0.6
            return (u - x0) * sx, (v - y0) * sx, V.ppu(max(z, 0.5), W, H) * sx, ve and not tap

        def bola(px, py, r, col, a):
            self._bola_suave(fr, px, py, r, col, a)
        # humito: siete bocanadas que nacen en el cráter, suben, se corren con el viento y se deshacen
        base = (120, 122, 178) if noche else (255, 226, 208) if tarde else (255, 252, 252)
        for k in range(7):
            q = (tt / 9.0 + k / 7.0) % 1.0
            px, py, u, ve = punto(-6.5 + 5.2 * q ** 1.4 + 0.5 * math.sin(tt * 0.5 + k * 2), 44, 13.2 + 6.5 * q)
            if ve:
                bola(px, py, (0.9 + 2.2 * q) * u, base, 190 * min(1.0, q * 6) * (1 - q) ** 0.8)
        px, py, u, ve = punto(-6.5, 43, 13.3)
        if ve:  # el resplandor de la lava
            bola(px, py, 2.6 * u, (255, 150, 60), (70 if not noche else 130) * (0.7 + 0.3 * math.sin(tt * 1.7)))
        if noche:
            for k in range(22):
                h = 0.5 + 1.6 * ((k * 0.377) % 1.0) + 0.25 * math.sin(tt * 0.7 + k)
                px, py, u, ve = punto(-9 + 18 * ((k * 0.618) % 1.0) + 0.6 * math.sin(tt * 0.35 + k * 1.3), 3.5 + 4.5 * ((k * 0.271) % 1.0), h)
                a = 0.5 + 0.5 * math.sin(tt * 2.2 + k * 1.7)
                if ve:
                    bola(px, py, 0.16 * u, (255, 236, 120), 120 * a)
                    bola(px, py, 0.05 * u, (255, 252, 210), 255 * a)
            return
        import vida
        for k, (mx, my) in enumerate([(-6.6, 5.2), (1.2, 7.2), (6.4, 6.4)]):  # mariposas 3D aleteando
            f = tt * 0.42 + k * 2.1
            px, py, u, ve = punto(mx + 1.5 * math.sin(f), my, 1.75 + 0.3 * k * 0.5 + 0.35 * math.sin(2 * f + k) + 0.05 * math.sin(tt * 9))
            alto = int(0.42 * u)
            if not ve or alto < 6:
                continue
            vida.mariposa(self, fr, px, py, alto, k, tt, emoji)

    def _apagon_item(self, sg, si, tt):
        """El apagón activo en este cuadro (o None): dict(mode="apagon", frm, hasta, luces=[...], alpha)."""
        if sg.get("kind") != "scene" or not sg.get("stage"):
            return None
        li = sum(1 for e in self.events if e["seg"] == si and e["t"] <= tt) - 1
        evs = [e for e in self.events if e["seg"] == si]
        for it in sg["stage"]:
            if it["mode"] != "apagon" or li < it.get("frm", 0):
                continue
            h = it.get("hasta")
            if h is not None:
                at = it.get("at", "fin")  # se prende al terminar la frase «hasta» (o al empezarla con at="inicio")
                if at == "inicio" and li >= h:
                    continue
                if at != "inicio" and h + 1 < len(evs) and tt >= evs[h + 1]["t"] - 0.05:
                    continue
            return it
        return None

    def _apagon(self, fr, it, tt):
        """Día 21: se apagaron las luces. Todo queda muy oscuro (azul de noche) menos donde hay una luz:
        «LULA» (u otro personaje) = halo cálido alrededor de su cabeza (Lula brilla cuando se anima);
        dict(who=X, dx, dy, r) = luz junto a un personaje (la linterna que alumbra delante de él);
        dict(at=(fx, fy) o [(fx, fy), ...], r, periodo) = círculo de linterna fijo o que barre entre puntos."""
        W, H = self.W, self.H
        cx, cy, z = getattr(self, "_cam_now", (W / 2, H / 2, 1.0))
        z = max(1.0, z)
        cw, ch = W / z, H / z
        x0 = min(max(cx - cw / 2, 0), W - cw)
        y0 = min(max(cy - ch / 2, 0), H - ch)
        w, h = W // 8, H // 8
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        luz = np.zeros((h, w), np.float32)
        tibio = np.zeros((h, w), np.float32)
        luces = list(it.get("luces", []))
        if it.get("caras"):  # los ojos se acostumbran: cada cara se ve apenas (las frases siempre se ven)
            luces += [dict(who=w_, r=it["caras"]) for w_ in self.heads if w_ in self.box]
        sombras = []
        for L_ in luces:
            if isinstance(L_, str):
                L_ = dict(who=L_, r=0.24, calida=True)
            r = L_.get("r", 0.2) * H * (1 + 0.04 * math.sin(tt * 7.3))
            if "who" in L_:
                hd = self.heads.get(L_["who"])
                if not hd:
                    continue
                px = (hd[0] - x0) * z + L_.get("dx", 0) * W
                py = (hd[1] - y0) * z + L_.get("dy", 0) * H
                r *= min(1.3, z)
            else:
                pts = L_["at"] if isinstance(L_["at"], list) else [L_["at"]]
                if len(pts) == 1:
                    fx, fy = pts[0]
                else:
                    per = L_.get("periodo", 4.0)
                    u = (tt % per) / per * (len(pts) - 1)
                    k = min(len(pts) - 2, int(u)); f = u - k
                    f = f * f * (3 - 2 * f)
                    fx = pts[k][0] + (pts[k + 1][0] - pts[k][0]) * f
                    fy = pts[k][1] + (pts[k + 1][1] - pts[k][1]) * f
                px, py = fx * W, fy * H
            if L_.get("sombra"):
                sombras.append((L_["sombra"], px, py, r))
            g = np.exp(-(((xx - px / 8) ** 2 + (yy - py / 8) ** 2) / (2 * (r / 8 / 2.1) ** 2)))
            luz = np.maximum(luz, g)
            if L_.get("calida"):
                tibio = np.maximum(tibio, g)
        a = it.get("alpha", 0.88) * (1 - np.clip(luz * 1.1, 0, 1))
        m = Image.fromarray((a * 255).astype(np.uint8), "L").resize((W, H), Image.BILINEAR)
        out = Image.composite(Image.new("RGB", (W, H), (5, 8, 30)), fr.convert("RGB"), m)
        for tipo, px, py, r in sombras:  # sombra chinesca en la pared (el conejo de la mano de Bombolín)
            d_ = ImageDraw.Draw(out, "RGBA")
            k = r * 0.55
            col = (20, 16, 40, 215)
            if tipo == "conejo":
                sal = abs(math.sin(tt * 4.0)) * 0.18 * k
                cy_ = py + 0.25 * k - sal
                d_.ellipse([px - 0.55 * k, cy_ - 0.38 * k, px + 0.55 * k, cy_ + 0.38 * k], fill=col)
                for sx_, ang in ((-1, -0.28 + 0.08 * math.sin(tt * 6)), (1, 0.22)):
                    ex, ey = px + sx_ * 0.2 * k, cy_ - 0.3 * k
                    pts = []
                    for j in range(24):
                        u_ = 2 * math.pi * j / 24
                        lx, ly = 0.15 * k * math.cos(u_), -0.55 * k + 0.55 * k * math.sin(u_)
                        pts.append((ex + lx * math.cos(ang) - ly * math.sin(ang), ey + lx * math.sin(ang) + ly * math.cos(ang)))
                    d_.polygon(pts, fill=col)
                d_.ellipse([px + 0.18 * k, cy_ - 0.12 * k, px + 0.3 * k, cy_], fill=(255, 245, 200, 200))  # el ojito
            else:  # «gigante»: un bulto con dos orejas largas (el «monstruo» antes de descubrir que es una mano)
                d_.ellipse([px - 0.9 * k, py - 0.2 * k, px + 0.9 * k, py + 1.4 * k], fill=col)
                for sx_ in (-1, 1):
                    d_.ellipse([px + sx_ * 0.45 * k - 0.2 * k, py - 1.1 * k, px + sx_ * 0.45 * k + 0.2 * k, py + 0.2 * k],
                               fill=col)
        if tibio.max() > 0.01:  # el halo de Lula tiñe de amarillo suave lo que alumbra
            from PIL import ImageChops
            t_ = Image.fromarray((np.stack([tibio * 70, tibio * 52, tibio * 8], -1)).astype(np.uint8), "RGB")
            out = ImageChops.screen(out, t_.resize((W, H), Image.BILINEAR))
        return out

    def _vocal(self, t):
        """Mejora 5 (14/12): la vocal que suena en el tiempo t de la frase actual, estimada por la posición dentro
        del texto. «o» → boca redonda grande, «u» → boca redonda chiquita; a, e, i → la boca abierta de siempre."""
        ev = self.cur_ev
        if not ev or not ev.get("text"):
            return None
        dur = max(0.2, len(ev["a"]) / SR)
        f = min(0.999, max(0.0, (t - ev["t"]) / dur))
        txt = "".join(ch for ch in unicodedata.normalize("NFD", ev["text"].lower()) if ch.isalpha())
        if not txt:
            return None
        i = int(f * len(txt))
        for ch in txt[i:i + 3]:
            if ch in "aeiou":
                return ch if ch in "ou" else None
        return None

    def _suave(self, key, val, tau, tag=None):
        """Suaviza en el tiempo un valor que el motor decide cuadro por cuadro (posición, ángulo, corrección de
        cámara): sigue a val con una constante de tiempo tau (segundos). Si el cuadro anterior no se dibujó (cuadros
        sueltos de una hoja de control) o cambió tag (otra escena / otro plano), arranca directo en val: así un
        cambio de plano sigue siendo un corte limpio y lo que dura un solo cuadro ya no salta."""
        fi = self._fi
        v = np.asarray(val, dtype=np.float64)
        st = self._sv.get(key)
        if st is not None and st[0] == fi and st[2] == tag:  # se pide dos veces en el mismo cuadro
            base = st[3]
        elif st is not None and st[0] == fi - 1 and st[2] == tag:
            base = st[1]
        else:
            base = None
        out = v if base is None or base.shape != v.shape else base + (v - base) * (1 - math.exp(-1 / (FPS * tau)))
        self._sv[key] = (fi, out, tag, base if base is not None else v)
        return out if out.ndim else float(out)

    def track_bg(self, off):
        """Fondo de la carrera: el cielo quieto, las lomas lentas y la pista rápida (paralaje)."""
        W, H = self.W, self.H
        tl = track_layers(W, H)
        fr = tl["sky"].copy()
        xf = int(off * 0.3) % (2 * W)
        fr.alpha_composite(tl["far"].crop((xf, 0, xf + W, H)))
        xn = int(off) % (2 * W)
        fr.alpha_composite(tl["near"].crop((xn, 0, xn + W, H)))
        arr = (np.asarray(fr.convert("RGB")).astype(np.float32) * tl["vig"]).clip(0, 255).astype(np.uint8)
        return Image.fromarray(arr)

    def lead_dx(self, who):
        """Corrimiento en pantalla de un corredor según la frase (se adelanta, se queda atrás, llega desde un costado)."""
        rc = self.race_cur
        if not rc or who not in rc["cfg"].get("lead", {}):
            return 0.0
        vals = rc["cfg"]["lead"][who]
        li, since = self.race_li
        cur = vals[min(max(li, 0), len(vals) - 1)]
        prev = vals[min(max(li - 1, 0), len(vals) - 1)]
        k = min(1.0, since / 0.8)
        k = 1 - (1 - k) ** 3
        return prev + (cur - prev) * k

    def world_dx(self, it):
        """Objetos pegados a la pista (largada, meta): se mueven con el piso."""
        rc = self.race_cur
        if not rc or not it.get("world"):
            return 0.0
        return -(self.race_off - rc["start"]) if it["world"] == "start" else (rc["end"] - self.race_off)

    def bg(self, si, theme):
        if si not in self.bgs:
            self.bgs[si] = background(theme, self.W, self.H, self.ep["n"] * 100 + si)
        return self.bgs[si]

    def char_sprite(self, c, mouth, blink, fi, mood):
        mouth = 1 if mouth else 0
        v = self.variant.get(c)
        if v and (v, mouth, blink) in self.sp:  # personaje modelado en 3D junto con su objeto (p. ej. TOTO-banera)
            return self.sp[(v, mouth, blink)]
        if c == "LULA":
            return self.sp[(c, mood, mouth, blink)]
        if c == "ZUMBI":
            return self.sp[(c, int(fi / FPS * 20) % 2, mouth, blink)]
        return self.sp[(c, mouth, blink)]

    # ------------------------------------------------------------ mundo 3D
    def _put(self, frame, im, xy, z=None, paste=False, eps=None):
        """Pega una imagen; en el mundo 3D la tapa el escenario donde está más cerca de la cámara que z."""
        x, y = int(xy[0]), int(xy[1])
        if self.mcur is not None and z is not None:
            a = MW.oclusion(np.asarray(im.getchannel("A")), self.mcur["D"], x, y, z, eps)
            im = im.copy()
            im.putalpha(Image.fromarray(a.clip(0, 255).astype(np.uint8)))
        if paste:
            frame.paste(im, (x, y), im)
            return
        # alpha_composite no acepta destinos negativos: se recorta lo que queda afuera
        x0, y0 = max(0, -x), max(0, -y)
        if x0 or y0:
            if x0 >= im.width or y0 >= im.height:
                return
            im = im.crop((x0, y0, im.width, im.height))
        if x + x0 < frame.width and y + y0 < frame.height:
            frame.alpha_composite(im, (x + x0, y + y0))

    def _put_piso(self, frame, im, xy, z, pie, eps=0.08):
        """Sombra apoyada en el piso (2/1/2027): la mitad de adelante está más cerca de la cámara que los pies, y con una sola
        profundidad el propio piso la cortaba en línea recta. De los pies para adelante se pega por franjas, cada una con la
        profundidad del piso en ese renglón (perspectiva: 1/z crece parejo desde el horizonte hacia abajo)."""
        x, y = int(xy[0]), int(xy[1])
        corte = int(min(max(pie - y, 0), im.height))
        if self.mcur is None or z is None or corte >= im.height:
            return self._put(frame, im, (x, y), z, eps=eps)
        V = self.mcur["V"]
        f = V.fwd
        lejos = V.loc + np.array([f[0], f[1], 0.0]) * 1e5 + np.array([0, 0, V.piso - V.loc[2]])
        hor = float(V.project(lejos, self.W, self.H, self.mcur["ox"])[1])
        if corte:
            self._put(frame, im.crop((0, 0, im.width, corte)), (x, y), z, eps=eps + 0.035 * z)
        n = im.height - corte
        paso = max(2, n // 8 + 1)
        for a in range(corte, im.height, paso):
            b = min(im.height, a + paso)
            zf = z * (pie - hor) / max(1.0, y + b - hor) if pie > hor + 2 else z
            self._put(frame, im.crop((0, a, im.width, b)), (x, y + a), min(z, zf), eps=eps + 0.055 * z)

    def mundo_bg(self, theme, vn, V, ox):
        """Color de la vista escalado a la salida, con el cielo de siempre, colores vivos, desenfoque suave y viñeta
        (en caché: se arma una vez por vista)."""
        cielo = theme + "_tarde" if theme in ("plaza", "meadow") and self._seg_luz else theme
        if V.tira or (ox and V.angosta(self.W, self.H) and self.mcur is not None and self.mcur["esc"].sigue(V)):
            # la tira entera (o la vista en vertical) se arma una vez (cielo, color, desenfoque) y cada cuadro
            # recorta su ventana
            kt = (cielo, vn, "tira")
            if kt not in self._mbg:
                from PIL import ImageEnhance, ImageFilter
                ks = max(1.0, min(1.6, V.alto_real() / self.H))  # (2/1) fondo en alta: nítido también de cerca
                W, H = round(self.W * ks), round(self.H * ks)
                full = V.color_tira(W, H)
                c1, c2 = SKY.get(cielo, SKY["meadow"])
                im = vgrad(full.width, H, c1, c2).convert("RGBA")
                if cielo.endswith("_tarde") and cielo != theme:
                    im = cielo_tarde(im)
                im.alpha_composite(full)
                im = ImageEnhance.Color(im.convert("RGB")).enhance(1.12 if STYLE2 else 1.2)
                if STYLE2:
                    im = im.filter(ImageFilter.GaussianBlur(1.2 * W / 1920))
                self._mbg[kt] = (im, ks)
            im, ks = self._mbg[kt]
            W, H = round(self.W * ks), round(self.H * ks)
            x0 = V._tira_x0(W, H, ox)
            return im.crop((-x0, 0, -x0 + W, H)), ks
        k = (cielo, vn, round(ox))
        if k not in self._mbg:
            # se arma más grande que la salida (hasta la resolución de la vista, ×1,6 como mucho): así el zoom de
            # los planos medio y primer plano recorta el render de 2560 en vez de agrandar uno chico
            ks = max(1.0, min(1.6, V.alto_real() * V.Wv / V.Hv / self.W))
            W, H = round(self.W * ks), round(self.H * ks)
            from PIL import ImageEnhance, ImageFilter
            c1, c2 = SKY.get(cielo, SKY["meadow"])
            im = vgrad(W, H, c1, c2).convert("RGBA")
            if theme in ("night", "xmas", "valle_noche", "noche_bosque", "noche_playa", "noche_plaza", "noche_nieve", "noche_desierto", "noche_desierto_seco"):
                im = cielo_noche(im)
            elif cielo.endswith("_tarde") and cielo != theme:
                im = cielo_tarde(im)
            im.alpha_composite(V.color(W, H, ox))
            im = ImageEnhance.Color(im.convert("RGB")).enhance(1.12 if STYLE2 else 1.2)
            if STYLE2:  # desenfoque más leve que el de siempre: los bordes de los muebles tapan a los personajes
                im = im.filter(ImageFilter.GaussianBlur(1.2 * W / 1920))
            self._mbg[k] = (im, ks)
        return self._mbg[k]

    def mundo_places(self, items, tt):
        """Dónde cae cada personaje en la vista activa: pies (px, by), profundidad, escala y caminata."""
        mc = self.mcur
        esc, V, ox = mc["esc"], mc["V"], mc["ox"]
        W, H = self.W, self.H
        out = {}
        ref = V.alto.get("PIPO", 1.5) / (BASE_H["PIPO"] * H)  # para pasar de «fracción de H» a unidades del mundo
        for it in items:
            key = it[2:] if it.startswith("G:") else it
            x, y, spd, (dx, dy), walked = esc.track(it, tt)
            u, v, z = V.project((x, y, V.piso + esc.elev(it, tt)), W, H, ox)  # pies más arriba: dentro de la bañera
            ppu = V.ppu(z, W, H)
            face, dirx, gaze = 0, 0.0, (0.0, 0.0)
            if dx or dy:  # dirección en pantalla (la de la caminata, o la última si ya llegó)
                u2, v2 = V.project((x + dx * 0.3, y + dy * 0.3, V.piso), W, H, ox)[:2]
                dirx = max(-1.0, min(1.0, (u2 - u) / (0.3 * ppu)))
                face = 1 if dirx > 0.25 else (-1 if dirx < -0.25 else 0)
                nn = math.hypot(u2 - u, v2 - v) or 1.0
                gaze = ((u2 - u) / nn, (v2 - v) / nn)  # hacia dónde va, en pantalla (y < 0 = hacia el fondo)
            alto = V.alto.get(key, V.alto.get("TOTO", 1.3) * GUEST_SIZE.get(GUEST_ALIAS.get(key, (key,))[0], 1.0))
            hpx = 1.3 * max(alto, V.vuelo.get(key, 0.0) + alto) * ppu
            vis = bool(z > 0.6 and hpx < 2.5 * H and -0.6 * W < u < 1.6 * W and v - hpx < H)
            out[it] = dict(px=float(u), by=float(v), z=float(z), ppu=float(ppu), u=float(ppu * ref), vis=vis,
                           alto=alto, vuelo=V.vuelo.get(key, 0.0), walk=spd, dirx=dirx if spd > 0.02 else 0.0,
                           face=face, phase=walked / (0.32 * max(0.4, alto)), gaze=gaze if spd > 0.02 else None,
                           walked=walked, junto=esc.junto(it, tt), anda=float(spd), px0=float(u),
                           fijo=key in MW.FIJOS or abs(esc._elev_base(it, tt)) > 0.05 or esc.empujando(it, tt))
        px0 = {k: o["px"] for k, o in out.items()}
        self._separar(out)
        esc.limitar(out, px0, V, tt)  # las correcciones en pantalla no lo meten en una pared ni en un mueble
        # las correcciones (no taparse caras, ningún poste «saliendo» de una cabeza) se deciden con umbrales en cada
        # cuadro y a veces valen un solo cuadro (el poste entra y sale de la grilla de muestreo): se suavizan en el
        # tiempo, si no el personaje (y la cámara que lo sigue) salta 1/60 s y vuelve
        tag = (id(esc), self.mcur["vn"])
        for k, o in out.items():
            o["px"] = px0[k] + self._suave(("sep", k), o["px"] - px0[k], 0.15, tag)
            if esc._elev_base(k, tt) < -0.05 or any((g.get("wk") or {}).get("cae") and g["t0"] <= tt < g["t1"] for g in esc.tracks[k]["segs"]):
                o["px"] = px0[k]  # cae al arroyo o está adentro: justo donde salpica
        return out

    def _separar(self, out):
        MW.postes(out, self.mcur["D"], self.W)  # ningún poste «saliendo» de una cabeza
        MW.separar(out, self.W)

    def _ground_world(self, it):
        """Objeto «ground» en el mundo 3D: su punto del piso y su alto en unidades del mundo (se calcula una vez con
        la vista general, donde se ve igual que siempre; después se proyecta en cualquier vista)."""
        esc = self.mcur["esc"]
        k = (id(esc), id(it))
        if k not in self._mground:
            W, H = self.W, self.H
            g = esc.g
            m = E3.sobre(g, it["sobre"]) if it.get("sobre") else None
            if it.get("sobre") and m is None:
                print(f"AVISO objetos: no hay un mueble «{it['sobre']}» con alto en esta vista", flush=True)
            if m is not None:  # arriba de un mueble (mesita, puf, cama...): a la altura del mueble
                fx, fy = esc._pt(it["at"], True) if it.get("at") is not None else (m[0], m[1])
                it["_zb"] = m[2]
            elif it.get("at") is not None:
                fx, fy = esc._pt(it["at"], True)  # un objeto puede estar fuera del piso caminable
            else:
                fl = g.to_floor(it["x"] * W, self._base_y() - (0.10 * H if it.get("back") else 0.025 * H), W, H)
                fx, fy = fl or (0.0, 0.0)
            z = g.project((fx, fy, g.piso), W, H)[2]
            hw = it.get("alto") or it.get("size", 0.12) * H / g.ppu(z, W, H)
            self._mground[k] = (fx, fy, hw)
        return self._mground[k]

    def draw_cast(self, frame, sg, fi, tt, speaking):
        W, H = self.W, self.H
        items = sg["chars"] + ["G:" + g for g in sg["guests"]]
        for ap_ in sg.get("stage") or []:  # dict(mode="aparece", who=..., t=segundos): no se ve antes de ese momento
            if ap_.get("mode") == "aparece" and tt < float(ap_.get("t", 0.0)):
                items = [x_ for x_ in items if x_ != ap_["who"]]
        k = max(1, len(items))
        land = W > H
        sc = {1: 1.0, 2: 1.0, 3: 0.92, 4: 0.82, 5: 0.74}.get(k, 0.66) if land else {1: 1, 2: 0.95, 3: 0.8}.get(k, 0.62)
        base_y = 0.97 * H if land else 0.745 * H
        x0, x1 = (0.12 * W, 0.88 * W) if land else (0.0, W)
        pos = {}
        run = min(1.0, self.race_v / 0.3) if self.race_cur else 0.0
        mc = self.mcur
        pl = self.mundo_places(items, tt) if mc else {}
        # en el mundo 3D se dibuja del más lejano al más cercano (el de adelante tapa al de atrás)
        # esconderse detrás de otro: se dibuja antes (más lejos) que aquel, así lo tapa
        detras = {}
        for it_ in items:
            for e_ in self.acc_estados(it_, tt) if STYLE2 else []:
                h_ = e_["it"].get("hacia")
                if e_["que"] == "esconderse" and h_ in items and h_ != it_:
                    detras[it_] = (h_, e_["k"])
        if mc:
            for it_, (h_, k_) in detras.items():
                if k_ > 0.3:
                    pl[it_]["z"] = max(pl[it_]["z"], pl[h_]["z"] + 0.35)
        order = sorted(range(len(items)), key=lambda j: -pl[items[j]]["z"]) if mc else list(range(len(items)))
        if not mc and detras:
            for it_, (h_, k_) in detras.items():
                a_, b_ = items.index(it_), items.index(h_)
                if k_ > 0.3 and order.index(a_) > order.index(b_):
                    order.remove(a_)
                    order.insert(order.index(b_), a_)
        self._cajas = self._cajas_aprox(items, pl) if mc else dict(getattr(self, "_box_prev", {}))
        if mc and STYLE2 and not self.race_cur:
            self._pisadas(frame, sg, tt, items)
        grounds = list(self._grounds) if mc else []  # objetos del piso: intercalados por profundidad
        for i in order:
            it = items[i]
            if grounds and pl[it]["vis"]:
                for g in [g for g in grounds if g[0] >= pl[it]["z"]]:
                    self._ground_mundo(frame, g[1], tt)
                    grounds.remove(g)
            u_ = pl[it]["u"] if mc else 1.0  # escala respecto del reparto de siempre (saltos, desplazamientos)
            uH = H * u_
            by_ = pl[it]["by"] if mc else base_y
            zc = pl[it]["z"] if mc else None
            if mc and not pl[it]["vis"]:
                continue  # detrás de la cámara o muy afuera del cuadro en esta vista
            if mc:
                px = int(pl[it]["px"])
            else:
                px = int(x0 + (x1 - x0) * (i + 0.5) / k) if land else int(W * (i + 1) / (k + 1))
            px += int(self.lead_dx(it) * W)
            ph = tt * (2.0 + 5.0 * min(self.race_v, 0.6)) + i * 0.37  # paso de carrera
            pos[it] = px
            if it.startswith("G:"):
                g = it[2:]
                viva = self._pose_viva(it)  # pose que habla y pone caras (Camilo con corona, echado…): vale como un invitado entero
                em = R.GUESTS.get(g, ("✨",))[0] or "✨"
                talking = speaking == it
                amp = 1.12 + 0.05 * math.sin(tt * 18) if talking else 1.0
                g = viva or g
                g3 = None
                acc = None
                if STYLE2:
                    gh = int((0.40 if land else 0.0) * H * sc) or int(340 * sc)
                    if mc:
                        gh = int(0.40 * uH)
                    gbase = GUEST_ALIAS.get(g, (g, 1.0))[0]
                    gh = int(gh * GUEST_SIZE.get(gbase, 1.0))
                    # acciones del invitado (sin rig: se gira, se escala y se mueve el sprite entero)
                    acc = self.acc_pose(it, px, by_ - 0.7 * gh, gh, pl, False)
                    w_t = self._suave(("gtalk", it), 1.0 if talking else 0.0, 0.08, sg.get("t0"))
                    if acc:
                        w_t *= 1 - acc["quieto"]
                        if acc["camara"]:
                            self._acc_cam = it
                    gm = lab_ = self._labios(it, fi)
                    if gm is None:
                        gm = 1 if (talking and int(tt * 8) % 2 == 0) else 0
                    if acc and acc["boca"] is not None and not isinstance(gm, str):
                        gm = acc["boca"]
                    if acc and acc["ojos"] and gm == 0:
                        gm = "c1"  # ojos cerrados si el modelo los tiene (Koala_c1.png); si no, el de siempre
                    em_ = self.emo(it) if STYLE2 and gm != "c1" else None  # cara con emoción, si está dibujada (3d/caras_invitados.py)
                    if em_ and GUEST3D_DIR and os.path.exists(os.path.join(GUEST3D_DIR, f"{GUEST_ALIAS.get(g, (g, 1.0))[0]}_{em_}_{1 if gm else 0}.png")):
                        gm = f"{em_}_{gm}"
                    g3 = guest_img(g, gm, int(gh * (1 + 0.04 * abs(math.sin(tt * 7)) * w_t)))
                    ps = None if viva else self._pose_de(it)
                    if viva and g3 is not None:  # al cambiar de pose (se echa, levanta la pata) se aplasta un instante: no salta de golpe
                        self._pose_de(it)
                        k_ = (self.now - (self._pose_t0 or 0)) / 0.32
                        if 0 <= k_ < 1 and tt > 0.45:
                            q_ = math.sin(math.pi * k_)
                            g3 = g3.resize((max(4, int(g3.width * (1 + 0.07 * q_))), max(4, int(g3.height * (1 - 0.15 * q_)))), Image.BILINEAR)
                    giga = g in MW.FIJOS
                    paso_g = None
                    if giga:  # Rosaura: enorme y tranquila; dormida respira hondo (más hondo cuando ronca)
                        w_r = self._suave(("ronca", it), 1.0 if talking else 0.0, 0.5, sg.get("t0"))
                        resp = 1 + ((0.014 + 0.022 * w_r) * math.sin(2 * math.pi * tt / 3.4) if "dormida" in g else
                                    0.006 * math.sin(tt * 2.2) + 0.012 * abs(math.sin(tt * 6)) * w_t)
                        quien = ps or g
                        g3 = guest_img(quien, gm if not ps else lab_ if lab_ is not None else (1 if talking and int(tt * 8) % 2 == 0 else 0),
                                       int(gh * POSE_ALTO.get(quien, 1.0)))
                        g3 = g3.resize((g3.width, max(1, round(g3.height * resp))), Image.BILINEAR)
                        if mc and g == "Rosaura" and not ps and pl[it]["walk"] > 0.01:  # camina de verdad: patas, cola y brazos
                            import andar_gigante
                            paso_g = andar_gigante.cuadro(GUEST3D_DIR, pl[it]["walked"], pl[it]["alto"], gh, pl[it]["face"] > 0)
                            g3 = paso_g if paso_g is not None else g3
                    elif ps:  # una pose modelada aparte (Papá Noel tapándose con el codo, dormido)
                        g3 = guest_img(ps, 0, int(gh * (1 + 0.04 * abs(math.sin(tt * 7)) * w_t))) or g3
                e = g3 if g3 is not None else emoji(em, int(0.36 * H * sc * amp) if land else int(300 * sc * amp))
                gr = self.grigs.get(unicodedata.normalize("NFC", GUEST_ALIAS.get(g, (g, 1.0))[0]))
                if self._pose_de(it) and not viva or acc and self._girando(it, tt) is None and not self._giro_de(it, tt):
                    gr = None  # con una acción va de frente (el sprite quieto, que se puede girar y escalar)
                if g3 is not None and gr is not None:
                    # invitado con capas de costado (pingüino, guepardo, canguro): al caminar o correr va de perfil
                    # o de 3/4 con su ciclo de piernas; quieto, el sprite de frente de siempre
                    ori, der, ciclo, dist = self._orient(it, sg, pl, run, tt, i, e.height)
                    yw = self._yaw(it, gr.orients, sg, pl, tt, speaking, self._girando(it, tt) if acc else None)
                    quieto_g = False
                    if yw is not None:
                        ori, der, quieto_g = yw
                    O = self._capa_orient(gr.orients, ori)
                    if O is not None:
                        talking_m = lab_ if lab_ is not None else 1 if (talking and int(tt * 8) % 2 == 0) else 0
                        alto_g = pl[it]["alto"] if mc else e.height
                        s2, anc, osh, kk, sube, gw = self._dibujo_orient(O, talking_m, 0, self.emo(it) if STYLE2 else None, ciclo, dist, alto_g,
                                                                         e.height, der, tt, i, contorno=True,
                                                                         quieto=(8 + 10 * w_t * math.sin(tt * 5),
                                                                                 8 + 8 * w_t * math.sin(tt * 4.2),
                                                                                 5 * w_t * math.sin(tt * 3.2),
                                                                                 0.3, -0.1) if quieto_g else None)
                        if quieto_g and (talking or acc) and not (acc and acc["quieto"] > 0.5):
                            s2h = s2.height
                            s2 = s2.resize((s2.width, max(1, int(s2.height * (1 + 0.03 * abs(math.sin(tt * 7)) * w_t)))),
                                           Image.BILINEAR)
                            anc[1] *= s2.height / s2h
                        if acc:
                            px = int(px + acc["dx"])
                            sube = (sube or 0) + acc["dy"]
                        if osh is not None:
                            im_s, (sax, say) = osh
                            if mc:
                                self._put_piso(frame, im_s, (int(px - sax), int(by_ - say)), zc, by_)
                            else:
                                frame.alpha_composite(im_s, (max(0, int(px - sax)), max(0, int(by_ - say))))
                        else:
                            shd = soft_shadow(int(e.width * 0.45), 0.5)
                            self._put_piso(frame, shd, (int(px - shd.width / 2), int(by_ - shd.height / 2)), zc, by_)
                        up = int(sube or 0)
                        xy = (int(px - anc[0]), int(by_ - anc[1] - up))
                        if mc:
                            if MEJORAS and up < 0.05 * e.height:
                                self._sombra_sol(frame, s2, px, by_, zc, min(1.0, 2.5 * pl[it].get("vuelo", 0.0)), sg.get("theme"))
                            s2 = self._luz(s2, sg.get("theme"))
                            if self._todo_stage:
                                import cuerpos
                                self._huevo_corre = pl[it]["walk"] > 0.05
                                s2, xy = cuerpos.cuerpo(self, it, s2, xy, tt)
                            cola_ = self._detras_cola(frame, it, tt, (px, int(by_ - e.height - up), gw, e.height), zc)
                            self._put(frame, s2, xy, zc)
                            self.zd[it], self.foot[it] = zc, by_
                        else:
                            frame.alpha_composite(s2, (max(0, xy[0]), max(0, xy[1])))
                        top = int(by_ - e.height - up)
                        self.heads[it] = (px, top + e.height * 0.3)
                        self.box[it] = (px, top, gw, e.height)
                        pos[it] = px
                        self._pegados(frame, it, tt, "despues" if mc and cola_ else None)
                        continue
                if g3 is not None:  # invitado 3D: apoyado en el piso, con sombra suave y balanceo
                    shd = soft_shadow(int(e.width * 0.45), 0.5)
                    self._put_piso(frame, shd, (int(px + (acc["dx"] if acc else 0) - shd.width / 2), int(by_ - shd.height / 2)), zc, by_)
                    if paso_g is not None:
                        pass  # el paso ya trae su propio balanceo
                    elif mc and pl[it]["walk"] > 0.02:  # invitado caminando: pasitos y se inclina hacia donde va
                        wk, ph_w = pl[it]["walk"], pl[it]["phase"]
                        e = gira_en_el_piso(e, (-4 * pl[it]["dirx"] + 3 * math.sin(math.pi * ph_w)) * wk * (0.5 if e.width > 0.8 * e.height else 1))
                    elif (talking or (speaking and speaking != it)) and not giga and not (acc and acc["quieto"] > 0.5):
                        # los anchos (el camello) se hamacan menos: en cuatro patas, 3 grados parecen un bote
                        e = gira_en_el_piso(e, (1.0 if e.width > 0.8 * e.height else 3) * math.sin(tt * 3 + i))
                    if acc and acc["sy"] != 1.0:
                        e = e.resize((e.width, max(1, int(e.height * acc["sy"]))), Image.BILINEAR)
                    if acc:
                        px = int(px + acc["dx"])
                    top = int(by_ - e.height + 0.01 * e.height)
                    if acc:
                        top -= int(acc["dy"])
                        if abs(acc["rot"]) > 0.5 or acc["sx"] != 1.0 or acc["flip"] or acc["colgado"]:
                            e, (gx0, top), _ = self.acc_transform(e, (px - e.width // 2, top), acc,
                                                                  acc["colgado"] * 0.45 * e.height)
                            if acc["invertido"]:
                                self._inv[it] = True
                    if mc and paso_g is None and pl[it]["walk"] > 0.02:
                        top -= int(abs(math.sin(math.pi * pl[it]["phase"])) * 0.03 * uH * pl[it]["walk"])
                    if run > 0.02:  # invitado corriendo (el canguro salta alto)
                        if run > 0.1:
                            self.dust(frame, px, e.width, base_y, tt, i, run)
                        hop = abs(math.sin(math.pi * ph * (0.6 if g == "Canguro" else 1.0))) * 0.03 * H * run
                        top -= int(hop * (4.0 if g == "Canguro" else 1.0))
                        e = e.rotate(-6 * run, resample=Image.BICUBIC, expand=True)
                    if mc:
                        if MEJORAS and by_ - top - e.height < 0.05 * e.height:
                            self._sombra_sol(frame, e, px, by_, zc, min(1.0, 2.5 * pl[it].get("vuelo", 0.0)), sg.get("theme"))
                        e_, xy_ = self._luz(e, sg.get("theme")), (px - e.width // 2, top)
                        if self._todo_stage:
                            import cuerpos
                            self._huevo_corre = pl[it]["walk"] > 0.05
                            e_, xy_ = cuerpos.cuerpo(self, it, e_, xy_, tt)
                        cola_ = self._detras_cola(frame, it, tt, (px, top, e.width, e.height), zc)
                        self._put(frame, e_, xy_, zc)
                        self.zd[it], self.foot[it] = zc, by_
                    else:
                        frame.alpha_composite(e, (px - e.width // 2, max(0, top)))
                    self.heads[it] = (px, top + e.height * (0.7 if it in self._inv else 0.3))
                    if giga:  # la cabeza está a un costado del cuerpo (el viento del estornudo sale de la nariz)
                        (f0_, f1_), _, xo_, _ = MW.FACE[g]
                        self.heads[it] = (px + int(xo_ * e.height), top + e.height * 0.5 * (f0_ + f1_))
                    self.box[it] = (px, top, e.width, e.height)
                    pos[it] = px
                    self._pegados(frame, it, tt, "despues" if mc and cola_ else None)
                    if acc:
                        self.acc_fx(frame, "zzz", acc["zzz"], px, top + 0.2 * e.height, e.height, zc, tt)
                        self.acc_fx(frame, "estrellas", acc["estrellas"], px, self.heads[it][1], e.height, zc, tt)
                        self.acc_fx(frame, "besos", acc["besos"], px, top + 0.3 * e.height, e.height, zc, tt)
                    continue
                bob = int(8 * math.sin(tt * 3 + i))
                sh = ImageDraw.Draw(frame, "RGBA")
                sh.ellipse([px - e.width * 0.38, base_y - 0.02 * H - e.width * 0.07, px + e.width * 0.38,
                            base_y - 0.02 * H + e.width * 0.07], fill=(0, 0, 0, 55))
                frame.paste(e, (px - e.width // 2, int(base_y - e.height - 0.02 * H + bob)), e)
                self.heads[it] = (px, base_y - e.height * 0.7)
                self.box[it] = (px, int(base_y - e.height - 0.02 * H + bob), e.width, e.height)
                continue
            c = it
            arr = self.talk.get(c)
            lvl = arr[fi] if arr is not None and fi < len(arr) else 0
            is_sp = speaking == c or (speaking == "ALL" and c != "ABU")
            mouth = self.boca(c, fi, is_sp)
            bl = 1 if any((fi - d) in self.blink[c] for d in range(max(3, FPS // 8))) else 0
            if fi < FPS:  # el primer segundo es la miniatura: ojos abiertos
                bl = 0
            bh = BASE_H[c] * H if land else {"PIPO": 540, "TOTO": 490, "LULA": 340, "ZUMBI": 280, "ABU": 400}[c]
            sc_ = sc
            if mc:  # alto en el mundo × píxeles por unidad a esa distancia
                bh, sc_ = pl[c]["alto"] * pl[c]["ppu"], 1.0
            if self.variant.get(c) and (self.variant[c], 0, 0) in self.sp:
                bh *= VAR_H.get(self.variant[c], 1.0)
            # acciones de la puesta en escena (dormir, señalar, caer...): ojos, boca y pose
            rg_ = self.rigs.get(c) if not self.variant.get(c) else None
            acc = self.acc_pose(c, px, by_ - 0.7 * bh * sc_, bh * sc_, pl,
                                bool(rg_ is not None and rg_.cfg.get("arms"))) if STYLE2 else None
            if acc:
                if acc["ojos"]:
                    bl = 1
                if acc["boca"] is not None and not isinstance(mouth, str):  # si habla, manda la voz
                    mouth = acc["boca"]
                if acc["camara"]:
                    self._acc_cam = c
            ojo_ = 0.0
            emo_ = self.emo(c) if STYLE2 and rg_ is not None else None
            if emo_ == "risa":  # se ríe: ojitos cerrados, la boca va y viene y el cuerpo rebota
                bl, mouth = 1, mouth if isinstance(mouth, str) else 1 if math.sin(tt * 2 * math.pi * 3.4 + i) > -0.2 else 0
            if MEJORAS and mc and rg_ is not None and fi >= FPS:
                bl, ojo_ = self.gesto_ojos(c, bl, fi)
                if c == "ABU":  # detrás de los lentes no se deforma nada
                    ojo_ = 0.0
            spr = self.char_sprite(c, mouth, bl, fi, sg.get("mood", "calm"))
            bounce = abs(math.sin(tt * 7)) * 0.02 * H if is_sp else abs(math.sin(tt * 2 + i)) * 0.006 * H
            sq = 1 + (0.035 * math.sin(tt * 14) if is_sp else 0)
            tilt = 0.0
            # cuánto «está hablando» / «está escuchando» (de 0 a 1, suave): al cambiar de frase el cuerpo, la cabeza
            # y los brazos pasan de una actitud a la otra en ~0,1 s en vez de saltar en un cuadro
            listen = bool(speaking) and not is_sp
            w_sp = self._suave(("wsp", c), 1.0 if is_sp else 0.0, 0.08, sg.get("t0"))
            w_li = self._suave(("wli", c), 1.0 if listen else 0.0, 0.08, sg.get("t0"))
            if STYLE2:
                bounce = 0.0
                sq = 1 + 0.045 * abs(math.sin(tt * 7)) * w_sp  # habla «con el cuerpo» sin despegarse del suelo
                ge_ = self._gesto(c, tt, i, is_sp)  # los golpes del cuerpo van con cada palabra (gestos.py)
                if ge_:
                    sq = 1 + ge_["sq"]
                if sg.get("dance") and run <= 0.02:  # video musical: saltitos y balanceo al ritmo de la canción
                    beat = tt * sg["dance"] / 60 + (0.5 if i % 2 else 0.0)
                    bounce = abs(math.sin(math.pi * beat)) * 0.035 * H
                    sq = 1 + 0.05 * math.cos(2 * math.pi * beat)
                    bl_ = BL.paso(c, tt * sg["dance"] / 60)  # cada uno con su baile (bailes.py)
                    if bl_:
                        a_ = pl[c]["alto"] * pl[c]["ppu"] if mc else bh * sc_
                        w_b = 1.0 - (min(1.0, pl[c]["walk"] * 3) if mc else 0.0)  # si camina, solo camina
                        bounce, sq = bl_["dy"] * a_ * w_b, 1 + (bl_["sq"] - 1) * w_b
                        if not (mc and pl[c].get("fijo")):
                            px = px + bl_["dx"] * a_ * w_b
                st_ = tt - sg.get("t0", 0)
                # entrada: cada personaje llega saltando desde su lado
                if st_ < 0.55 and not sg.get("closing") and not sg.get("sin_entrada"):
                    e_ = 1 - (1 - st_ / 0.55) ** 3
                    side = -1 if px < W / 2 else 1
                    if not mc:  # (en el mundo 3D llegaba atravesando los muebles: salta en su lugar)
                        px = int(px + side * (1 - e_) * 0.35 * W)
                    bounce += abs(math.sin(st_ * 11)) * 0.05 * uH * (1 - e_)
                ev_ = self.cur_ev
                if ev_ is not None and is_sp:
                    since = max(0.0, tt - ev_["t"])  # (la frase «empieza» 0,05 s antes de sonar: sin hundirse)
                    if ev_["text"].strip().endswith("!") and since < 0.45:  # salto de entusiasmo
                        bounce += math.sin(since / 0.45 * math.pi) * 0.035 * uH
                    # se inclina hacia quien escucha
                    others = [p for o, p in self.last_pos.items() if o != c]
                    if others:
                        tgt = sum(others) / len(others)
                        tilt = 4.0 * (1 if tgt < px else -1) * (0.6 + 0.4 * math.sin(tt * 3) if not ge_ else 0.75)
                    if ge_:
                        bounce += ge_["dy"] * uH
                elif speaking and speaking in self.last_pos and speaking != c:
                    # los que escuchan miran (se corren un poco) hacia el que habla y asienten
                    dx = self.last_pos[speaking] - px
                    tilt = 2.5 * (1 if dx < 0 else -1)
                sh_ = 0.0
                if speaking and speaking in self.last_pos and speaking != c:
                    sh_ = max(-1, min(1, (self.last_pos[speaking] - px) / (0.3 * W))) * 0.015 * W
                px = int(px + self._suave(("lpx", c), sh_, 0.12, sg.get("t0")))
                sq *= 1 - 0.015 * abs(math.sin(tt * 4.5 + i)) * w_li  # asiente
                tilt = self._suave(("tilt", c), tilt, 0.10, sg.get("t0"))
                # respiración
                sq *= 1 + 0.012 * math.sin(tt * 2.4 + i * 1.7)
                if ge_:  # (después de suavizar: el golpe cae justo en la palabra)
                    tilt += ge_["tilt"]
                if sg.get("dance") and run <= 0.02:
                    tilt = 6.0 * math.sin(math.pi * (tt * sg["dance"] / 60) / 2 + i)
                    if bl_:
                        tilt = bl_["tilt"] * w_b
                wk = pl[c]["walk"] if mc else 0.0
                if wk > 0.02:  # camina por el mundo: pasitos con rebote, se bambolea y se inclina hacia donde va
                    ph_w = pl[c]["phase"]
                    if c in ("LULA", "ZUMBI"):  # las que vuelan se deslizan con un vaivén suave
                        bounce += abs(math.sin(math.pi * ph_w * 0.5)) * 0.015 * uH * wk
                        tilt += -7.0 * pl[c]["dirx"] * wk
                    else:
                        bounce += abs(math.sin(math.pi * ph_w)) * 0.03 * uH * wk
                        tilt += -4.0 * pl[c]["dirx"] * wk + 3.5 * math.sin(math.pi * ph_w) * wk
                        sq *= 1 + 0.03 * math.cos(2 * math.pi * ph_w) * wk
                if run > 0.02:  # corre: rebota a cada paso, se inclina hacia adelante y se estira y aplasta
                    amp = {"PIPO": 1.5, "ZUMBI": 0.4, "LULA": 0.3, "ABU": 0.6}.get(c, 1.0)
                    bounce += abs(math.sin(math.pi * ph)) * 0.035 * H * run * amp
                    tilt += -7.0 * run
                    sq *= 1 + 0.03 * math.cos(2 * math.pi * ph) * run
            if emo_ == "risa":
                sq *= 1 + 0.025 * math.sin(tt * 2 * math.pi * 3.4 + i)
                tilt += 2.0 * math.sin(tt * 2 * math.pi * 1.7 + i)
            if emo_ == "verguenza":  # se encoge y se hamaca despacito de un pie al otro
                sq *= 0.955
                tilt += 4.0 * math.sin(tt * 2 * math.pi * 0.45 + i)
            if acc:
                q_ = acc["quieto"]
                if q_:  # duerme, bosteza, se cae...: sin los saltitos ni el balanceo de hablar
                    sq = 1 + (sq - 1) * (1 - q_)
                    bounce *= 1 - q_
                    tilt *= 1 - q_
                bounce += acc["dy"]
                sq *= acc["sy"]
                px = int(px + acc["dx"])
            hh = int(bh * sc_ * sq)
            ww = int(spr.width * hh / spr.height / sq)
            crouch = self.hide.get(c, 0.0) if STYLE2 else 0.0
            if crouch > 0:  # se agacha: más bajito y un poco más ancho, con los pies en el piso
                hh = int(hh * (1 - crouch))
                ww = int(ww * (1 + 0.25 * crouch))
            rg = self.rigs.get(c) if not self.variant.get(c) else None
            rig_pad = 0
            o_anc = o_sombra = None
            manos_l, garras, lado_g = None, [], set()
            self.manos.pop(c, None)
            if rg is not None:
                # personaje articulado: brazos, cabeza, ojos y alas según lo que pasa en la escena
                ev_ = self.cur_ev
                since = max(0.0, tt - ev_["t"]) if ev_ is not None else 9.0
                excl = ev_ is not None and is_sp and ev_["text"].strip().endswith("!") and since < 0.7
                others = [p for o, p in self.last_pos.items() if o != c]
                if is_sp and others:
                    gx = max(-1.0, min(1.0, (sum(others) / len(others) - px) / (0.25 * W)))
                elif speaking and speaking in self.last_pos and speaking != c:
                    gx = max(-1.0, min(1.0, (self.last_pos[speaking] - px) / (0.25 * W)))
                else:
                    gx = 0.5 * math.sin(tt * 0.6 + i * 1.3)
                gx += 0.12 * math.sin(tt * 2.3 + i)  # pequeños movimientos de ojos
                gy = -0.15 + 0.1 * math.sin(tt * 1.1 + i)
                if is_sp:
                    head = 6 * math.sin(tt * 3.2 + i)
                    ra = 18 + 14 * math.sin(tt * 5.5 + i)
                    rb = 12 + 14 * math.sin(tt * 4.3 + i + 1.7)
                elif speaking:
                    head = (4 if gx < 0 else -4) + 2 * math.sin(tt * 4.5 + i)  # inclina la cabeza hacia el que habla
                    ra = rb = 4 + 3 * math.sin(tt * 1.7 + i)
                else:
                    head = 2 * math.sin(tt * 1.2 + i)
                    ra = rb = 3 * math.sin(tt * 1.5 + i)
                gt_ = ge_ if STYLE2 and not self.race_cur else None
                if gt_ and is_sp:
                    head, ra, rb = 1.5 * math.sin(tt * 1.3 + i), 4.0, 4.0
                head, ra, rb = self._suave(("rig", c), (head, ra, rb), 0.10, sg.get("t0"))
                if gt_:
                    head, ra, rb = head + gt_["head"], ra + gt_["ra"], rb + gt_["rb"]
                    if gt_["saluda"] > 0.02:  # «¡Hola!», «¡Chau!»: saluda con la mano
                        rb = rb * (1 - gt_["saluda"]) + (112 + 16 * math.sin(tt * 2 * math.pi * 2.4)) * gt_["saluda"]
                    gx, gy = gx * (1 - gt_["wg"]) + gt_["gx"], gy * (1 - gt_["wg"]) + gt_["gy"]
                if excl:
                    k_ = math.sin(min(1.0, since / 0.7) * math.pi)
                    ra, rb = ra + 45 * k_, rb + 45 * k_
                if run > 0.02:  # brazos que van y vienen al correr
                    sw = math.sin(math.pi * ph)
                    ra, rb = 20 + 35 * sw * run, 20 - 35 * sw * run
                if mc and pl[c]["walk"] > 0.02:  # caminando: brazos que se balancean y mira hacia donde va
                    wk, sw = pl[c]["walk"], math.sin(math.pi * pl[c]["phase"])
                    ra, rb = 14 + 26 * sw * wk, 14 - 26 * sw * wk
                    gz = pl[c]["gaze"] or (0.0, 0.0)
                    gx = 1.0 * gz[0]
                    gy = -0.15 + 0.85 * gz[1]  # hacia el fondo, mira para arriba; hacia la cámara, para abajo
                    head = -6.0 * pl[c]["dirx"] * wk + 1.5 * math.sin(tt * 3.0 + i)
                flip = bool(mc) and FACING.get(c, 0) * pl[c]["face"] < 0
                self._flip[c] = flip
                if flip:  # espejado: la mirada también se da vuelta
                    gx = -gx
                if sg.get("dance") and run <= 0.02:
                    beat = tt * sg["dance"] / 60
                    ra = 35 * abs(math.sin(math.pi * beat))
                    rb = 35 * abs(math.sin(math.pi * beat + math.pi / 2))
                    head = 8 * math.sin(math.pi * beat / 2 + i)
                    bl_ = BL.paso(c, beat)
                    if bl_:
                        ra, rb, head = bl_["ra"], bl_["rb"], bl_["head"]
                ori, der, ciclo, dist = self._orient(c, sg, pl, run, tt, i, bh * sc_)
                orients = getattr(rg, "orients", {})
                gir = self._girando(c, tt) if acc else None
                if gir is None and os.environ.get("BOMBOLIN_SOLO_GIRO"):  # para corregir solo las vueltas de un video ya hecho
                    orients = {k_: v_ for k_, v_ in orients.items() if k_ not in ("atras4", "espalda")}
                yw = self._yaw(c, orients, sg, pl, tt, speaking, gir)
                quieto = None
                if yw is None:
                    O = self._capa_orient(orients, ori) if not acc else None
                else:
                    ori, der, q_ = yw
                    l3 = acc["lado3d"] if acc and gir is None else None
                    if l3 and l3[0] in orients:  # empujar (perfil) o trepar (espaldas)
                        ori, der, q_ = l3[0], l3[1] > 0, l3[0] == "espalda" or pl[c].get("walk", 0) < 0.05
                    O = self._capa_orient(orients, ori) if (not acc or gir is not None or l3 or self._giro_de(c, tt)) else None
                    if O is not None and gir is not None and "espalda" in orients:
                        self._sin_aplastar(acc, gir)  # la vuelta se ve con sus lados de verdad, no aplastándose
                    quieto = q_ and O is not None
                if O is not None and MEJORAS and mc and rg.cfg.get("arms") and gir is None and self._sostiene(c) \
                        and pl[c].get("walk", 0) < 0.05 and not run > 0.05:
                    O, quieto = None, None  # con algo en la mano y quieto: de frente, así se ve cómo lo agarra
                if acc:  # la acción manda sobre brazos, cabeza y mirada (fundido con lo de siempre)
                    if acc["brazos"] is not None:
                        w_ = acc["w_brazos"]
                        ra, rb = ra + (acc["brazos"][0] - ra) * w_, rb + (acc["brazos"][1] - rb) * w_
                    head += acc["head"]
                    if acc["mirada"] is not None:
                        w_ = acc["w_mirada"]
                        gx, gy = gx + (acc["mirada"][0] - gx) * w_, gy + (acc["mirada"][1] - gy) * w_
                    if acc["ojos"]:
                        head *= 0.6
                if emo_ == "verguenza":  # esquiva la mirada (a un costado y abajo), encoge los brazos (con los párpados bajos parecía pícaro)
                    gx, gy, head = 0.95 * math.tanh(4 * math.sin(tt * 1.5 + i)), 0.45, head * 0.3 + 5
                    ra, rb = max(ra, 24), max(rb, 24)
                if O is not None:
                    O.ojo = ojo_
                    O.llora = (tt, acc["llora"]) if acc and acc["llora"] > 0.02 else None
                    # de costado (perfil o tres cuartos) o de espalda: piernas del ciclo sincronizadas con lo que
                    # avanza (sin patinar), rebote y sombra de cada cuadro, brazos y cola que se balancean y mirada
                    # hacia adelante; a la izquierda se espeja
                    s2, o_anc, o_sombra, kk, sube, ww = self._dibujo_orient(
                        O, mouth, bl, self._mood_de(c, sg), ciclo, dist, (pl[c]["alto"] if mc else bh * sc_), hh,
                        der, tt, i, quieto=(ra, rb, head, abs(gx) * 0.6 + 0.1, gy) if quieto else None,
                        empuja=(ra, rb) if acc and acc.get("empuja") else None)
                    self._flip[c] = der  # la cabeza de Abu (corrida en x) queda del lado hacia el que mira
                    if sube is not None:  # las piernas dan el paso: el rebote es el del ciclo y se inclina hacia adelante
                        bounce = sube
                        vel_ = pl[c]["walk"] if mc else run
                        tilt = (-6.0 if ciclo == "correr" else -2.5) * vel_ * (1 if der else -1)
                else:
                    kk = hh / rg.core_h
                    if acc and acc["apunta"] and rg.cfg.get("arms"):  # señala: el brazo de ese lado apunta ahí
                        key_, w_ = acc["apunta"]
                        pt = acc["puntos"].get(key_)
                        if pt:
                            s2w = int((rg.crop[2] - rg.crop[0]) * kk)
                            top_est = int(by_ - hh - bounce)
                            side_, ang_ = self.brazo_apunta(rg, flip, kk, px, top_est, int(rg.pad_top * kk), s2w,
                                                            pt[0], pt[1])
                            if side_ == "L":
                                ra = ra + (ang_ - ra) * w_
                            else:
                                rb = rb + (ang_ - rb) * w_
                    pie_ = acc.get("pie") if acc else None  # patada (acciones «patear»): el pie de ese lado
                    if pie_ and flip:
                        pie_ = (-pie_[0], pie_[1])
                    if MEJORAS and mc and not pie_ and rg.cfg.get("pies") and pl[c].get("walk", 0) > 0.05:
                        # mejora 3: camina de frente y levanta un pie y el otro (dos pasos por segundo)
                        s_ph = math.sin(tt * 2 * math.pi * 1.8 + i)
                        pie_ = (1 if s_ph > 0 else -1, min(1.0, pl[c]["walk"]) * 0.75 * abs(s_ph), "paso")
                    m_, mood_ = mouth, self._mood_de(c, sg)
                    forma = getattr(self, "_forma", {}).get(c) if MEJORAS else None
                    if forma and m_ == 1 and mood_ is None and c in ("PIPO", "TOTO", "ZUMBI", "ABU"):
                        # mejora 5: la «o» redonda grande y la «u» redonda chiquita
                        mood_, m_ = "sorpresa", (1 if forma == "o" else 0)
                    lado_g = self._sostiene(c) if MEJORAS and mc and rg.cfg.get("arms") else set()
                    if lado_g and not (acc and (acc["brazos"] is not None or acc["apunta"])):
                        for l_ in lado_g:  # el brazo que sostiene se levanta un poco (el peso se nota)
                            if (l_ == "der") != bool(flip):
                                rb = max(rb, self._alza + 4 * math.sin(tt * 2.2))
                            else:
                                ra = max(ra, self._alza + 4 * math.sin(tt * 2.2))
                    rg.ojo = ojo_
                    rg.llora = (tt, acc["llora"]) if acc and acc["llora"] > 0.02 else None
                    comp = self._toma(rg, c, acc, pl, m_, bl) if acc and acc["toma"] else None
                    if comp is None:
                        comp = rg.compose(m_, bl, mood_, head=head, arm_l=-ra, arm_r=rb,
                                          wings=22 * math.sin(tt * 42), gx=gx, gy=gy, pie=pie_,
                                          sentado=acc["sentado"] if acc else 0.0)
                    manos_l = rg.manos(-ra, rb)  # para poner en la mano lo que sostiene
                    garras = []
                    if lado_g:
                        for g_, im_ in rg.garras(-ra, rb).items():
                            if ("der" if (g_ == "R") != bool(flip) else "izq") in lado_g:
                                im_ = im_.resize((max(1, int(im_.width * kk)), max(1, int(im_.height * kk))), Image.BILINEAR)
                                garras.append(im_.transpose(Image.FLIP_LEFT_RIGHT) if flip else im_)
                    s2 = comp.resize((max(1, int(comp.width * kk)), max(1, int(comp.height * kk))), Image.BILINEAR)
                    rig_pad = int(rg.pad_top * kk)
                    ww = int(rg.core_w * kk)
                    if flip:
                        s2 = s2.transpose(Image.FLIP_LEFT_RIGHT)
            else:
                s2 = spr.resize((ww, hh), Image.BILINEAR)
                if mc and FACING.get(c, 0) * pl[c]["face"] < 0:
                    s2 = s2.transpose(Image.FLIP_LEFT_RIGHT)
            if tilt:
                h0, w0 = s2.height, s2.width
                s2 = s2.rotate(tilt, resample=Image.BICUBIC, expand=True)
                if o_anc is not None:
                    o_anc = [o_anc[0] + (s2.width - w0) / 2, o_anc[1] + (s2.height - h0) / 2]
                elif rg is not None:
                    rig_pad += (s2.height - h0) // 2
                else:
                    ww = s2.width
                    hh = s2.height
            lift = LIFT.get(c, 0) * (H if land else 1000) * sc
            if mc:
                lift = (pl[c]["vuelo"] + (acc["alto"] if acc else 0.0)) * pl[c]["ppu"]
            if STYLE2:
                # sombra de contacto suave pegada a los pies (más chica y clara cuando salta o vuela)
                air = min(1.0, (bounce + lift) / (0.12 * uH))
                sw_ = int(ww * 0.46 * (1 - 0.45 * air))
                shd = soft_shadow(sw_, 0.55 * (1 - 0.6 * air))
                if o_sombra is not None:  # la sombra de los pies de ese cuadro del ciclo (no rebota)
                    im_s, (sax, say) = o_sombra
                    xy_s = (int(px - sax), int(by_ - say))
                    if mc:
                        self._put_piso(frame, im_s, xy_s, zc, by_)
                    else:
                        frame.alpha_composite(im_s, (max(0, xy_s[0]), max(0, xy_s[1])))
                elif mc and self.mcur["esc"].juega(c, tt):  # jugando en la plaza: la sombra cae al piso, no queda en el aire
                    jx, jy, jz = self.mcur["esc"].juega(c, tt)[:3]
                    us, vs_, zs = self.mcur["V"].project((jx, jy, self.mcur["V"].piso), W, H, self.mcur["ox"])
                    if zs > 0.6:
                        shd = soft_shadow(max(4, int(sw_ / (1 + 0.35 * jz))), 0.5 / (1 + 0.5 * jz))
                        self._put_piso(frame, shd, (int(us - shd.width / 2), int(vs_ - shd.height / 2)), float(zs), float(vs_))
                elif mc:
                    if lift > 0:  # vuela: la sombra se achica y aclara con la altura
                        hk = lift / max(1.0, hh)
                        shd = soft_shadow(int(sw_ * 1.25 / (1 + 0.35 * hk)), 0.50 / (1 + 0.55 * hk))  # (1/1: más visible, las que vuelan se apoyan en el lugar)
                    self._put_piso(frame, shd, (int(px - shd.width / 2), int(by_ - shd.height / 2)), zc, by_)
                else:
                    frame.alpha_composite(shd, (int(px - shd.width / 2), int(base_y - shd.height / 2)))
                sink = int(0.012 * hh)  # los pies «pisan» un poco la sombra
                if mc and c not in ("LULA", "ZUMBI"):
                    self._caida(frame, c, tt, bounce / max(1.0, uH), lift, px, by_, zc, hh, ww, sg.get("theme") or "")
                if MEJORAS and mc and lift <= 0.02 * hh and not self.mcur["esc"].juega(c, tt):
                    self._sombra_sol(frame, s2, px, by_, zc, air, sg.get("theme"))
            else:
                sh = ImageDraw.Draw(frame, "RGBA")
                sw_ = ww * (0.36 if lift else 0.42) * (1 - min(0.3, bounce / (0.08 * H)))
                sh.ellipse([px - sw_, base_y - ww * 0.06, px + sw_, base_y + ww * 0.06], fill=(0, 0, 0, 45 if lift else 70))
                sink = 0
            top = int(by_ - hh - bounce - lift + sink)
            if run > 0.1 and c not in ("ZUMBI", "LULA"):
                self.dust(frame, px, ww, base_y, tt, i, run)
            hide = self.hide.get(c, 0.0)
            if hide < 0:
                top += int(hide * hh)
            if not mc and STYLE2 and not (tt - sg.get("t0", 0) < 0.55 and not sg.get("closing")):
                px = self._dentro_o_fuera(c, px, top, ww, hh)  # ninguna cara cortada por el borde del cuadro
            self.box[c] = (px, top, ww, hh)
            self.cbox[c] = self.box[c]
            if mc:
                self.zd[c], self.foot[c] = zc, by_
            if manos_l:  # manos en la pantalla (con el espejado), por lado de la pantalla
                fl_ = bool(self._flip.get(c)) and o_anc is None
                mm = {}
                for (hx_, hy_) in manos_l.values():
                    xx = (s2.width - hx_ * kk) if fl_ else hx_ * kk
                    X, Y = px - s2.width // 2 + xx, top - rig_pad + hy_ * kk
                    mm["der" if X >= px else "izq"] = (X, Y)
                self.manos[c] = mm
            self._pegados(frame, c, tt, "antes")  # lo que sostiene por detrás (un mástil largo)
            xy = (int(px - o_anc[0]), int(top + hh - o_anc[1])) if o_anc is not None else (px - s2.width // 2,
                                                                                           top - rig_pad)
            self._inv.pop(c, None)
            if acc and (abs(acc["rot"]) > 0.5 or acc["sx"] != 1.0 or acc["flip"] or acc["colgado"]):
                top0 = top
                s2, xy, (top, hh_b, ww_b) = self.acc_transform(s2, xy, acc, acc["colgado"] * 0.45 * hh)
                if acc["invertido"]:
                    self._inv[c] = True
                self.box[c] = (px, top, ww if abs(acc["rot"]) < 45 else ww_b, hh_b)
                if acc.get("vib") and abs(acc["rot"] - acc["vib"][1]) <= 0.5 and acc["sx"] == 1.0 \
                        and not acc["flip"] and not acc["colgado"]:
                    self.box[c] = (px, top0, ww, hh)  # temblar: la caja (y la cámara) no tiembla, solo el dibujo
            if acc and acc.get("vib"):
                b_ = self.box[c]
                self.box[c] = (int(b_[0] - acc["vib"][0]),) + tuple(b_[1:])
                b_ = self.cbox[c]
                self.cbox[c] = (int(b_[0] - acc["vib"][0]),) + tuple(b_[1:])
            if c == "LULA" and STYLE2:
                import nube
                th_ = sg.get("theme") or ""
                no_ = "noche" in th_ or th_ in ("night", "xmas", "pueblo_navidad")
                x_ant, t_ant = getattr(self, "_lula_x", (px, tt))
                v_ = (px - x_ant) / max(1, ww) / (tt - t_ant) if 0 < tt - t_ant < 0.1 else 0.0
                self._lula_x = (px, tt)
                v_ = self._suave(("vaho",), max(-2.0, min(2.0, v_)), 0.25, sg.get("t0"))
                s2 = nube.vestir(s2, no_)
                im_v, dx_v, dy_v = nube.vaho(s2, tt, v_, no_)
                if mc:
                    self._put(frame, im_v, (xy[0] + dx_v, xy[1] + dy_v), zc + 0.02)
                else:
                    frame.alpha_composite(im_v, (max(0, xy[0] + dx_v), max(0, xy[1] + dy_v)))
            if mc:
                s2 = self._luz(s2, sg.get("theme"), c)
                if self._todo_stage:
                    import cuerpos
                    self._huevo_corre = pl[c]["walk"] > 0.05
                    s2, xy = cuerpos.cuerpo(self, c, s2, xy, tt)
                    s2, hundido = cuerpos.en_agua(self, c, s2, xy, tt)
                    if hundido:
                        self._put(frame, s2, xy, zc, eps=2.0)
                        cuerpos.espuma(self, c, frame, tt)
                        s2 = Image.new("RGBA", (2, 2))
                self._put(frame, s2, xy, zc, paste=True)
            else:
                frame.paste(s2, xy, s2)
            hy_ = top + hh * (0.32 if c in ("PIPO", "ABU") else 0.42)
            if c in self._inv:
                hy_ = top + self.box[c][3] * 0.68
            self.heads[c] = (px, hy_)
            if acc:
                self.acc_fx(frame, "zzz", acc["zzz"], px, top + 0.25 * self.box[c][3], self.box[c][3], zc, tt)
                self.acc_fx(frame, "estrellas", acc["estrellas"], px, hy_, self.box[c][3], zc, tt)
                self.acc_fx(frame, "besos", acc["besos"], px, hy_, self.box[c][3], zc, tt)
            pos[c] = px
            self._pegados(frame, c, tt, "despues")  # lo que lleva encima o en la mano (queda tapado por los de adelante)
            if garras and mc and c not in self._inv and not (acc and (abs(acc["rot"]) > 0.5 or acc["sx"] != 1.0)):
                for im_ in garras:  # los dedos van por delante de lo que agarra
                    if tilt:
                        im_ = im_.rotate(tilt, resample=Image.BICUBIC, expand=True)
                    self._put(frame, im_, xy, zc)
        for g in grounds:  # los objetos del piso más cerca de la cámara que todos
            self._ground_mundo(frame, g[1], tt)
        self.last_pos = dict(pos)
        self._box_prev = {w: self._caja_cuerpo(w) for w in self.box}
        self._heads_prev = dict(self.heads)
        return pos

    # ------------------------------------------------------------ acciones (acciones.py)
    def _evs_de(self, si):
        if not hasattr(self, "_evs_cache"):
            self._evs_cache = {}
        if si not in self._evs_cache:
            self._evs_cache[si] = [dict(t=e["t"], dur=len(e["a"]) / SR, words=e.get("words") or e.get("pals")) for e in self.events
                                   if e["seg"] == si]
        return self._evs_cache[si]

    def _frases_de(self, si):
        """(t, dur, quién habla, texto) de cada frase de la escena si."""
        if not hasattr(self, "_fr_cache"):
            self._fr_cache = {}
        if si not in self._fr_cache:
            self._fr_cache[si] = [(e["t"], len(e["a"]) / SR, e.get("sp"), e.get("text") or "")
                                  for e in self.events if e["seg"] == si]
        return self._fr_cache[si]

    def emo(self, c):
        """Emoción de la cara de c en este cuadro (10/12): «sorpresa», «triste» o None (la de siempre).
        1) lo que pide la puesta en escena: dict(mode="cara", who, emo, frm, hasta);
        2) lo que hace: agacharse (en este canal = tristeza) → triste; temblar o caer → sorpresa;
        3) lo que dice, mientras lo dice («¡Ay, no!», «¡Uy!», «¿Qué…?» → sorpresa; «triste», «lo siento» → triste)."""
        tt, si = self.now, getattr(self, "_si", None)
        if si is None:
            return None
        evs = self._evs_de(si)
        for it in getattr(self, "_caras", []):
            if it.get("who") == c:
                w = AC.ventana(it, evs)
                if w and CARA_DURA:  # la cara dura también en el silencio de después, hasta la frase siguiente (2/1)
                    w = (w[0], min([f[0] for f in self._frases_de(si) if f[0] >= w[1] - 0.05] or [w[1] + 9.0]))
                if w and w[0] <= tt <= w[1]:
                    return it.get("emo")
        for e in self.acc_estados(c, tt):
            if e["k"] > 0.35:
                if e["que"] in ("agacharse", "llorar", "puchero"):
                    return "triste"
                if e["que"] in ("temblar", "caer") or e["que"] == "asombro" or e["que"] == "respingo" and e["t"] > 0.06:
                    return "sorpresa"
                if e["que"] == "carcajada":
                    return "risa"
        fr = self._frases_de(si)
        cur = [f for f in fr if f[0] <= tt]
        if cur:
            t0, dur, sp, txt = cur[-1]
            if sp == c and tt <= t0 + dur + 0.25:
                low = (txt or "").lower()
                k_ = [k for k in EMO_RISA if k in low]
                if k_ and tt >= t0 + dur * min(low.find(k) for k in k_) / max(1, len(low)):
                    return "risa"
                return emo_texto(txt)
            if MEJORAS and sp != c and sp != "ALL":  # los que escuchan también reaccionan, cada uno a su tiempo
                e_ = emo_texto(txt)
                r0 = t0 + 0.45 + 0.13 * (sum(map(ord, c)) % 4)
                if e_ and r0 <= tt <= r0 + (1.3 if e_ == "sorpresa" else 2.2):
                    return e_
            if EMO_DURA:
                return self._emo_dura(c, cur, tt)
        return None

    def _emo_dura(self, c, cur, tt):
        """La cara entre frases: quien tuvo miedo, tristeza o enojo la conserva hasta 5 s (o hasta que algo lo alivia)
        y los demás quedan preocupados («triste») mientras tanto, en vez de volver enseguida a la sonrisa de siempre."""
        for t0, dur, sp, txt in reversed(cur):
            if tt - t0 - dur > 5.0:
                return None
            if any(k in (txt or "").lower() for k in EMO_ALIVIO):
                return None
            e = "miedo" if "¡aaa" in (txt or "").lower() else emo_texto(txt)
            if sp == "ALL" or e not in ("miedo", "triste", "enojo"):
                if sp == c and tt > t0 + dur + 0.25:
                    return None  # ya dijo otra cosa: la de siempre
                continue
            if sp == c:
                return e
            if tt > t0 + 0.45 + 0.13 * (sum(map(ord, c)) % 4):
                return "miedo" if c == "LULA" else "triste"  # (Lula triste llueve: demasiado para estar preocupada)
        return None

    def gesto_ojos(self, c, bl, fi):
        """(ojos cerrados, gesto): risa con los ojos, ojos grandes de sorpresa y parpadeo con medio párpado."""
        tt, si = self.now, getattr(self, "_si", None)
        if si is None or bl == 1:
            return bl, 0.0
        cur = [f for f in self._frases_de(si) if f[0] <= tt]
        if cur:
            t0, dur, sp, txt = cur[-1]
            low = (txt or "").lower()
            if any(k in low for k in EMO_RISA):
                j = min(low.find(k) for k in EMO_RISA if k in low) / max(1, len(low))
                a = t0 + j * dur + (0.05 if sp == c else 0.4 + 0.13 * (sum(map(ord, c)) % 4))
                if a <= tt <= max(a + 0.9, t0 + dur):
                    return 1, 0.0
        n_ = max(3, FPS // 8)
        q_ = max(1, round(0.045 * FPS))  # el párpado baja y sube en ~45 ms de cada lado
        if any((fi + d) in self.blink[c] for d in range(1, q_ + 1)) or any((fi - n_ - d) in self.blink[c] for d in range(q_)):
            return 0, -1.0
        if cur and cur[-1][2] == c and tt <= cur[-1][0] + cur[-1][1] + 0.6 and any(k in low for k in EMO_SUENO):
            return 0, -1.0  # con sueño: los párpados a media asta
        return 0, 1.0 if self.emo(c) == "sorpresa" else 0.0

    def _mood_de(self, c, sg):
        """El «mood» que se le pasa al rig: Lula usa el color de la escena (o «sad» si está triste); los demás, la
        cara con emoción (o la de siempre)."""
        e = self.emo(c) if STYLE2 else None
        if c == "LULA":  # el enojo y la vergüenza de Lula son sus colores de siempre
            return {"triste": "sad", "enojo": "angry", "verguenza": "shy", "risa": "risa", "miedo": "miedo"}.get(
                e, sg.get("mood", "calm"))
        return e

    def acc_estados(self, who, tt):
        """Acciones activas de who en este cuadro (ver acciones.py)."""
        its = [it for it in getattr(self, "_acc", []) if it.get("who") == who]
        if not its:
            return []
        evs = self._evs_de(self._si)
        return [e for e in (AC.estado(it, evs, tt) for it in its) if e is not None]

    @staticmethod
    def _rumbo_vuela(it, u, tt):
        """Lado de un objeto que vuela: rumbo=(a, b, …) dobla de un ángulo a otro durante el camino; sin rumbo, da
        vueltas en el aire (gira=grados por segundo; 0 = no gira)."""
        r_ = it.get("rumbo")
        if isinstance(r_, (tuple, list)):
            k = max(0.0, min(1.0, u)) * (len(r_) - 1)
            j = min(int(k), len(r_) - 2)
            return r_[j] + (r_[j + 1] - r_[j]) * (k - j)
        return (r_ or 0) + it.get("gira", 200 if r_ is None else 0) * tt

    def _pose_de(self, who):
        """Nombre del modelo de la pose pedida con dict(mode="pose", who, name, frm, hasta) en este cuadro, o None.
        Si hay dos a la vez («con corona» toda la escena y «echado» unas frases), manda la más corta."""
        mejor = None
        for it in getattr(self, "_poses", []):
            if it.get("who") == who:
                w = AC.ventana(it, self._evs_de(self._si))
                if w and w[0] <= self.now <= w[1] + 0.25:
                    largo = it.get("hasta", it["frm"]) - it["frm"]
                    if mejor is None or largo <= mejor[0]:
                        mejor = (largo, it["name"], w[0])
        self._pose_t0 = mejor[2] if mejor else None
        return mejor[1] if mejor else None

    def _pose_viva(self, who):
        """El nombre de la pose si tiene boca abierta dibujada y tamaño propio (habla, cambia de cara y camina con su rig);
        None si es una pose quieta de una sola imagen (Papá Noel tapándose con el codo)."""
        ps = self._pose_de(who) if STYLE2 and GUEST3D_DIR else None
        if not ps or ps not in GUEST_SIZE or ps.startswith(("Rosaura", "Papá")):
            return None
        return ps if os.path.exists(os.path.join(GUEST3D_DIR, f"{ps}_1.png")) else None

    def _girando(self, who, tt):
        """Avance (0..1) de la acción «girar» de who, o None."""
        return next((e["p"] for e in self.acc_estados(who, tt) if e["que"] == "girar"), None)

    @staticmethod
    def _sin_aplastar(acc, p):
        c = math.cos(2 * math.pi * AC.suave(p))
        acc["sx"] /= max(0.06, abs(c))
        acc["flip"] = acc["flip"] ^ (c < 0)

    def _hacia(self, who, hacia, pl):
        """Punto en la capa de personajes hacia donde apunta / mira / va who: un personaje (su cabeza), un lugar del
        mundo 3D (a media altura), «cielo», o un objeto de la escena (su punto del piso, o el que lleva pegado).
        Devuelve (x, y, tipo) con tipo «personaje», «lugar», «cielo», «propio» (objeto pegado a who) o None."""
        if not hacia:
            return None
        W, H = self.W, self.H
        if hacia == "cielo":
            x = (pl[who]["px"] if who in pl else self.last_pos.get(who, W / 2))
            return x, -10 * H, "cielo"
        if hacia in pl and pl[hacia].get("vis", True):
            o = pl[hacia]
            return o["px"], o["by"] - (o["vuelo"] + 0.7 * o["alto"]) * o["ppu"], "personaje"
        if hacia in self.last_pos:
            hd = getattr(self, "_heads_prev", {}).get(hacia)
            return self.last_pos[hacia], (hd[1] if hd else 0.6 * H), "personaje"
        for it in getattr(self, "_stage_items", []):
            if it.get("sp") == hacia or it.get("em") == hacia:
                if it["mode"] in ("on", "front") and it.get("who") == who:
                    return None, None, "propio"
                if it["mode"] in ("on", "front") and it.get("who") in self.last_pos:
                    return self.last_pos[it["who"]], 0.6 * H, "personaje"
                if it["mode"] == "ground" and self.mcur is not None:
                    fx, fy, hw = self._ground_world(it)
                    V, ox = self.mcur["V"], self.mcur["ox"]
                    u, v, z = V.project((fx, fy, V.piso + 0.5 * hw), W, H, ox)
                    return u, v, "lugar"
                if it["mode"] == "ground":
                    return it.get("x", 0.5) * W, 0.75 * H, "lugar"
        if self.mcur is not None:
            esc = self.mcur["esc"]
            if hacia in esc.lugares:
                fx, fy = esc._pt(hacia, True)
                V, ox = self.mcur["V"], self.mcur["ox"]
                u, v, z = V.project((fx, fy, V.piso + 0.9), W, H, ox)
                if z > 0.3:
                    return u, v, "lugar"
        return None

    def _obj_box(self, it, sp=None):
        """(u centro, y de arriba, ancho, alto, z) de un objeto del piso en la capa (None si no se ve)."""
        W, H = self.W, self.H
        sp = sp or it.get("sp")
        if self.mcur is not None:
            V, ox = self.mcur["V"], self.mcur["ox"]
            fx, fy, hw = self._ground_world(it)
            zb = self.mcur["esc"].terreno(fx, fy) + it.get("_zb", 0.0)
            u, v, z = V.project((fx, fy, V.piso + zb), W, H, ox)
            if z < 0.6:
                return None
            h = hw * V.ppu(z, W, H)
        else:
            h = it.get("size", 0.15) * H
            u, v, z = it.get("x", 0.5) * W + self.world_dx(it), self._base_y() - 0.025 * H, None
        e = prop_img(sp, h=max(8, int(h))) if sp and has_prop(dict(it, sp=sp)) else None
        w = e.width if e is not None else h
        return float(u), float(v - h * 0.92), float(w), float(h), z

    def _trab_tool_pt(self, spec, obj, tt):
        """Dónde está la herramienta del trabajo ahora (x, y) en la capa, o el objeto si el trabajo no tiene."""
        evs = self._evs_de(self._si)
        w = TJ.ventana(spec, evs)
        b = self._obj_box(obj)
        if w is None or b is None:
            return None
        ta, tb = w
        prog = min(1.0, max(0.0, (tt - ta) / max(0.3, tb - ta)))
        x, y, _ = TJ.punto_herramienta(spec["que"], b[:4], max(0.0, tt - ta), prog)
        return x, y

    def acc_pose(self, who, px, hy, hh, pl, con_brazos):
        """Pose de las acciones de who (None si no hace ninguna). px = x en la capa, hy = y de su cabeza, hh = alto."""
        est = self.acc_estados(who, self.now)
        jg = self.mcur["esc"].juega(who, self.now) if self.mcur is not None else None
        if not est and jg is None:
            return None
        W, H = self.W, self.H
        dirx, tdx, mira, detras, puntos, costado = {}, {}, {}, {}, {}, {}
        for e in est:
            it = e["it"]
            if it["que"] == "trepar" and "_dura" not in it:
                w_ = AC.ventana(it, self._evs_de(self._si))
                it["_dura"] = max(0.8, w_[1] - w_[0]) if w_ else 2.0
            if it.get("_dir") and self.mcur is not None:  # empuja: mira hacia donde va el objeto en la vista de ahora
                V_, ua = self.mcur["V"], [0, 0]
                for j_, (x_, y_) in enumerate(it["_dir"]):
                    ua[j_] = float(V_.project((x_, y_, V_.piso), W, H, self.mcur["ox"])[0])
                dirx[id(it)] = 1.0 if ua[1] >= ua[0] else -1.0
            h = self._hacia(who, it.get("hacia"), pl)
            if not h or h[2] == "propio":
                continue
            x, y, tipo = h
            puntos[id(it)] = (x, y, tipo)
            d = x - px
            dirx[id(it)] = max(-1.0, min(1.0, d / (0.15 * W))) if abs(d) > 2 else (1.0 if tipo != "cielo" else 0.0)
            mira[id(it)] = (max(-1.0, min(1.0, d / (0.2 * W))), max(-1.0, min(1.0, (y - hy) / (0.2 * H))))
            if it["que"] == "apoyarse" and tipo == "personaje":  # lo que falta para tocarlo (poquito: antes camina hasta ahí)
                bp = getattr(self, "_box_prev", {})
                wo, wt = [(bp.get(q_) or (0, 0, 0.5 * hh))[2] for q_ in (who, it["hacia"])]
                gap = abs(d) - 0.5 * (wo + wt) * 0.80
                tdx[id(it)] = math.copysign(min(0.22 * hh, max(0.0, gap)), d)
            if tipo == "personaje" and it["que"] in ("abrazar", "esconderse"):
                bp = getattr(self, "_box_prev", {})
                tgt = it.get("hacia")
                w_t = (bp.get(tgt) or (0, 0, 0.5 * hh))[2] if tgt in bp else 0.5 * hh
                w_o = (bp.get(who) or (0, 0, 0.5 * hh))[2] if who in bp else 0.5 * hh
                if it["que"] == "abrazar":  # hasta tocarlo (los cuerpos apenas se pisan: sin atravesarse)
                    gap = abs(d) - 0.5 * (w_o + w_t) * 0.82
                    cf = self._cara_px(tgt)
                    if cf:  # de costado (27/12): se frena antes de taparle la cara al otro
                        borde = cf[0] if d > 0 else cf[2]
                        libre = abs(borde - px) - 0.43 * w_o if (borde - px) * d > 0 else 0.0
                        gap = min(gap, libre)
                        costado[id(it)] = True
                    tdx[id(it)] = math.copysign(max(0.0, gap), d)
                else:  # detrás del otro: casi en su mismo lugar (lo tapa el de adelante)
                    tdx[id(it)] = d * 0.85
                    detras[id(it)] = it.get("hacia")
        for e in est:  # trabajos con herramienta: la mano va donde está la herramienta (no al centro del objeto)
            it = e["it"]
            if it.get("_trab") is not None:
                tp = self._trab_tool_pt(it["_trab"], it["_obj"], self.now)
                if tp is not None:
                    puntos[id(it)] = (tp[0], tp[1], "lugar")
                    if abs(tp[0] - px) > 2:
                        dirx[id(it)] = max(-1.0, min(1.0, (tp[0] - px) / (0.15 * W)))
                    mira[id(it)] = (max(-1.0, min(1.0, (tp[0] - px) / (0.2 * W))),
                                    max(-1.0, min(1.0, (tp[1] - hy) / (0.2 * H))))
        m = AC.pose(est, dict(hh=hh, tt=self.now, dirx=dirx, tdx=tdx, mira=mira, detras=detras,
                              con_brazos=con_brazos, quien=who, de_costado=costado))
        m["puntos"] = puntos
        if jg is not None:
            self._pose_juego(m, jg)
        return m

    def _cara_px(self, w):
        """Caja de la cara de w en la capa (x0, y0, x1, y1), con la posición del cuadro anterior; None si no se dibujó."""
        b_ = (getattr(self, "_box_prev", {}) or {}).get(w)
        if not b_:
            return None
        px, top, _, hh = b_
        key = w[2:] if w.startswith("G:") else w
        (f0, f1), hw, xo, _ = MW.FACE.get(key, MW.FACE_G)
        cx = px + xo * hh * (-1 if FACING.get(key, 0) and self._flip.get(w) else 1)
        return cx - hw * hh, top + f0 * hh, cx + hw * hh, top + f1 * hh

    def _pose_juego(self, m, jg):
        """Cómo se lo ve mientras juega en la plaza (juegos.py): sentado, trepando o con los brazos en alto."""
        _, _, z, rot, sen, fase, nombre = jg
        m["rot"] += rot
        m["sentado"] = max(m["sentado"], sen)
        t = self.now
        if fase == "parado":  # arriba de la casa del árbol: como en el piso, puede hablar y señalar
            return
        if fase == "trepa":
            s_ = math.sin(2 * math.pi * t * 1.15)
            br = (85.0 + 30 * s_, 85.0 - 30 * s_)
            if nombre == "casa_arbol":  # la escalera está atrás: sube y baja mirándola
                m["lado3d"] = ("espalda", 1)
        elif fase == "baja":  # ¡con los brazos arriba!
            br = (118.0 + 8 * math.sin(t * 17), 118.0 - 8 * math.sin(t * 17))
        elif fase == "arriba":
            br = (28.0, 28.0)
        elif nombre.startswith("columpio"):
            br = (62.0, 62.0)  # agarrado de las cuerdas
        else:
            br = (50.0, 50.0)
        if m["brazos"] is None:
            w = 1.0 if fase in ("trepa", "baja") else sen
            m["brazos"], m["w_brazos"] = br, w
        m["quieto"] = 1.0

    def _juegos_z(self):
        """Lo que se mueve en la plaza (hamacas y tabla), con su profundidad, para dibujarlo en orden con los personajes."""
        import juegos as JG
        esc, V, ox = self.mcur["esc"], self.mcur["V"], self.mcur["ox"]
        W, H, t, out = self.W, self.H, self.now, []
        lado = math.degrees(math.atan2(V.fwd[0], V.fwd[1]))

        def sprite(sp):
            c = getattr(self, "_jspr", None) or {}
            self._jspr = c
            k = (sp, round(lado, 1))
            if k not in c:
                from PIL import ImageEnhance
                im = Image.open(os.path.join(OBJ3D_DIR, prop_lado(sp, -lado) + ".png")).convert("RGBA")
                al_ = im.getchannel("A")
                im = ImageEnhance.Contrast(ImageEnhance.Color(im.convert("RGB")).enhance(1.15)).enhance(1.08).convert("RGBA")
                im.putalpha(al_)
                c[k] = np.array(im.crop(im.getchannel("A").getbbox()))
            return c[k]

        def pega(a, quad, z):
            import cv2
            q = np.array(quad, np.float32)
            x0, y0 = np.floor(q.min(0)) - 2
            x1, y1 = np.ceil(q.max(0)) + 2
            if x1 < 0 or y1 < 0 or x0 > W or y0 > H or x1 - x0 > 4 * W or y1 - y0 > 4 * H:
                return
            h_, w_ = a.shape[:2]
            esc_ = max(1.0, h_ / max(8.0, y1 - y0))  # achica primero (sin dientes de sierra)
            b = a.astype(np.float32)
            b[..., :3] *= b[..., 3:] / 255
            b = cv2.resize(b, (max(1, int(w_ / esc_)), max(1, int(h_ / esc_))), interpolation=cv2.INTER_AREA)
            h_, w_ = b.shape[:2]
            M = cv2.getPerspectiveTransform(np.array([(0, 0), (w_, 0), (w_, h_), (0, h_)], np.float32), (q - (x0, y0)).astype(np.float32))
            o = cv2.warpPerspective(b, M, (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_LINEAR)
            al = np.clip(o[..., 3:], 1e-3, 255)
            o[..., :3] = np.clip(o[..., :3] * 255 / al, 0, 255)
            im = self._luz(Image.fromarray(np.clip(o, 0, 255).astype(np.uint8), "RGBA"), "plaza")
            return lambda layer: self._put(layer, im, (int(x0), int(y0)), z, eps=0.35)

        def P(x, y, z):
            u, v, d = V.project((x, y, V.piso + z), W, H, ox)
            return float(u), float(v), float(d), float(V.ppu(d, W, H)) if d > 0.3 else 0.0
        if self.mcur["esc"].theme_juego not in ("plaza", "noche_plaza"):  # en el bosque no hay hamacas ni tabla
            return []
        for n, x in zip(("columpio_izq", "columpio_der"), JG.HAM_X):
            _, y, z = JG.ham_pt(x, esc.plaza.hamaca(n, t))
            a, b = P(x, JG.HAM_Y, JG.HAM_Z), P(x, y, z)
            if min(a[2], b[2]) < 0.8:
                continue
            im = sprite("columpio31")
            an = 0.5 * 1.42
            f = pega(im, [(a[0] - an * a[3], a[1]), (a[0] + an * a[3], a[1]), (b[0] + an * b[3], b[1] + 0.12 * b[3]), (b[0] - an * b[3], b[1] + 0.12 * b[3])], b[2] + 0.22)
            if f:
                out.append((b[2] + 0.22, f))
        c = P(*JG.SUB_C, JG.SUB_Z)
        if c[2] > 0.8:
            im = sprite("tabla31")
            an = (JG.SUB_L + 0.55) * c[3]
            al = 2 * an * im.shape[0] / im.shape[1]
            r = -math.radians(esc.plaza.tabla(t))
            base = 0.30 * al  # del eje al borde de abajo de la imagen
            pts = [(-an, base - al), (an, base - al), (an, base), (-an, base)]
            f = pega(im, [(c[0] + x * math.cos(r) - y * math.sin(r), c[1] + x * math.sin(r) + y * math.cos(r)) for x, y in pts], c[2] + 0.2)
            if f:
                out.append((c[2] + 0.2, f))
        return out

    def _toma(self, rg, c, acc, pl, m, bl):
        """Pose entera renderizada (3d/poses.py): Toto rodando según lo que avanza; Abu guardándose en el caparazón."""
        que, u, it = acc["toma"]
        if que == "rodar":
            o = pl.get(c) if pl else None
            if o and o.get("walk", 0) > 0.02:  # sin patinar: una vuelta cada 2·pi·radio recorridos
                sg_ = 1 if o.get("dirx", 0) >= 0 else -1
                v = sg_ * o.get("walked", 0.0) / (math.pi * 0.95 * o["alto"])
                self._vuelta_t = v
            else:
                v = it.get("vueltas", 1) * AC.suave(min(1.0, u / 0.9)) * (it.get("lado") or 1)
            return rg.toma(f"rodar_{int(round(v * 24)) % 24:02d}")
        k = min(8, int(round(u * 8)))
        if k == 4 and it.get("asoma"):
            return rg.toma("capa_4_c1" if bl else ("capa_4_m1" if m else "capa_4"))
        return rg.toma(f"capa_{k}")

    def brazo_apunta(self, rg, flip, kk, px, top, rig_pad, s2w, x, y):
        """Ángulos (arm_l, arm_r) para que una mano de Bombolín apunte a (x, y) de la capa (el brazo del lado del
        punto; el otro queda abajo). Se busca el ángulo cuya mano queda más alineada con el punto."""
        side = "R" if (x >= px) != bool(flip) else "L"
        best, bang = None, 0.0
        for a in range(0, 136, 5):
            ang = -a if side == "L" else a
            mm = rg.manos(ang if side == "L" else 0.0, ang if side == "R" else 0.0)
            if side not in mm or side not in getattr(rg, "_punta", {}):
                continue
            hx, hy_ = mm[side]
            _, _, pvx, pvy = rg._punta[side]
            pvx, pvy = pvx - rg.crop[0], pvy - rg.crop[1]

            def scr(xx, yy):
                X = (s2w - xx * kk) if flip else xx * kk
                return px - s2w / 2 + X, top - rig_pad + yy * kk
            P0, P1 = scr(pvx, pvy), scr(hx, hy_)
            v1 = (P1[0] - P0[0], P1[1] - P0[1])
            v2 = (x - P0[0], y - P0[1])
            n1, n2 = math.hypot(*v1) or 1, math.hypot(*v2) or 1
            cs = (v1[0] * v2[0] + v1[1] * v2[1]) / (n1 * n2)
            if best is None or cs > best:
                best, bang = cs, a
        return side, bang

    def acc_fx(self, frame, kind, k, hx, hy, hh, z, tt):
        """Extras dibujados de las acciones: letras «Z» que suben (dormir) y estrellitas que giran (caer)."""
        if k <= 0.02:
            return
        if kind == "zzz":
            for j in range(3):
                ph = (tt * 0.45 + j / 3) % 1.0
                sz = max(10, int(hh * (0.10 + 0.08 * ph)))
                a = int(255 * k * math.sin(math.pi * ph))
                im = Image.new("RGBA", (sz * 2, sz * 2), (0, 0, 0, 0))
                d = ImageDraw.Draw(im)
                d.text((sz, sz), "Z", font=font(F700, sz), fill=(255, 255, 255, a), anchor="mm",
                       stroke_width=max(2, sz // 9), stroke_fill=(70, 60, 140, a))
                im = im.rotate(12 - 20 * ph, resample=Image.BICUBIC)
                x = hx + hh * (0.22 + 0.30 * ph) + 0.05 * hh * math.sin(ph * 6 + j)
                y = hy - hh * (0.15 + 0.55 * ph)
                self._put(frame, im, (int(x - sz), int(y - sz)), z)
        elif kind == "besos":  # k = segundos desde el beso: tres corazones que suben y se abren
            for j in range(3):
                u = (k - 0.09 * j) / 0.6
                if not 0 < u < 1:
                    continue
                r = hh * (0.055 + 0.02 * (j == 1)) * min(1.0, u * 5)
                n = max(6, int(r * 2.6))
                im = Image.new("RGBA", (n * 2, n * 2), (255, 70, 120, 0))
                d = ImageDraw.Draw(im)
                pts = [(n + n * 0.052 * 16 * math.sin(a_) ** 3, n - n * 0.052 * (13 * math.cos(a_) - 5 * math.cos(2 * a_) - 2 * math.cos(3 * a_) - math.cos(4 * a_)))
                       for a_ in (q * math.pi / 20 for q in range(40))]
                al = int(255 * min(1.0, (1 - u) * 3))
                d.polygon(pts, fill=(255, 70, 120, al))
                d.ellipse([n * 0.42, n * 0.45, n * 0.78, n * 0.75], fill=(255, 190, 210, int(al * 0.9)))
                im = im.resize((n, n), Image.LANCZOS)
                x = hx + hh * (0.10 * (j - 1) * (1 + u)) + 0.02 * hh * math.sin(u * 7 + j)
                self._put(frame, im, (int(x - n / 2), int(hy - hh * (0.20 + 0.42 * u) - n / 2)), z)
        elif kind == "estrellas":
            hy -= 0.52 * hh  # por encima del cuerpo acostado: antes le cruzaban la cara (2/1/2027)
            r = max(6, int(hh * 0.07))
            for j in range(4):
                a = tt * 5 + j * math.pi / 2
                x, y = hx + math.cos(a) * hh * 0.32, hy - hh * 0.05 + math.sin(a) * hh * 0.09
                im = Image.new("RGBA", (r * 2 + 6, r * 2 + 6), (0, 0, 0, 0))
                d = ImageDraw.Draw(im)
                pts = [(r + 3 + (r if q % 2 == 0 else r * 0.45) * math.cos(-math.pi / 2 + q * math.pi / 5),
                        r + 3 + (r if q % 2 == 0 else r * 0.45) * math.sin(-math.pi / 2 + q * math.pi / 5))
                       for q in range(10)]
                d.polygon(pts, fill=(255, 220, 40, int(255 * k)), outline=(150, 90, 0, int(255 * k)))
                im = im.rotate(math.degrees(a) * 0.5, resample=Image.BICUBIC)
                self._put(frame, im, (int(x - im.width / 2), int(y - im.height / 2)), z)

    def acc_transform(self, s2, xy, m, colgado_px=0.0):
        """Gira (cabeza abajo, se cae), aplasta de costado y espeja (girar) la imagen ya armada del personaje sin
        meterlo en el piso: lo de más abajo queda donde estaban los pies y el centro donde estaba. Devuelve la imagen,
        su nueva posición y la caja del cuerpo (top, alto, ancho)."""
        bb = s2.getchannel("A").getbbox() or (0, 0, s2.width, s2.height)
        cx0 = xy[0] + (bb[0] + bb[2]) / 2
        bot0 = xy[1] + bb[3]
        im = s2.crop(bb)
        if m["sx"] != 1.0:
            im = im.resize((max(1, int(im.width * m["sx"])), im.height), Image.BILINEAR)
        if m["flip"]:
            im = im.transpose(Image.FLIP_LEFT_RIGHT)
        if abs(m["rot"]) > 0.5:
            im = im.rotate(m["rot"], resample=Image.BICUBIC, expand=True)
            b2 = im.getchannel("A").getbbox()
            if b2:
                im = im.crop(b2)
        x = int(cx0 - im.width / 2)
        y = int(bot0 - im.height - colgado_px)
        return im, (x, y), (y, im.height, im.width)

    # ------------------------------------------------------------ orientación, traspasos y bordes
    RESPALDO = {"espalda": ("espalda", "atras4", "perfil", "tres4"), "atras4": ("atras4", "espalda", "perfil", "tres4"),
                "tres4": ("tres4", "perfil"), "perfil": ("perfil", "tres4")}
    SIN_PERFIL = ("G:Rorro",)  # su boquita de perfil puro es una línea: camina de tres cuartos (en las vueltas sí se usa)
    LADOS = (("frente", 0), ("leve", 24), ("tres4", 45), ("perfil", 90), ("atras4", 135), ("espalda", 180))

    def _giro_de(self, c, tt):
        """dict(mode="giro", who, ang=grados | hacia=personaje/lugar, frm, hasta): lado que pide la puesta en escena
        (ang: 0 de frente, 90 de costado a la derecha, -90 a la izquierda, 180 de espaldas)."""
        evs = self._evs_de(self._si) if getattr(self, "_si", None) is not None else []
        for it in getattr(self, "_giros", []):
            if it.get("who") == c:
                w = AC.ventana(it, evs)
                if w and w[0] <= tt <= w[1] + 0.2:
                    return it
        return None

    def _yaw(self, c, orients, sg, pl, tt, speaking, girar=None):
        """Personajes en 360 grados (22/12): hacia qué lado mira c en este cuadro (nombre del lado, a la derecha,
        ¿quieto?). Caminando, hacia donde va (si se aleja se le ve la espalda); quieto, gira hacia el que habla, y el
        que habla, un poco hacia los que lo escuchan (la boca siempre se ve). Los giros pasan por los lados
        intermedios en vez de saltar. None = sin mundo 3D o sin capas: como siempre."""
        mc = self.mcur
        if mc is None or not orients:
            return None
        esc, V = mc["esc"], mc["V"]
        tag = (sg.get("t0"), mc["vn"])
        anda = esc.rumbo(c, V, tt)
        if girar is not None and "espalda" in orients and "perfil" in orients:
            y = 360 * AC.suave(girar)
            y = y if y <= 180 else y - 360
            quieto = True
        else:
            quieto = anda is None
            gi = self._giro_de(c, tt)
            if gi is not None and quieto:
                y = float(gi.get("ang", 0))
                if gi.get("hacia"):
                    p = esc.track(gi["hacia"], tt)[:2] if gi["hacia"] in pl else esc._pt(gi["hacia"], True)
                    y = esc.hacia_deg(c, p, V, tt)
            elif not quieto:
                y = anda
            elif self.emo(c) in EMO_NUEVAS:
                y = 0.0  # la cara con emoción se ve de frente
            elif tt < 1.0 or sg.get("dance") or sg.get("clip") or "leve" not in orients or \
                    self.acc_estados(c, tt) or self.acc_estados(c, tt + 0.25):
                y = 0.0
            else:
                y = self._yaw_charla(c, esc, V, pl, tt, speaking)
            y = self._suave(("yaw", c), y, 0.07 if not quieto else 0.11, tag)
        a = abs(y)
        lados = [(n, g) for n, g in self.LADOS if n == "frente" or n in orients or not quieto]
        n, g = min(lados, key=lambda e: abs(e[1] - a))
        prev = self._lado_prev.get(c)
        if prev and prev[0] == self._fi - 1 and prev[2] == tag and girar is None:
            gp = dict(self.LADOS)[prev[1]]
            if prev[1] in dict(lados) and abs(gp - a) < abs(g - a) + 5:  # sin titubear entre dos lados
                n = prev[1]
        if c == "LULA" and girar is None and n in ("atras4", "espalda"):
            n = "perfil"  # de espaldas es una nube sin cara (1/1)
        if n == "perfil" and girar is None and c in self.SIN_PERFIL:
            n = "tres4"
        self._lado_prev[c] = (self._fi, n, tag)
        self._yaw_obj[c] = dict(self.LADOS).get(n, 0) * (1 if y >= 0 else -1)
        return n, y >= 0, quieto

    def _yaw_charla(self, c, esc, V, pl, tt, speaking):
        otros = [w for w in pl if w != c and pl[w]["vis"]]
        if not otros:
            return 0.0
        if speaking == c or speaking == "ALL":
            tx = (self.cur_ev or {}).get("text", "").lower()
            if speaking == "ALL" or any(k in tx for k in ("contigo", "conmigo", "ayúda", "¿y tú", "tú también", "amiguit",
                                                         "¿la ves", "¿lo ves", "¿los ves", "¿las ves")):
                return 0.0  # le habla al niño
            ps = [esc.track(w, tt)[:2] for w in otros]
            p, tope = (sum(q[0] for q in ps) / len(ps), sum(q[1] for q in ps) / len(ps)), 26.0
        elif speaking in otros:
            p, tope = esc.track(speaking, tt)[:2], 45.0
        else:
            st = self._sv.get(("yaw", c))  # nadie habla: se queda como estaba
            return float(st[1]) if st is not None and st[0] >= self._fi - 1 else 0.0
        a = esc.hacia_deg(c, p, V, tt)
        lleva = c in self._vivo_peg or any(it.get("who") == c and it["mode"] in self.PEGADOS
                                           for it in getattr(self, "_stage_items", []))
        if lleva:
            tope = min(tope, 26.0)  # lo que lleva puesto o en la mano está pensado para verse de frente
        if abs(a) < 14:
            return 0.0
        return math.copysign(min(tope, max(24.0, 0.6 * min(abs(a), 180 - abs(a) + 30))), a)

    def _capa_orient(self, orients, ori):
        """La orientación pedida o la más parecida que exista (sin espalda: perfil; sin 3/4: perfil); None = frente."""
        if ori == "frente" or not orients:
            return None
        for o in self.RESPALDO.get(ori, (ori,)):
            if o in orients:
                return orients[o]
        return None

    def _dibujo_orient(self, O, mouth, bl, mood, ciclo, dist, alto, hh, der, tt, i, contorno=False, quieto=None, empuja=None):
        """Arma el personaje de costado: (imagen, ancla de los pies, (sombra, ancla), escala, rebote en px o None si
        no tiene piernas, ancho del cuerpo)."""
        if quieto is not None:  # parado mirando hacia un lado: gestos de siempre (brazos, cabeza, mirada) sin caminar
            ra, rb, head, gx, gy = quieto
            comp = O.compose_o(mouth, bl, mood, "parado", 0, head=head * 0.6, brazos=(ra, rb),
                               wings=22 * math.sin(tt * 42), gx=gx, gy=gy, cola=3 * math.sin(tt * 1.7 + i))
            return self._orient_final(O, comp, hh, der, O.sombra("parado", 0), None, contorno)
        if not O.tiene_piernas(ciclo):
            ciclo = "caminar" if O.tiene_piernas("caminar") else ciclo  # el pingüino solo camina
        n_, zf = O.ciclo(ciclo)
        fase = dist / max(1e-6, zf * alto)
        kf = int(math.floor(fase * n_)) % n_
        info = O.cfg.get("ciclos_info", {}).get(ciclo, {})
        amp_b = info.get("brazos_grados_sugerido", 35 if ciclo == "correr" else 18)
        comp = O.compose_o(mouth, bl, mood, ciclo, kf, head=1.5 * math.sin(tt * 3.0 + i),
                           brazos=empuja or amp_b * math.sin(2 * math.pi * fase), wings=22 * math.sin(tt * 42), gx=0.7, gy=-0.1,
                           cola=6 * math.sin(2 * math.pi * fase))
        con = O.tiene_piernas(ciclo)
        return self._orient_final(O, comp, hh, der, O.sombra(ciclo, kf) if con else None,
                                  O.rebote(ciclo, kf) if con else None, contorno)

    def _orient_final(self, O, comp, hh, der, sh, sube, contorno):
        """Contorno (invitados), tamaño, espejado y sombra del personaje visto de un lado."""
        if contorno:  # invitados: el mismo contorno fino que su sprite de frente (a la resolución del lienzo)
            comp = outline(comp, px=max(5, int(round(5 * O.N / 630))))
        kk = hh / O.core_h
        size = (max(1, int(comp.width * kk)), max(1, int(comp.height * kk)))
        s2 = comp.resize(size, Image.LANCZOS if contorno else Image.BILINEAR)
        anc = [O.ancla[0] * kk, O.ancla[1] * kk]
        if sh is not None:
            sh = sh.resize((size[0], max(1, int(sh.height * kk))), Image.BILINEAR)
        if not der:
            s2 = s2.transpose(Image.FLIP_LEFT_RIGHT)
            anc[0] = s2.width - anc[0]
            if sh is not None:
                sh = sh.transpose(Image.FLIP_LEFT_RIGHT)
        return s2, anc, ((sh, tuple(anc)) if sh is not None else None), kk, (sube * kk if sube is not None else None), \
            int(O.core_w * kk)

    def _orient(self, c, sg, pl, run, tt, i, hpx):
        """(orientación, mira a la derecha, ciclo, distancia recorrida) para elegir las capas de costado.
        Mundo 3D: según la dirección de la caminata respecto de la cámara (mundo.orientacion). Carrera: de perfil
        hacia la derecha mientras corre (al arrancar y frenar, tres cuartos). La distancia va en unidades del mundo
        (mundo) o en píxeles de la salida (carrera), para que el paso coincida con lo que se mueve el piso."""
        mc = self.mcur
        if mc is not None:
            esc = mc["esc"]
            o, der = esc.orientacion(c, mc["V"], tt)
            if o == "perfil" and c in self.SIN_PERFIL:
                o = "tres4"
            return o, der, ("correr" if esc.corre(c, tt) else "caminar"), pl[c].get("walked", 0.0)
        if self.race_cur and run > 0.02:
            o = "frente" if run < 0.12 else ("tres4" if run < 0.4 else "perfil")
            return o, True, ("correr" if self.race_v > 0.2 else "caminar"), self.race_off + self.lead_dx(c) * self.W
        return "frente", True, "caminar", 0.0

    def _caja_cuerpo(self, w):
        px, top, ww, hh = self.box[w]
        return (px - 0.42 * ww, top + 0.05 * hh, px + 0.42 * ww, top + hh)

    def _cajas_aprox(self, items, pl):
        """Cajas del cuerpo de todos antes de dibujar (para que un objeto en la mano no atraviese a otro)."""
        out = {}
        for w in items:
            o = pl[w]
            if not o["vis"]:
                continue
            key = w[2:] if w.startswith("G:") else w
            hh = o["alto"] * o["ppu"]
            hw = 0.38 * MW.ASPECT.get(key, 0.9) * hh
            top = o["by"] - (o["vuelo"] + o["alto"]) * o["ppu"]
            out[w] = (o["px"] - hw, top, o["px"] + hw, top + hh)
        return out

    def cara(self, w, cam=False):
        """Caja de la cara de w en este cuadro (píxeles de la capa de personajes). cam=True: la caja sin el giro de las
        acciones (al caerse, la cámara no corre detrás de la caja que gira)."""
        px, top, ww, hh = self.box[w] if (not cam or w in self._inv) else (self.cbox.get(w) or self.box[w])
        key = w[2:] if w.startswith("G:") else w
        (f0, f1), hw, xo, _ = MW.FACE.get(key, MW.FACE_G)
        if w in self._inv:  # cabeza abajo: la cara está en la parte de abajo de la caja
            f0, f1 = 1 - f1, 1 - f0
        cx = px + xo * hh * (-1 if FACING.get(key, 0) and self._flip.get(w) else 1)
        return cx - hw * hh, top + f0 * hh, cx + hw * hh, top + f1 * hh

    def _tapa_cara(self, b, menos=None):
        """¿La caja b se mete en la cara de alguien? Devuelve esa cara o None."""
        for w in self.box:
            if w == menos:
                continue
            f = self.cara(w)
            if b[0] < f[2] and f[0] < b[2] and b[1] < f[3] and f[1] < b[3]:
                return f
        return None

    def _dentro_o_fuera(self, c, px, top, ww, hh):
        """Sin cámara 3D: si la cara de c queda cortada por el borde izquierdo o derecho, se lo corre adentro (si
        más de la mitad de la cara ya estaba adentro) o del todo afuera."""
        W = self.W
        self.box[c] = (px, top, ww, hh)
        x0, _, x1, _ = self.cara(c)
        m = 0.03 * W
        fw = x1 - x0
        if x0 < m and x1 > 0:
            px += (m - x0) if x1 > fw / 2 else -x1 - 2
        elif x1 > W - m and x0 < W:
            px -= (x1 - (W - m)) if (W - x0) > fw / 2 else -(W - x0) - 2
        return int(px)

    def _cam_ok(self, cx_, cy_, z_, speaking, caras=None):
        """¿Con este recorte ninguna cara queda cortada por el borde (y la del que habla, adentro)?"""
        W, H = self.W, self.H
        caras = caras if caras is not None else {w: self.cara(w, cam=True) for w in self.box}
        if z_ <= 1.001:
            win = (0, 0, W, H)
        else:
            cw, ch = W / z_, H / z_
            x0 = min(max(cx_ - cw / 2, 0), W - cw)
            y0 = min(max(cy_ - ch / 2, 0), H - ch)
            win = (x0, y0, x0 + cw, y0 + ch)
        mx, my = 0.025 * (win[2] - win[0]), 0.02 * (win[3] - win[1])
        for w, f in caras.items():
            if w[2:] == "Rosaura dormida" and w != speaking:
                continue  # Rosaura es enorme: en un primer plano de otro se ve solo una parte de ella
            fuera = f[2] <= win[0] or f[0] >= win[2] or f[3] <= win[1] or f[1] >= win[3]
            dentro = f[0] >= win[0] + mx and f[2] <= win[2] - mx and f[1] >= win[1] + my and f[3] <= win[3] - my
            if w == speaking and not dentro:
                return False
            if not (fuera or dentro):
                return False
        return True

    def sin_cortes(self, cx, cy, z, speaking):
        """Cámara sin mundo 3D (carrera, escenas de siempre): mueve la ventana (y si hace falta abre el plano) hasta
        que ninguna cara quede cortada por el borde: cada una adentro con margen o del todo afuera, y la del que
        habla siempre adentro."""
        W, H = self.W, self.H
        caras = {w: self.cara(w, cam=True) for w in self.box}
        if not caras:
            return cx, cy, z
        sp_c = (caras[speaking][0] + caras[speaking][2]) / 2 if speaking in caras else None

        def ok(cx_, z_, cy_=None):
            return self._cam_ok(cx_, cy if cy_ is None else cy_, z_, speaking, caras)
        if ok(cx, z):
            return cx, cy, z
        dxs = (0.0, 0.04, -0.04, 0.08, -0.08, 0.12, -0.12, 0.17, -0.17, 0.23, -0.23, 0.3, -0.3, 0.38, -0.38,
               0.45, -0.45)
        # primero se abre el plano; si no alcanza, se acerca para dejar del todo afuera al que quedaría cortado
        # (en vertical manda la regla: mejor menos personajes que una cara cortada)
        zs = [z - 0.08 * k for k in range(0, 40) if z - 0.08 * k > 1.0] + [1.0] + \
             [max(z, 1.0) + 0.1 * k for k in range(1, 7)]
        for zz in zs:
            for dyf in (0.0, 0.06, -0.06):
                for d in dxs:
                    cx_ = (sp_c if sp_c is not None else cx) + d * W / zz
                    if ok(cx_, zz, cy + dyf * H / zz):
                        return cx_, cy + dyf * H / zz, zz
        return cx, cy, z

    def dust(self, frame, px, ww, base_y, tt, i, run):
        """Nubecitas de polvo que quedan atrás de los pies al correr."""
        W, H = self.W, self.H
        d = ImageDraw.Draw(frame, "RGBA")
        for k in range(4):
            age = (tt * 2.2 + k / 4 + i * 0.13) % 1.0
            x = px - ww * 0.3 - age * 0.12 * W * min(1.0, self.race_v / 0.4)
            y = base_y - 0.012 * H - age * 0.03 * H
            r = (0.012 + 0.03 * age) * H * run
            d.ellipse([x - r, y - r, x + r, y + r], fill=(245, 230, 205, int(150 * (1 - age))))

    def _gesto(self, c, tt, i, is_sp):
        """El gesto de la palabra que dice c ahora (o que acaba de decir). En los bailes y las carreras, no."""
        ev = self.cur_ev
        if ev is None or self.race_cur or self.segs[self._si].get("dance"):
            return None
        if is_sp and ev.get("sp") == c:
            self._gev = getattr(self, "_gev", {})
            self._gev[c] = ev
        else:  # termina el gesto de su última palabra mientras empieza a hablar otro
            ev = getattr(self, "_gev", {}).get(c)
            if ev is None or not (ev["t"] <= tt < ev["t"] + ev.get("dur", 0) + 0.5):
                return None
        return GE.gesto(ev, tt, i)

    def _pasos(self, who):
        """[(t, x, y, lado, rumbo x, rumbo y)] de cada pisada de la escena (se calcula una vez)."""
        esc = self.mcur["esc"]
        k = (id(esc), who)
        if not hasattr(self, "_pis"):
            self._pis = {}
        if k not in self._pis:
            sg = self.segs[self._si]
            V, out, n, ant = self.mcur["V"], [], None, None
            alto = V.alto.get(who[2:] if who.startswith("G:") else who, 1.2)
            paso = 0.30 * max(0.5, alto)
            t = sg["t0"]
            while t < sg["t1"]:
                x, y, spd, (dx, dy), wa = esc.track(who, t)
                if ant is not None and spd > 0.02 and int(wa / paso) != n and abs(esc.elev(who, t) - esc.terreno(x, y)) < 0.05 and not esc.juega(who, t):
                    q = math.hypot(dx, dy) or 1.0
                    l_ = 1 if int(wa / paso) % 2 else -1
                    out.append((t, x - l_ * dy / q * 0.13 * alto, y + l_ * dx / q * 0.13 * alto, l_, dx / q, dy / q))
                n, ant = int(wa / paso), t
                t += 0.05
            self._pis[k] = (out, alto)
        return self._pis[k]

    def _ficha(self, fr, it, si, tt):
        """Una pista (dibujo) fija en la pantalla (2/1/2027): entra con un rebote, se balancea y no se va con la cámara.
        dict(mode="ficha", sp=…, frm=, hasta=, x=, y=, size=)."""
        W, H = self.W, self.H
        ts = [e["t"] for e in self.events if e["seg"] == si]
        f0 = it.get("frm", 0)
        t0 = ts[f0] if 0 < f0 < len(ts) else self.segs[si]["t0"]
        q = max(0.0, tt - t0)
        k = 1.0 if it.get("sigue") else min(1.0, q / 0.18) * (1 + 0.22 * math.exp(-6 * q) * math.sin(14 * q))
        im = prop_img(it["sp"], h=int(it.get("size", 0.25) * H))
        im = im.resize((max(2, int(im.width * k)), max(2, int(im.height * k))), Image.LANCZOS).rotate(3.5 * math.sin(tt * 2.1), resample=Image.BICUBIC, expand=True)
        x, y = int(it.get("x", 0.87) * W - im.width / 2), int(it.get("y", 0.20) * H - im.height / 2)
        so = Image.new("RGBA", im.size, (20, 20, 60, 0))
        so.putalpha(im.getchannel("A").filter(ImageFilter.GaussianBlur(5 * H / 1080)).point(lambda v: int(v * 0.32)))
        for c, dx, dy in ((so, int(0.005 * H), int(0.010 * H)), (im, 0, 0)):
            fr.paste(c, (x + dx, y + dy), c)

    def _rastros(self, frame, sg, tt):
        """Huellas de camello ya marcadas en la arena, a lo largo de un camino (2/1/2027):
        dict(mode="rastro", pts=[(x, y), …], frm=, hasta=). Dos dedos, grandes y oscuras; van debajo de todos."""
        rs = [it for it in sg.get("stage") or [] if it.get("mode") == "rastro"]
        if not rs:
            return
        mc, W, H = self.mcur, self.W, self.H
        V, ox = mc["V"], mc["ox"]
        li = sum(1 for e in self.events if e["seg"] == self._si and e["t"] <= tt) - 1
        noche = "noche" in (mc["esc"].theme or "")
        osc, luz = ((66, 62, 104), (176, 172, 214)) if noche else ((150, 98, 48), (255, 242, 212))
        for it in rs:
            if not it.get("frm", 0) <= max(0, li) <= it.get("hasta", 99):
                continue
            g = it.get("alto", 1.0)
            for (x1, y1), (x2, y2) in zip(it["pts"], it["pts"][1:]):
                largo = math.hypot(x2 - x1, y2 - y1) or 1.0
                dx, dy = (x2 - x1) / largo, (y2 - y1) / largo
                for i in range(int(largo / (0.74 * g))):
                    d_, l_ = i * 0.74 * g, 1 if i % 2 else -1
                    x, y = x1 + dx * d_ - l_ * dy * 0.20 * g, y1 + dy * d_ + l_ * dx * 0.20 * g
                    z0 = V.piso + mc["esc"].terreno(x, y)
                    u, v, z = (float(n) for n in V.project((x, y, z0), W, H, ox))
                    if z < 0.8 or not (-80 < u < W + 80 and 0 < v < H + 80):
                        continue
                    ua, va, _ = V.project((x + dx * 0.1, y + dy * 0.1, z0), W, H, ox)
                    ub, vb, _ = V.project((x - dy * 0.1, y + dx * 0.1, z0), W, H, ox)
                    ab = 1.9  # más abiertas que en la perspectiva real: de lejos se tienen que leer los dos dedos
                    e1, e2 = ((float(ua) - u) * g, (float(va) - v) * g * ab), ((float(ub) - u) * g, (float(vb) - v) * g * ab)
                    R_, E = int(3 * (abs(e1[0]) + abs(e2[0]) + abs(e1[1]) + abs(e2[1])) + 4), 3
                    im = Image.new("RGBA", (2 * R_ * E, 2 * R_ * E), osc + (0,))
                    d = ImageDraw.Draw(im)
                    cs = [(math.cos(a * math.pi / 12), math.sin(a * math.pi / 12)) for a in range(24)]
                    for oy, col, al in ((0.030 * V.ppu(z, W, H) * g, luz, 150), (0.0, osc, 190)):
                        for dedo in (-1, 1):  # dos dedos en gota, apenas abiertos adelante
                            pt = [(c * 2.0 * (1.0 if c > 0 else 0.85), s_ * 0.72 * (1.0 - 0.35 * c) + dedo * (0.82 + 0.16 * c)) for c, s_ in cs]
                            d.polygon([((R_ + a * e1[0] + b_ * e2[0]) * E, (R_ + oy + a * e1[1] + b_ * e2[1]) * E) for a, b_ in pt], fill=col + (al,))
                    self._put(frame, im.resize((2 * R_, 2 * R_), Image.LANCZOS), (int(u) - R_, int(v) - R_), z, eps=0.9)

    def _pisadas(self, frame, sg, tt, items):
        """Lo que deja cada paso (1/1/2027): huellas que se borran de a poco en la arena y la nieve, y una nubecita de polvo al pisar.
        Va en el piso, debajo de todos."""
        mc, W, H = self.mcur, self.W, self.H
        V, ox, th = mc["V"], mc["ox"], (mc["esc"].theme or "") + " " + (sg.get("theme") or "")
        if V.cfg.get("interior") or any(x in th for x in ("room", "cocina", "cuarto", "casaabu", "bath", "cave", "show")):
            return
        nieve = any(x in th for x in ("snow", "nieve", "xmas", "pueblo"))
        arena = any(x in th for x in ("beach", "playa", "desierto"))
        noche = any(x in th for x in ("noche", "night", "xmas", "pueblo"))
        polvo = (238, 244, 255) if nieve else (246, 226, 184) if arena else (226, 222, 190)
        if noche:
            polvo = tuple(int(v * 0.72) for v in polvo)
        huella = (120, 150, 205) if nieve else (150, 108, 62)
        self._rastros(frame, sg, tt)
        for who in items:
            if who in ("LULA", "ZUMBI") or (who[2:] if who.startswith("G:") else who) in V.vuelo:
                continue
            ps, alto = self._pasos(who)
            for (t, x, y, l_, dx, dy) in ps:
                ed = tt - t
                if ed < 0 or ed > 7.0 or (ed > 0.6 and not (nieve or arena)):
                    continue
                z0 = V.piso + mc["esc"].terreno(x, y)
                u, v, z = (float(q) for q in V.project((x, y, z0), W, H, ox))
                if z < 0.8 or not (-50 < u < W + 50 and 0 < v < H + 50):
                    continue
                k = V.ppu(z, W, H) * alto
                if nieve or arena:
                    f = min(1.0, ed / 0.08) * min(1.0, (7.0 - ed) / 2.5)
                    ua, va, _ = V.project((x + dx * 0.1, y + dy * 0.1, z0), W, H, ox)
                    ub, vb, _ = V.project((x - dy * 0.1, y + dx * 0.1, z0), W, H, ox)
                    e1, e2 = ((float(ua) - u) * 1.1 * alto, (float(va) - v) * 1.1 * alto), ((float(ub) - u) * 0.72 * alto, (float(vb) - v) * 0.72 * alto)
                    R_ = int(abs(e1[0]) + abs(e2[0]) + abs(e1[1]) + abs(e2[1]) + 4)
                    im = Image.new("RGBA", (2 * R_, 2 * R_), huella + (0,))
                    d = ImageDraw.Draw(im)
                    cs = [(math.cos(a * math.pi / 10), math.sin(a * math.pi / 10)) for a in range(20)]
                    for oy, col, al in ((0.022 * k, (255, 250, 235) if arena else (255, 255, 255), 70 if not noche else 25), (0.0, huella, 105)):
                        d.polygon([(R_ + c * e1[0] + s_ * e2[0], R_ + oy + c * e1[1] + s_ * e2[1]) for c, s_ in cs], fill=col + (int(al * f),))
                    self._put(frame, im, (int(u) - R_, int(v) - R_), z, eps=0.08)
                if ed < 0.55:  # nubecita
                    q = ed / 0.55
                    R_ = int(0.13 * k) + 4
                    im = Image.new("RGBA", (2 * R_, 2 * R_), polvo + (0,))
                    d = ImageDraw.Draw(im)
                    for j in range(4):
                        a = j * 2.4 + t * 7
                        r = k * (0.018 + 0.030 * q) * (1 + 0.3 * math.sin(j * 5 + t))
                        cx, cy = R_ + math.cos(a) * k * 0.065 * (0.4 + q), R_ - k * 0.03 * q + math.sin(a) * k * 0.018
                        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=polvo + (int((150 if nieve or arena else 90) * (1 - q)),))
                    im = im.filter(ImageFilter.GaussianBlur(max(0.6, 0.008 * k)))
                    self._put(frame, im, (int(u) - R_, int(v - 0.02 * k) - R_), z - 0.05, eps=0.1)

    def ambient(self, bg, theme, tt):
        """Vida en el fondo: mariposas en la pradera, luciérnagas de noche, copos de nieve, brillitos en el cuarto."""
        W, H = self.W, self.H
        d = ImageDraw.Draw(bg, "RGBA")
        if theme in ("meadow", "board", "track") and self.mcur is None:  # (en el mundo 3D, a su tamaño y en su lugar: vida.py)
            for k in range(3):
                x = (0.15 + 0.35 * k) * W + 0.12 * W * math.sin(tt * 0.45 + k * 2.1)
                # arriba, en la franja del cielo y los árboles: a la altura de las cabezas parecían paradas encima
                y = (0.14 + 0.05 * k) * H + 0.035 * H * math.sin(tt * 0.9 + k)
                e = emoji("🦋", int(0.10 * H))
                fl = 0.35 + 0.65 * abs(math.sin(tt * 9 + k))
                e = e.resize((max(4, int(e.width * fl)), e.height))
                bg.paste(e, (int(x - e.width / 2), int(y - e.height / 2)), e)
        elif theme in ("night", "xmas"):
            for k in range(18):
                x = W * ((k * 0.618 + 0.05 * math.sin(tt * 0.3 + k)) % 1.0)
                y = H * (0.35 + 0.4 * ((k * 0.377) % 1.0)) + 10 * math.sin(tt + k)
                a = int(180 * (0.5 + 0.5 * math.sin(tt * 3 + k * 1.7)))
                r = 0.006 * H
                d.ellipse([x - r * 2, y - r * 2, x + r * 2, y + r * 2], fill=(255, 240, 120, a // 4))
                d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 170, a))
        elif theme in ("snow", "noche_nieve"):
            for k in range(40):
                x = W * ((k * 0.618) % 1.0) + 30 * math.sin(tt * 1.2 + k)
                y = (H * ((k * 0.377) % 1.0) + tt * 0.06 * H * (1 + (k % 3) * 0.4)) % H
                r = 0.004 * H * (1 + k % 3)
                d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 230))
        elif theme in ("room", "show"):
            for k in range(14):
                x = W * ((k * 0.618) % 1.0) + 20 * math.sin(tt * 0.6 + k)
                y = H * (0.15 + 0.55 * ((k * 0.377 + tt * 0.02) % 1.0))
                a = int(150 * (0.5 + 0.5 * math.sin(tt * 2.2 + k * 1.3)))
                r = 0.004 * H
                d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 230, a))

    def _base_y(self):
        return 0.97 * self.H if self.W > self.H else 0.745 * self.H

    def stage_back(self, layer, items, tt):
        """Lo que va detrás de los personajes: río, charcos y objetos apoyados en el piso."""
        W, H = self.W, self.H
        by = self._base_y()
        d = ImageDraw.Draw(layer, "RGBA")
        for it in items:
            m = it["mode"]
            if m == "sky":  # objeto en el cielo (nube de lluvia, arcoíris), con un vaivén suave
                sz = int(it["size"] * H)
                e = prop_img(it["sp"], h=sz) if has_prop(it) else emoji(it["em"], sz)
                x = it["x"] * W + 0.01 * W * math.sin(tt * 0.6)
                y = it["y"] * H + 0.008 * H * math.sin(tt * 0.9)
                layer.alpha_composite(e, (int(x - e.width / 2), max(0, int(y - e.height / 2))))
            elif m == "river":
                y0, y1 = by - 0.30 * H, by - 0.17 * H
                pts = [(x, y0 + 8 * math.sin(x / 90 + tt * 2)) for x in range(0, W + 40, 40)]
                pts += [(x, y1 + 8 * math.sin(x / 110 + tt * 2.3)) for x in range(W, -40, -40)]
                d.polygon(pts, fill=(70, 160, 245, 235))
                for k in range(7):
                    x = (k * W / 6 + tt * 60) % (W + 200) - 100
                    yy = y0 + (y1 - y0) * (0.3 + 0.4 * ((k * 37) % 10) / 10)
                    d.arc([x, yy - 10, x + 120, yy + 10], 200, 340, fill=(235, 250, 255, 220), width=5)
            elif m == "puddle":
                cx, w = it["x"] * W, it["w"] * W
                cy = by - (0.10 if it.get("back") else 0.03) * H
                c = it.get("col", (120, 78, 40))
                d.ellipse([cx - w / 2, cy - w * 0.09, cx + w / 2, cy + w * 0.09], fill=c + (240,))
                d.ellipse([cx - w * 0.3, cy - w * 0.05, cx + w * 0.05, cy - w * 0.01],
                          fill=tuple(min(255, v + 50) for v in c) + (200,))
            elif m == "ground" and self.mcur is not None:
                continue  # mundo 3D: se dibuja junto con los personajes, en orden de profundidad (draw_cast)
            elif m == "ground":
                sz = int(it["size"] * H)
                e = prop_img(it["sp"], h=sz) if has_prop(it) else emoji(it["em"], sz)
                cx = it["x"] * W + self.world_dx(it)
                if cx < -e.width or cx > W + e.width:
                    continue
                bot = by - (0.10 * H if it.get("back") else 0.025 * H)
                shd = soft_shadow(int(e.width * 0.42), 0.45)
                layer.alpha_composite(shd, (int(cx - shd.width / 2), int(bot - shd.height / 2)))
                y = int(bot - e.height * 0.92 + 3 * math.sin(tt * 1.5 + cx))
                layer.alpha_composite(e, (int(cx - e.width / 2), max(0, y)))

    def _a_tiempo(self, it, si, tt):
        """Objetos que aparecen o se van en una palabra (para cambiar algo justo cuando se canta): «desde_palabra»
        = índice de la palabra de su frase «frm» desde la que se ve; «hasta» = (frase, palabra) desde la que ya no.
        Sin esas claves (lo de siempre) siempre es True."""
        if it.get("aparece_t") is not None and tt < float(it["aparece_t"]):  # tiempo absoluto (shorts de canciones)
            return False
        if "desde_palabra" not in it and "hasta" not in it:
            return True
        evs = [e for e in self.events if e["seg"] == si]

        def t_pal(k, w):
            if k >= len(evs):
                return float("inf")
            ws = evs[k].get("words") or evs[k].get("pals")
            return ws[min(w, len(ws) - 1)][0] if ws else evs[k]["t"]
        if "desde_palabra" in it and tt < t_pal(it.get("frm", 0), it["desde_palabra"]):
            return False
        if "hasta" in it:
            h = it["hasta"]
            if isinstance(h, (int, np.integer)):  # hasta=frase: se ve hasta que termina esa frase
                if h + 1 < len(evs) and tt >= evs[h + 1]["t"] - 0.05:
                    return False
            elif tt >= t_pal(*h):
                return False
        return True

    def _z_ground(self, it):
        """Profundidad de un objeto del piso en la vista activa del mundo 3D (None si no se ve)."""
        W, H = self.W, self.H
        V, ox = self.mcur["V"], self.mcur["ox"]
        fx, fy, hw = self._ground_world(it)
        if it.get("con"):  # se mueve con quien lo arrastra: su profundidad es la de ahora, no la del comienzo
            who, dx, dy = it["con"]
            q = self.mcur["esc"].track(who, self._tt_z)
            fx, fy = q[0] + dx, q[1] + dy
        u, v, z = V.project((fx, fy, V.piso + self.mcur["esc"].terreno(fx, fy) + it.get("_zb", 0.0)), W, H, ox)
        if z < 0.6 or hw * V.ppu(z, W, H) > 2 * H:
            return None
        return float(z)

    def _aparicion(self, it, tt):
        """Nada aparece ni se borra de golpe (2/1/2027, desde el día 30): un objeto que entra en mitad de la escena crece con un
        rebote y chispitas, y el que se va se achica. Si el mismo objeto ya estaba (volando, en otras manos) no hace nada.
        Devuelve (tamaño 0..1,2, avance de las chispas 0..1 o None)."""
        if self.ep["n"] < 30 or it.get("_trab") or it.get("mode") not in ("ground", "on"):
            return 1.0, None
        cache = self.__dict__.setdefault("_ap_cache", {})
        clave = (self._si, id(it))
        if clave not in cache:
            evs = self._evs_de(self._si)
            f0, f1 = it.get("frm", 0) or 0, it.get("hasta")
            otros = [o for o in (self.segs[self._si].get("stage") or []) if o is not it and o.get("mode") in ("ground", "on", "vuela") and o.get("sp")]
            cubre = lambda o, k: (o.get("frm", 0) or 0) <= k <= (99 if o.get("hasta") is None else o["hasta"])  # noqa: E731
            lugar = lambda o: o.get("mode") == it["mode"] and o.get("at") == it.get("at") and o.get("who") == it.get("who")  # noqa: E731
            t0 = t1 = None
            desde, hasta_ = 0.0, True
            if 0 < f0 < len(evs) and not any(o["sp"] == it.get("sp") and (cubre(o, f0 - 1) or cubre(o, f0)) for o in otros):
                t0 = evs[f0]["t"]
                desde = 0.78 if any(lugar(o) and cubre(o, f0 - 1) for o in otros) else 0.0  # cambia en el mismo lugar (la caja que se abre)
            if f1 is not None and f1 + 1 < len(evs) and not any((o["sp"] == it.get("sp") or lugar(o)) and (cubre(o, f1 + 1) or (o["mode"] == "vuela" and cubre(o, f1))) for o in otros):
                t1 = evs[f1 + 1]["t"]
            cache[clave] = (t0, t1, desde)
        t0, t1, desde = cache[clave]
        k, ch = 1.0, None
        if t0 is not None and -0.05 <= tt - t0 < 0.75:
            q = max(0.0, tt - t0)
            if q < 0.36:
                z = q / 0.36 - 1
                k = desde + (1 - desde) * max(0.04, 1 + 2.7 * z ** 3 + 1.7 * z ** 2)
            ch = q / 0.75
        if t1 is not None and 0 <= t1 - tt < 0.20:
            k = min(k, max(0.04, (t1 - tt) / 0.20))
        return k, ch

    def _chispitas(self, layer, x, y, r, q, z=None):
        """Chispitas de colores que se abren alrededor de lo que acaba de aparecer (q = avance 0..1)."""
        R_ = int(1.5 * r) + 6
        im = Image.new("RGBA", (4 * R_, 4 * R_), (255, 255, 255, 0))
        d = ImageDraw.Draw(im)
        for j in range(9):
            a = j * math.tau / 9 + 0.4
            di = r * (0.55 + 0.75 * (1 - (1 - q) ** 2)) * (1.0 if j % 2 else 0.82)
            cx, cy = 2 * (R_ + math.cos(a) * di), 2 * (R_ + math.sin(a) * di)
            e = 2 * r * (0.17 if j % 2 else 0.12) * math.sin(math.pi * min(1.0, 0.25 + 0.75 * q))
            col = ((255, 236, 120), (255, 255, 255), (255, 170, 200))[j % 3]
            d.polygon([p for k in range(4) for p in ((cx + e * math.cos(k * math.pi / 2), cy + e * math.sin(k * math.pi / 2)),
                                                     (cx + 0.3 * e * math.cos((k + 0.5) * math.pi / 2), cy + 0.3 * e * math.sin((k + 0.5) * math.pi / 2)))],
                      fill=col + (int(235 * min(1.0, 2.2 * (1 - q))),))
        im = im.resize((2 * R_, 2 * R_), Image.BOX)
        if z is not None:
            self._put(layer, im, (int(x - R_), int(y - R_)), z, eps=99)
        else:
            layer.alpha_composite(im, (max(0, int(x - R_)), max(0, int(y - R_))))

    def _ground_mundo(self, layer, it, tt):
        """Objeto apoyado en su punto del piso del mundo 3D, con sombra y tapado por lo que tenga delante."""
        if it.get("mode") == "_vivo":
            it["fn"](layer)
            return
        W, H = self.W, self.H
        V, ox = self.mcur["V"], self.mcur["ox"]
        fx, fy, hw = self._ground_world(it)
        salto, incl, apl, (fx, fy) = self._brinco(it, tt, fx, fy)
        zb = self.mcur["esc"].terreno(fx, fy) + it.get("_zb", 0.0)
        u, v, z = V.project((fx, fy, V.piso + zb), W, H, ox)
        if z < 0.6 or hw * V.ppu(z, W, H) > 2 * H:
            return  # detrás de la cámara en esta vista
        ap_k, ap_ch = self._aparicion(it, tt)
        if ap_ch is not None:
            alto_ = hw * V.ppu(z, W, H)
            self._chispitas(layer, float(u), float(v - 0.45 * alto_), 0.55 * alto_, ap_ch, float(z) + 0.05)
        if it.get("brillo"):  # luz propia (farol, vela): brillo=(r, g, b, fuerza 0..255), late despacito
            *col_, fz = it["brillo"]
            alto_ = hw * V.ppu(z, W, H)
            d_ = int(min(1.6 * H, alto_ * 2.6))
            yy, xx = np.mgrid[-1:1:96j, -1:1:96j]
            q_ = np.clip(1.0 - np.hypot(xx, yy), 0, 1) ** 1.8 * fz * (0.93 + 0.07 * math.sin(2.1 * tt))
            hal = Image.new("RGBA", (d_, d_), tuple(col_) + (0,))
            hal.putalpha(Image.fromarray(q_.astype(np.uint8)).resize((d_, d_), Image.BICUBIC))
            self._put(layer, hal, (int(u - d_ / 2), int(v - 0.5 * alto_ - d_ / 2)), float(z) + 0.02, eps=99)
        trab = it.get("_trab")
        if trab is not None:  # trabajo con las manos: la etapa de ahora, aplastada en cada golpe (trabajos.py)
            sp_, sx_, sy_, rot_, pop_ = TJ.estado_obj(trab, self._evs_de(self._si), tt)
            sz = max(8, int(hw * V.ppu(z, W, H)))
            e = (prop_img_etapas(sp_, trab["etapas"], sz) if sp_ and len(trab["etapas"]) > 1
                 else prop_img(prop_lado(sp_ or it["sp"], it.get("rumbo")), h=sz))
            e = e.resize((max(1, int(e.width * sx_)), max(1, int(e.height * sy_))), Image.LANCZOS)
            if rot_:
                e = e.rotate(rot_, resample=Image.BICUBIC, expand=True)
            eps = MW.EPS_OCL + 0.6 * e.width / max(1e-6, V.ppu(z, W, H))
            shd = soft_shadow(int(e.width * 0.57), 0.6)  # (2/1) asoma a los costados: un cofre ancho la tapaba entera y parecía flotar
            if it.get("sp") != "footprints":  # las huellas están pintadas en el piso: sin sombra
                self._put_piso(layer, shd, (int(u - shd.width / 2), int(v - shd.height / 2)), float(z), float(v), eps=eps)
            self._put(layer, e, (int(u - e.width / 2), int(v - e.height * 0.92)), float(z), eps=eps)
            if pop_ > 0:  # nubecita del cambio de etapa (tapa el cambio: nunca de golpe)
                pf = Image.new("RGBA", (int(e.width * 1.8) + 4, int(e.height * 1.4) + 4), (0, 0, 0, 0))
                dpf = ImageDraw.Draw(pf)
                for j in range(7):
                    a_ = j * 2 * math.pi / 7
                    rr = e.width * (0.16 + 0.25 * (1 - pop_))
                    cx_ = pf.width / 2 + math.cos(a_) * e.width * (0.35 + 0.3 * (1 - pop_))
                    cy_ = pf.height / 2 + math.sin(a_) * e.height * (0.25 + 0.2 * (1 - pop_))
                    dpf.ellipse([cx_ - rr, cy_ - rr, cx_ + rr, cy_ + rr], fill=(255, 255, 255, int(200 * pop_)))
                self._put(layer, pf, (int(u - pf.width / 2), int(v - e.height * 0.5 - pf.height / 2)), float(z) - 0.05,
                          eps=eps)
            return
        if has_prop(it) and not it.get("plano") and ap_k == 1.0 and not (it.get("brinca") or it.get("desliza") or it.get("con")):  # render dentro del escenario (escena3d.py), si ya está hecho
            dd = E3.dibujables(self, V, ox, it["sp"], fx, fy, zb, hw, it.get("giro", 0.0))
            if dd:
                for _, fn in dd:
                    fn(layer)
                return
        sz = max(8, int(hw * V.ppu(z, W, H) * ap_k))
        sp_ = it["sp"]
        if it.get("con") and os.path.exists(os.path.join(OBJ3D_DIR, sp_ + "_r9.png")):  # ruedas de 6 rayos en 10 cuadros: giran lo que avanza
            sp_ = f"{sp_}_r{int(it.get('_rueda', 0.0) / (hw * it.get('radio_rueda', 0.255)) * 57.2958 / 6.0) % 10}"
        if it.get("aletea"):  # aletea=[frases]: usa los cuadros SP_a0..SP_a4 (la sombra gigante mueve las alas)
            evs_ = self._evs_de(self._si)
            if any(k < len(evs_) and evs_[k]["t"] <= tt < evs_[k]["t"] + evs_[k]["dur"] for k in it["aletea"]):
                sp_ = f"{sp_}_a{int(round(2 - 2 * math.cos(tt * 11)))}"
        e = prop_img(prop_lado(sp_, it.get("rumbo")), h=sz) if has_prop(it) else emoji(it["em"], sz)
        if u < -e.width or u > W + e.width:
            return
        # el piso que está delante de su base (la alfombra) no lo tapa: margen = lo que mide su base en el mundo
        # (antes la alfombra le cortaba la base en línea recta y parecía hundido)
        eps = MW.EPS_OCL + 0.6 * e.width / max(1e-6, V.ppu(z, W, H))
        if it.get("plano"):  # dibujado sobre el piso (caminito de brillitos): sin sombra y centrado en su lugar
            self._put(layer, e, (int(u - e.width / 2), int(v - e.height / 2)), float(z), eps=eps)
            return
        shd = soft_shadow(max(8, int(e.width * (0.57 - 0.19 * min(1.0, salto)))), 0.6)
        if it.get("sp") != "footprints":  # pintadas en el piso: sin sombra
            self._put_piso(layer, shd, (int(u - shd.width / 2), int(v - shd.height / 2)), float(z), float(v), eps=eps)
        base = e.height * 0.92
        if abs(apl) > 0.002:
            e = e.resize((max(1, round(e.width * (1 + 0.7 * apl))), max(1, round(e.height * (1 - apl)))), Image.LANCZOS)
            base = e.height * 0.92
        if abs(incl) > 0.05:
            h0 = e.height
            e = e.rotate(incl, resample=Image.BICUBIC, expand=True)
            base += (e.height - h0) / 2
        self._put(layer, e, (int(u - e.width / 2), int(v - base - salto * 0.16 * sz)), float(z), eps=eps)

    def _brinco(self, it, tt, fx, fy):
        """Objeto del piso que salta solo (brinca=[(frase, saltos)]) y camina a los saltitos (desliza=[(frase, (x, y))]):
        (altura del salto 0..1, inclinación en grados, aplastamiento, lugar en el piso)."""
        salto = incl = apl = 0.0
        if it.get("con"):  # con=(quién, dx, dy): lo lleva o lo arrastra ese personaje, siempre a la misma distancia (el carrito, 28/12)
            who, dx, dy = it["con"]
            q = self.mcur["esc"].track(who, tt)
            it["_rueda"] = q[4]
            return 0.0, 0.35 * float(q[2]) * math.sin(q[4] * 5.0), 0.0, (q[0] + dx, q[1] + dy)
        if not (it.get("brinca") or it.get("desliza")):
            return salto, incl, apl, (fx, fy)
        evs = self._evs_de(self._si)
        for k, a in it.get("desliza", []):
            if k < len(evs):
                q = min(1.0, max(0.0, (tt - evs[k]["t"]) / max(0.8, evs[k]["dur"])))
                q = q * q * (3 - 2 * q)
                fx, fy = fx + (a[0] - fx) * q, fy + (a[1] - fy) * q
        for k, n in it.get("brinca", []):
            if k >= len(evs):
                continue
            d = min(0.42, max(0.3, evs[k]["dur"] / n))
            x = (tt - evs[k]["t"]) / d
            if 0 <= x < n:
                f, lado = x % 1.0, 1 if int(x) % 2 == 0 else -1
                salto = math.sin(math.pi * f) ** 0.8
                incl = 5.0 * lado * math.sin(math.pi * f)
                apl = 0.07 * (max(0.0, 1 - f / 0.18) + max(0.0, (f - 0.82) / 0.18)) - 0.03 * salto
                if x < 0.18:
                    apl *= x / 0.18
            elif 0 <= x - n < 0.5:
                apl = 0.07 * (1 - (x - n) / 0.5)
        return salto, incl, apl, (fx, fy)

    def _sostiene(self, who):
        """De qué lados de la pantalla («der», «izq») tiene algo agarrado con la mano en este cuadro."""
        out, self._alza = set(), 46  # _alza: cuánto levanta el brazo (agarra=grados)
        for it in getattr(self, "_stage_items", []):
            if it.get("who") == who and it["mode"] == "on":
                self._alza = it.get("agarra") or self._alza
                dx, dy = it["at"]
                if it.get("agarra") or it.get("mano", abs(dx) >= 0.3 and 0.2 <= dy <= 0.8):
                    out.add("der" if dx > 0 else "izq")
        if self._vivo_peg.get(who):
            out.add("der")
        return out

    PEGADOS = ("on", "front")  # (lo que vuela alrededor va al final: tiene que conocer todas las caras)

    def _detras_cola(self, frame, who, tt, caja, zc):
        """Invitado que lleva algo agarrado con la cola (cola=True): se dibuja antes que el cuerpo cuando queda detrás."""
        if not any(it.get("cola") and it.get("who") == who for it in getattr(self, "_stage_items", [])):
            return False
        self.box[who], self.zd[who] = caja, zc
        self._pegados(frame, who, tt, "antes")
        return True

    def _pegados(self, frame, who, tt, fase):
        """Objetos pegados a un personaje, dibujados junto con él (no en una capa final): así el que está delante
        los tapa y no atraviesan a nadie. fase «antes» = los que sostiene por detrás; «despues» = el resto."""
        its = [it for it in getattr(self, "_stage_items", []) if it.get("who") == who and it["mode"] in self.PEGADOS]
        if its:
            self.stage_front(frame, its, tt, fase=fase)
            self._hechos.update(id(it) for it in its if fase != "antes")
        if fase != "antes":  # objetos vivos que lleva en la mano (vivos.py)
            for fn in self._vivo_peg.get(who, []):
                fn(frame)

    def _pt_vuela(self, p):
        """Punto del camino de «vuela» en fracciones de la pantalla: (x, y); dict(who=...) = la cabeza de un
        personaje; dict(obj=(x, y, alto)) = arriba de un objeto del piso del mundo 3D (sigue a la vista activa)."""
        W, H = self.W, self.H
        if not isinstance(p, dict):
            return p
        if "who" in p:
            hx, hy = self.heads.get(p["who"], (W / 2, H / 2))
            return (hx / W + p.get("dx", 0.0), hy / H + p.get("dy", 0.0))
        if self.mcur is not None:
            V, ox = self.mcur["V"], self.mcur["ox"]
            fx, fy, alto = p["obj"]
            u, v, z = V.project((fx, fy, V.piso + self.mcur["esc"].terreno(fx, fy)), W, H, ox)
            if z > 0.6:
                return (u / W + p.get("dx", 0.0), (v - alto * V.ppu(z, W, H) * 0.92) / H + p.get("dy", -0.03))
        return p.get("si_no", (0.5, 0.4))

    def _soga_entre(self, layer, it, tt, by):
        """Soga de verdad entre dos personajes (2/1/2027): ON("soga39_larga", A, …, at=(mano de A), une=(B, (x, y))). Sigue a los dos
        cuadro a cuadro, cuelga un poco floja y se tensa a tirones si A está jalando."""
        a, (b, atb) = it["who"], it["une"]
        if a not in self.box or b not in self.box:
            return
        pa, pb = [(q[0] + d[0] * q[2], q[1] + d[1] * q[3]) for q, d in ((self.box[a], it["at"]), (self.box[b], atb))]
        if pa[0] > pb[0]:
            pa, pb = pb, pa
        L = int(pb[0] - pa[0])
        if L < 12:
            return
        g = max(5, int(it.get("grueso", 0.055) * self.box[a][3]))
        tira = self._acc_activa(a, "jalar", tt)
        floja = (0.030 if tira else 0.13) * L * (1 + 0.5 * math.sin(tt * 2.1)) + (0.012 * L * math.sin(tt * 38) if tira else 0)
        k = ("soga", g)
        tx = _GST.get(k)
        if tx is None:  # la trenza del modelo 3D, sin los nudos de las puntas
            im = Image.open(os.path.join(OBJ3D_DIR, "soga39_larga.png")).convert("RGBA")
            im = im.crop(im.getbbox())
            im = im.crop((int(im.width * 0.06), 0, int(im.width * 0.94), im.height))
            A_ = np.asarray(im, np.float32)
            alto = int(np.median((A_[..., 3] > 90).sum(0)))  # enderezada: cada columna desde su borde de arriba
            col = np.stack([A_[int(np.argmax(A_[:, c, 3] > 90)):, c][:alto] if (A_[:, c, 3] > 90).any() else np.zeros((alto, 4), np.float32) for c in range(A_.shape[1])
                            if A_.shape[0] - int(np.argmax(A_[:, c, 3] > 90)) >= alto], 1)
            tx = _GST[k] = np.asarray(Image.fromarray(col.clip(0, 255).astype(np.uint8), "RGBA").resize((max(8, int(col.shape[1] * g / alto)), g), Image.LANCZOS), np.float32)
        xs = np.arange(L + 1) / L
        yc = pa[1] + (pb[1] - pa[1]) * xs + floja * 4 * xs * (1 - xs)
        esp = np.sqrt(1 + (np.gradient(yc)) ** 2)  # más inclinada, más alta la columna
        u = (np.cumsum(esp)).astype(int) % tx.shape[1]
        y0, y1 = int(yc.min() - g * 2), int(yc.max() + g * 2)
        v = ((np.arange(y0, y1)[:, None] - yc[None]) / (esp[None] * g) + 0.5) * g  # fila de la textura
        al = np.clip(np.minimum(v, g - v) * 1.0, 0, 1)
        fila = np.clip(v, 0, g - 1).astype(int)
        out = tx[fila, u[None].repeat(len(fila), 0)].copy()
        out[..., 3] = 255 * al
        im = self._luz(Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA"), (self.segs[self._si] or {}).get("theme"))
        zw = self.zd.get(a) if self.mcur is not None else None
        self._put(layer, im, (int(pa[0]), y0), zw, eps=0.6)

    def _acc_activa(self, who, que, tt):
        return any(e["que"] == que for e in self.acc_estados(who, tt))

    def stage_front(self, layer, items, tt, fase=None):
        """Lo que va delante o encima de los personajes: cama, bañera, cosas pegadas, moscas, burbujas.
        fase: None = todo; «antes» = solo los objetos «on» que van detrás del cuerpo; «despues» = los demás."""
        W, H = self.W, self.H
        by = self._base_y()
        for it in items:
            m = it["mode"]
            who = it.get("who")
            if who is not None and who not in self.box:
                continue
            if fase == "antes" and m != "on":
                continue
            zw = self.zd.get(who) if self.mcur is not None else None  # profundidad del personaje (mundo 3D)
            if m == "front":
                px, top, ww, hh = self.box[who]
                byw = self.foot.get(who, by) if self.mcur is not None else by
                if has_prop(it):
                    e = prop_img(it["sp"], w=int(it.get("w", 1.5) * ww))
                    shd = soft_shadow(int(e.width * 0.5), 0.5)
                    if zw is not None:
                        self._put(layer, shd, (int(px - shd.width / 2), int(byw - shd.height / 2)), zw)
                        self._put(layer, e, (int(px - e.width / 2), int(byw + 0.01 * hh - e.height)), zw)
                    else:
                        layer.alpha_composite(shd, (int(px - shd.width / 2), int(by - shd.height / 2)))
                        layer.alpha_composite(e, (int(px - e.width / 2), int(by + 0.01 * H - e.height)))
                else:
                    e = emoji(it["em"], int(it.get("size", 0.6) * hh * 1.45))
                    if zw is not None:
                        self._put(layer, e, (int(px - e.width / 2), int(byw - e.height * 0.86)), zw)
                    else:
                        layer.alpha_composite(e, (int(px - e.width / 2), int(by - e.height * 0.86)))
            elif m == "on" and it.get("une"):
                self._soga_entre(layer, it, tt, by)
            elif m == "on":
                px, top, ww, hh = self.box[who]
                if has_prop(it):
                    e = prop_img(prop_lado(it["sp"], self._yaw_obj.get(who, 0)), w=max(16, int(it.get("w", 0.4) * ww)))
                else:  # sin modelo 3D todavía: el emoji de respaldo, del ancho pedido
                    e = emoji(it["em"], max(24, int(it["size"] * hh) if it.get("size") else int(it.get("w", 0.4) * ww)))
                ap_k, ap_ch = self._aparicion(it, tt) if self.mcur is not None else (1.0, None)
                if ap_k != 1.0:
                    e = e.resize((max(3, int(e.width * ap_k)), max(3, int(e.height * ap_k))), Image.LANCZOS)
                dx, dy = it["at"]
                if who in SIN_MANOS and tuple(it["at"]) == (0.45, 0.55) and it.get("mano") is None:
                    # Toto, Lula y Zumbi no tienen manos: lo que «tienen» va pegado a su costado, más abajo y POR
                    # DELANTE (antes quedaba detrás, como pegado a la espalda); y no más grande que medio cuerpo
                    dx, dy = SIN_MANOS[who]
                    if e.width > 0.5 * ww:
                        e = e.resize((int(0.5 * ww), max(1, int(e.height * 0.5 * ww / e.width))), Image.LANCZOS)
                rot = it.get("rot", 0)
                if it.get("adelante"):  # siempre del lado hacia el que mira (el helado de Rorro, día 32); de fábrica, la izquierda
                    ya_ = self._yaw_obj.get(who, 0)
                    dx = abs(dx) * (1 if ya_ > 5 else -1)
                atras_ = None
                if it.get("cola"):  # agarrado con la cola: da la vuelta alrededor del cuerpo cuando gira (día 32)
                    gi_ = self._girando(who, tt)
                    an_ = math.radians(360 * AC.suave(gi_) if gi_ is not None else self._yaw_obj.get(who, 0) or it.get("lado", 60))
                    dx, atras_ = -abs(dx) * math.sin(an_), math.cos(an_) > 0
                if it.get("lomo"):  # sobre el caparazón de Abu: siempre del lado contrario a la cabeza
                    dx = abs(dx) * (-1 if self._flip.get(who) else 1)
                if it.get("piel"):  # pegado a la piel (las curitas, 2/1): acompaña el giro del cuerpo, se angosta de costado y se tapa atrás
                    gi_ = self._girando(who, tt)
                    an_ = math.radians((360 * AC.suave(gi_) if gi_ is not None else self._yaw_obj.get(who, 0)) + it.get("lado", 0))
                    if math.cos(an_) < -0.30:
                        continue
                    dx = dx * math.cos(an_) + it.get("radio", 0.34) * math.sin(an_)
                    e = e.resize((max(6, int(e.width * max(0.42, math.cos(an_)))), e.height), Image.LANCZOS)
                if FACING.get(who) and who == "ABU" and not it.get("fijo"):
                    # lo que lleva Abu va ADELANTE, del lado de la cabeza (antes quedaba en la cola): de fábrica
                    # mira a la izquierda; espejada (_flip), a la derecha
                    frente = 1 if self._flip.get(who) else -1
                    if dx * frente < 0:
                        dx, rot = -dx, -rot
                if it.get("espejo"):  # mirando al otro lado (el soplido de Abu hacia la izquierda, donde tiene la cabeza)
                    e = e.transpose(Image.FLIP_LEFT_RIGHT)
                # un objeto en la mano no atraviesa a otro personaje: si del lado pedido se mete en otro cuerpo,
                # pasa a la otra mano (espejado)
                ew0 = e.width
                for o, ob in getattr(self, "_cajas", {}).items():
                    if o == who or abs(dx) < 0.15 or it.get("adelante") or it.get("piel") or it.get("lomo"):
                        continue
                    ox_ = px + dx * ww
                    if ob[0] < ox_ + ew0 / 2 and ox_ - ew0 / 2 < ob[2] and ob[1] < top + dy * hh < ob[3]:
                        ox2 = px - dx * ww
                        if not (ob[0] < ox2 + ew0 / 2 and ox2 - ew0 / 2 < ob[2]):
                            dx, rot = -dx, -rot
                            e = e.transpose(Image.FLIP_LEFT_RIGHT)
                        break
                if rot:
                    e = e.rotate(rot + 3 * math.sin(tt * 3), resample=Image.BICUBIC, expand=True)
                y = top + dy * hh - (e.height if it.get("anchor") == "bottom" else e.height / 2)
                if it.get("tambalea"):  # torre que se bambolea alrededor de su base (sin rebote mecánico: dos ritmos que no coinciden)
                    an = it["tambalea"] * (0.65 * math.sin(tt * 3.7) + 0.35 * math.sin(tt * 6.1 + 1.0)) + it.get("inclina", 0) * (1 if dx < 0 else -1)
                    h0, ar = e.height, math.radians(an)
                    e = e.rotate(an, resample=Image.BICUBIC, expand=True)
                    y = top + dy * hh - (e.height / 2 + h0 / 2 * math.cos(ar))
                    dx -= h0 / 2 * math.sin(ar) / max(1, ww)
                mano = self.manos.get(who, {}).get("der" if dx > 0 else "izq")
                if mano is not None and it.get("mano", abs(dx) >= 0.3 and 0.2 <= dy <= 0.8):
                    # lo sostiene con la mano (cepillo, botella): centrado en la mano, no flotando al costado
                    dx = (mano[0] - px) / max(1, ww)
                    y = mano[1] - e.height * 0.5
                # un objeto largo (un mástil, un palo) que cruza el cuerpo va DETRÁS (lo sostiene del otro lado):
                # automático, o a mano con detras=True / detras=False
                x0e, x1e = px + dx * ww - e.width / 2, px + dx * ww + e.width / 2
                bx0, bx1 = px - 0.35 * ww, px + 0.35 * ww
                ov = max(0.0, min(x1e, bx1) - max(x0e, bx0)) * max(0.0, min(y + e.height, top + hh) - max(y, top + 0.1 * hh))
                detras = it.get("detras") if atras_ is None else atras_
                if detras is None:
                    # solo lo LARGO (un palo, un mástil) va detrás del cuerpo; lo redondo o compacto (una pelota, un
                    # osito) va delante: detrás parecía pegado a la espalda
                    largo = e.height > 1.8 * e.width
                    detras = largo and e.height > 0.45 * hh and ov > 0.2 * e.width * e.height
                if os.environ.get("MOTOR_DBG"):
                    print("on", who, it.get("sp"), "h", e.height, "hh", hh, "ov", round(ov / max(1, e.width * e.height), 2), detras)
                if fase == "antes" and not detras or fase == "despues" and detras:
                    continue
                if zw is not None:  # pegado al personaje: lo tapa lo mismo que lo tapa a él
                    self._put(layer, e, (int(px + dx * ww - e.width / 2), max(0, int(y))), zw)
                else:
                    layer.alpha_composite(e, (int(px + dx * ww - e.width / 2), max(0, int(y))))
                if ap_ch is not None:
                    r_ = 0.55 * max(e.width, e.height) / max(0.3, ap_k)
                    self._chispitas(layer, px + dx * ww, max(0, y) + e.height / 2, r_, ap_ch, zw if zw is None else zw - 0.05)
            elif m in ("herramienta", "particulas"):  # trabajos con las manos (trabajos.py)
                if fase == "antes":
                    continue
                spec, obj = it["_trab"], it["_obj"]
                evs = self._evs_de(getattr(self, "_si", -1))
                w_ = TJ.ventana(spec, evs)
                b_ = self._obj_box(obj, TJ.estado_obj(spec, evs, tt)[0])
                if w_ is None or b_ is None:
                    continue
                ta, tb = w_
                u_, top_, ow_, oh_, zo_ = b_
                if m == "herramienta":
                    if not (ta <= tt <= tb + 0.25):
                        continue
                    prog = min(1.0, max(0.0, (tt - ta) / max(0.3, tb - ta)))
                    x_, y_, rot_ = TJ.punto_herramienta(spec["que"], (u_, top_, ow_, oh_), tt - ta, prog)
                    fw = dict(rodillo=0.95, mezclar=0.45, cortar=0.5, recortar=0.45, pintar=0.45, escribir=0.4,
                              pegar=0.35, brillantina=0.35).get(spec["que"], 0.4)
                    e = prop_img(it["sp"], w=max(12, int(fw * max(ow_, 0.6 * oh_))))
                    if spec["que"] == "mezclar":  # la cuchara está metida en la olla: se ve el mango y el resto queda
                        hq = max(20, int(1.15 * oh_))  # adentro (antes era gigante y pasaba por delante de la olla)
                        e = e.resize((max(6, int(e.width * hq / e.height)), hq), Image.LANCZOS)
                        cnv = Image.new("RGBA", (e.width, 2 * e.height), (0, 0, 0, 0))
                        cnv.alpha_composite(e.crop((0, 0, e.width, int(0.72 * e.height))), (0, int(0.28 * e.height)))
                        e = cnv  # el centro del lienzo = donde el mango entra en la sopa: gira desde ahí
                        rot_ = 0.8 * rot_
                        y_ = top_ + (0.36 if it["_obj"].get("etapas_vapor", True) else 0.12) * oh_
                    if rot_:
                        e = e.rotate(rot_, resample=Image.BICUBIC, expand=True)
                    xy_ = (int(x_ - e.width / 2), int(y_ - e.height / 2))
                    if zo_ is not None:
                        self._put(layer, e, xy_, float(zo_) - 0.08)
                    else:
                        layer.alpha_composite(e, (max(0, xy_[0]), max(0, xy_[1])))
                else:
                    f_ = TJ.RITMO[spec["que"]][0]
                    t0s = [ta + (n_ + 0.4) / f_ for n_ in range(int((tb - ta) * f_) + 1) if ta + (n_ + 0.4) / f_ <= tb]
                    if spec["que"] in ("pintar", "pegar", "brillantina") and ta <= tt <= tb + 1.5:
                        prog = min(1.0, max(0.0, (tt - ta) / max(0.3, tb - ta)))
                        ox_, oy_, _ = TJ.punto_herramienta(spec["que"], (u_, top_, ow_, oh_), min(tt, tb) - ta, prog)
                        org = (ox_, oy_ + 0.1 * oh_)
                    else:
                        org = (u_, top_ + 0.3 * oh_)
                    if it.get("desde"):  # las gotas caen desde más arriba (la lluvia de colores de Lula)
                        org = (org[0], org[1] - it["desde"] * oh_)
                    pl_ = Image.new("RGBA", layer.size, (0, 0, 0, 0))
                    TJ.Particulas.dibujar(pl_, it["tipo"], org, oh_, t0s, tt, color=it.get("color"),
                                          seed=zlib.crc32(str(spec["frm"]).encode() + it["tipo"].encode()))
                    bb_ = pl_.getbbox()
                    if bb_:
                        crop_ = pl_.crop(bb_)
                        if zo_ is not None:
                            self._put(layer, crop_, (bb_[0], bb_[1]), float(zo_) - 0.1)
                        else:
                            layer.alpha_composite(crop_, (bb_[0], bb_[1]))
            elif m == "vuela":  # objeto que cruza la pantalla por un camino (la figurita que se lleva el viento)
                if fase == "antes":
                    continue
                evs = [e for e in self.events if e["seg"] == getattr(self, "_si", -1)]
                a0 = it.get("frm", 0)
                b0 = a0 + it.get("frases", 1) - 1
                if a0 >= len(evs):
                    continue
                t0 = evs[a0]["t"] + it.get("demora", 0.0)
                t1 = evs[b0 + 1]["t"] if b0 + 1 < len(evs) else evs[-1]["t"] + len(evs[-1]["a"]) / SR
                if it.get("t0") is not None:  # tiempos absolutos (shorts de canciones: el trineo baja en la intro)
                    t0, t1 = float(it["t0"]), float(it.get("t1", t1))
                if it.get("t_fin") is not None and tt > float(it["t_fin"]):
                    continue
                u = min(1.0, max(0.0, (tt - t0) / max(0.4, t1 - t0)))
                pts = [self._pt_vuela(p_) for p_ in it["pts"]]
                q = u * (len(pts) - 1)
                k = min(int(q), len(pts) - 2)
                f = q - k
                f = f * f * (3 - 2 * f)
                x = (pts[k][0] + (pts[k + 1][0] - pts[k][0]) * f) * W
                y = (pts[k][1] + (pts[k + 1][1] - pts[k][1]) * f) * H
                mov = 1.0 if u < 1.0 else (0.0 if it.get("quieta") else 0.25)  # al llegar: temblor suave (o quieta)
                if it.get("rueda"):  # va por el piso (la bola de nieve que empujan): sin vaivén, con sombra y creciendo
                    f_ = u * u * (3 - 2 * u)
                    c0, c1 = it.get("crece", (1.0, 1.0))
                    e = prop_img(it["sp"], h=max(16, int(it.get("size", 0.12) * H * (c0 + (c1 - c0) * f_))))
                    x = (pts[0][0] + (pts[-1][0] - pts[0][0]) * f_) * W
                    yp = (pts[0][1] + (pts[-1][1] - pts[0][1]) * f_) * H  # el punto es donde apoya en el piso
                    sh = Image.new("RGBA", (int(e.width * 1.3), max(6, int(e.width * 0.3))), (0, 0, 0, 0))
                    ImageDraw.Draw(sh).ellipse([sh.width * 0.12, sh.height * 0.2, sh.width * 0.88, sh.height * 0.8],
                                               fill=(40, 60, 110, 110))
                    sh = sh.filter(_IF.GaussianBlur(max(1.0, sh.height * 0.12)))
                    layer.alpha_composite(sh, (max(0, int(x - sh.width / 2)), max(0, int(yp - sh.height * 0.55))))
                    layer.alpha_composite(e, (max(0, int(x - e.width / 2)), max(0, int(yp - e.height * 0.96))))
                    continue
                x += mov * 0.012 * W * math.sin(tt * 6.3)
                y += mov * 0.018 * H * math.sin(tt * 4.7)
                e = prop_img(prop_lado(it["sp"], self._rumbo_vuela(it, min(1.0, u), tt)),
                             h=max(16, int(it.get("size", 0.12) * H)))
                e = e.rotate(mov * 22 * math.sin(tt * 3.9), Image.BICUBIC, expand=True)
                layer.alpha_composite(e, (int(x - e.width / 2), max(0, int(y - e.height / 2))))
            elif m == "rafaga":  # el viento de un estornudo: rayas curvas y gotitas que salen de la cara de who
                evs = [e for e in self.events if e["seg"] == getattr(self, "_si", -1)]
                k0 = min(it.get("frm", 0), len(evs) - 1)
                hd = self.heads.get(who)
                if fase == "antes" or k0 < 0 or not hd:
                    continue
                ws = (evs[k0].get("words") or evs[k0].get("pals")) if it.get("palabra") is not None else None  # en canciones: con esa palabra
                s = tt - (ws[min(it["palabra"], len(ws) - 1)][0] if ws else evs[k0]["t"] + 0.25)
                dur = (0.55 if ws else 0.7) if it.get("chico") else 1.1
                if s < 0 or s > dur:
                    continue
                k_, lado = s / dur, it.get("lado", 1)
                R0 = self.box[who][3] * (0.7 if it.get("chico") else 2.0)
                if ws:  # un soplido: sale de la boca (de costado) y llega hasta el amigo
                    fx_, fy_ = {"TOTO": (0.50, 0.20), "PIPO": (0.17, 0.09)}.get(who, (0.25, 0.10))
                    hd = (hd[0] + lado * fx_ * self.box[who][3], hd[1] + fy_ * self.box[who][3])
                    R0 *= 0.8
                lay = Image.new("RGBA", (W // 2, H // 2), (0, 0, 0, 0))
                d = ImageDraw.Draw(lay)
                rnd = np.random.RandomState(5)
                al = int(235 * math.sin(math.pi * min(1.0, k_ * 1.15 + 0.12)))
                for j in range(5 if it.get("chico") else 11):
                    a0 = rnd.uniform(-0.55, 0.55) * (0.6 if ws else 1.0)
                    r1 = R0 * (0.25 + 1.0 * (1 - (1 - k_) ** 2) * rnd.uniform(0.75, 1.1))
                    r0 = max((0.03 if ws else 0.18) * self.box[who][3], r1 - R0 * 0.38)
                    pts = []
                    for q in range(28):
                        r_ = r0 + (r1 - r0) * q / 27
                        w_ = 0.02 * R0 * math.sin(q * 0.35 + j - s * 9)
                        pts.append(((hd[0] + lado * r_ * math.cos(a0)) / 2, (hd[1] + r_ * math.sin(a0) * 0.8 + w_) / 2))
                    d.line(pts, fill=(255, 255, 255, max(0, al)), width=max(3, int(0.0045 * H)), joint="curve")
                    if not it.get("chico"):
                        x_, y_ = pts[-1]
                        g = 0.006 * H
                        d.ellipse([x_ - g, y_ - g, x_ + g, y_ + g], fill=(190, 230, 255, max(0, al)))
                layer.alpha_composite(lay.resize((W // 2 * 2, H // 2 * 2), Image.BILINEAR), (0, 0))
            elif m == "rompe":  # algo que se rompe: nube de polvo que tapa el cambio + pedacitos que salen volando
                if fase == "antes":
                    continue
                evs = [e for e in self.events if e["seg"] == getattr(self, "_si", -1)]
                k0 = min(it.get("frm", 0), len(evs) - 1)
                if k0 < 0:
                    continue
                at = it.get("at", 0.0)
                t0 = evs[k0]["t"] + (len(evs[k0]["a"]) / SR if at == "fin" else float(at if at != "inicio" else 0.0))
                if it.get("t") is not None:  # tiempo absoluto
                    t0 = float(it["t"])
                s = tt - t0
                dur = it.get("dur", 1.0)
                if s < 0 or s > dur:
                    continue
                ox_, oy_, alto_ = it["obj"]
                cx, cy = self._pt_vuela(dict(obj=(ox_, oy_, alto_ * 0.45), dy=0.0))
                fx0, fy0 = self._pt_vuela(dict(obj=(ox_, oy_, 0.0), dy=0.0))
                fx1, fy1 = self._pt_vuela(dict(obj=(ox_, oy_, alto_), dy=0.0))
                ext = float(max(0.04, abs(float(fy0) - float(fy1)))) * H  # alto del objeto en píxeles
                cx, cy = float(cx) * W, float(cy) * H
                fy0 = float(fy0)
                rnd = np.random.RandomState(it.get("seed", 7))
                d = ImageDraw.Draw(layer, "RGBA")
                # líneas de impacto (los primeros 0,15 s)
                if s < 0.15:
                    a_ = int(230 * (1 - s / 0.15))
                    for j in range(10):
                        ang = j * 2 * math.pi / 10 + 0.3
                        r0, r1 = ext * (0.30 + 0.25 * s / 0.15), ext * (0.55 + 0.30 * s / 0.15)
                        d.line([cx + r0 * math.cos(ang), cy + r0 * math.sin(ang),
                                cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)],
                               fill=(255, 250, 220, a_), width=max(3, int(0.006 * H)))
                # nube de polvo: crece rápido, tapa el objeto entero hasta ~0,45 s y se desvanece
                from PIL import ImageFilter
                g_ = min(1.0, s / 0.10)
                fade = 1.0 if s < 0.45 else max(0.0, 1 - (s - 0.45) / (dur - 0.45))
                ax, ay = 0.42 * ext, 0.62 * ext  # semiejes: el objeto entero (con lo que tenga arriba), no más
                x0, y0 = int(cx - 1.5 * ax), int(cy - 1.5 * ay)
                mw, mh = int(3 * ax), int(3 * ay)
                if mw > 4 and mh > 4:
                    mk = Image.new("L", (mw, mh), 0)
                    dm = ImageDraw.Draw(mk)
                    cxl, cyl = cx - x0, cy - y0
                    k_ = (0.85 + 0.15 * g_) * (1 + 0.12 * s)
                    pf = [(0.0, 0.0, 0.62)] + [(math.cos(j * 2 * math.pi / 9 + 0.4) * 0.62,
                                                 math.sin(j * 2 * math.pi / 9 + 0.4) * 0.70, 0.40 + 0.06 * (j % 3))
                                                for j in range(9)]
                    for (qx, qy, qr) in pf:
                        px_, py_ = cxl + qx * ax * k_, cyl + qy * ay * k_ - 0.08 * ay * s
                        rr = qr * ax * k_ * (1 + 0.08 * math.sin(tt * 9 + qx * 5))
                        dm.ellipse([px_ - rr, py_ - rr, px_ + rr, py_ + rr], fill=255)
                    mk = mk.filter(ImageFilter.GaussianBlur(max(1.5, ext * 0.012)))
                    sh = Image.new("L", mk.size, 0)  # sombra suave abajo: le da volumen a la nube
                    sh.paste(mk, (0, int(0.10 * ay)))
                    base_ = Image.new("RGBA", mk.size, (214, 200, 176, 0))
                    base_.putalpha(sh.point(lambda v_: int(v_ * 0.9 * fade)))
                    top_ = Image.new("RGBA", mk.size, (252, 247, 234, 0))
                    top_.putalpha(mk.point(lambda v_: int(v_ * fade)))
                    base_.alpha_composite(top_)
                    layer.alpha_composite(base_, (max(0, x0), max(0, y0)), (max(0, -x0), max(0, -y0)))
                # pedacitos (encima de la nube): tiro parabólico hacia afuera, girando
                n = it.get("n", 7)
                for j in range(n):
                    ang = math.pi * (1.05 + 0.9 * j / max(1, n - 1)) + rnd.uniform(-0.2, 0.2)  # hacia arriba y a los lados
                    v0 = ext * rnd.uniform(2.4, 3.4)
                    x = cx + v0 * math.cos(ang) * s
                    y = cy + v0 * math.sin(ang) * s + 0.5 * (ext * 11.0) * s * s
                    if y > fy0 * H + 0.02 * H or s > 0.6:  # tocó el piso (o ya se fue)
                        continue
                    e = prop_img(it.get("sp", "shard"), h=max(12, int(ext * rnd.uniform(0.09, 0.14))))
                    e = e.rotate(rnd.uniform(-1, 1) * 720 * s, Image.BICUBIC, expand=True)
                    layer.alpha_composite(e, (int(x - e.width / 2), max(0, int(y - e.height / 2))))
            elif m == "orbit":
                if fase == "antes":
                    continue
                hx, hy = self.heads.get(who, (self.box[who][0], self.box[who][1]))
                ww = self.box[who][2]
                n = it.get("n", 3)
                for k in range(n):
                    a = tt * 2.6 + k * 2 * math.pi / n
                    r = 0.75 * ww
                    e = prop_img(it["sp"], h=max(16, int(it["size"] * H))) if has_prop(it) else emoji(it["em"], max(20, int(it["size"] * H)))
                    x = hx + r * math.cos(a)
                    y = hy - 0.16 * H + 0.25 * r * math.sin(a) + 6 * math.sin(tt * 9 + k)  # por arriba de la cabeza
                    if zw is not None:
                        y = hy - 0.35 * self.box[who][3] + 0.25 * r * math.sin(a) + 6 * math.sin(tt * 9 + k)
                    f = self._tapa_cara((x - e.width / 2, y - e.height / 2, x + e.width / 2, y + e.height / 2))
                    if f is not None:  # nunca delante de una cara: pasa por arriba de ella
                        y = min(y, f[1] - e.height / 2)
                    if zw is not None:
                        self._put(layer, e, (int(x - e.width / 2), max(0, int(y - e.height / 2))), zw)
                    else:
                        layer.alpha_composite(e, (int(x - e.width / 2), max(0, int(y - e.height / 2))))
            elif m == "rise":
                n = it.get("n", 8)
                for k in range(n):
                    ph = (tt * 0.13 + k * 0.618) % 1.0
                    x = W * ((k * 0.381) % 1.0) + 40 * math.sin(tt * 1.3 + k)
                    y = by - ph * H * 0.95
                    sz = int((0.06 + 0.05 * ((k * 7) % 5) / 5) * H)
                    e = prop_img(it["sp"], h=sz) if has_prop(it) else emoji(it["em"], sz)
                    x = self._esquivar_caras(x, y, e.width / 2, e.height / 2)
                    if 0 < y < H:
                        layer.alpha_composite(e, (int(x - e.width / 2), int(y - e.height / 2)))
            elif m == "rain":  # gotas que caen en diagonal
                d = ImageDraw.Draw(layer, "RGBA")
                n = it.get("n", 60)
                if it.get("confeti"):  # papelitos de colores que caen girando, una sola vez (día 27)
                    evs = self._evs_de(getattr(self, "_si", -1))
                    t0 = evs[it.get("frm", 0)]["t"] if it.get("frm", 0) < len(evs) else 0.0
                    for k in range(n):
                        s_ = tt - t0 - 0.9 * ((k * 0.377) % 1.0)
                        y = -0.05 * H + (0.24 + 0.05 * (k % 3)) * H * s_
                        if s_ < 0 or y > 1.05 * H:
                            continue
                        x = W * ((k * 0.618) % 1.0) + 0.02 * W * math.sin(2.2 * s_ + k)
                        a_, l_, g_ = 1.7 * s_ + k, 0.012 * H, 0.0075 * H * abs(math.cos(3.1 * s_ + 0.7 * k)) + 0.0015 * H
                        ca, sa = math.cos(a_), math.sin(a_)
                        d.polygon([(x + u_ * l_ * ca - v_ * g_ * sa, y + u_ * l_ * sa + v_ * g_ * ca)
                                   for u_, v_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))],
                                  fill=[(255, 80, 120), (255, 205, 40), (70, 200, 255), (110, 220, 110), (180, 110, 255)][k % 5] + (255,))
                    continue
                if it.get("sabores"):  # llueven bochitas de helado de colores (día 32)
                    evs = self._evs_de(getattr(self, "_si", -1))
                    t0 = evs[it.get("frm", 0)]["t"] if it.get("frm", 0) < len(evs) else 0.0
                    for k in range(n):
                        s_ = tt - t0 - 2.2 * ((k * 0.377) % 1.0)
                        if s_ < 0:
                            continue
                        y = -0.06 * H + ((0.42 + 0.05 * (k % 3)) * H * s_) % (1.12 * H)
                        e = prop_img("bola36_" + ("rosa", "verde", "azul", "amarilla", "choco")[k % 5], h=int((0.035 + 0.008 * (k % 3)) * H))
                        layer.alpha_composite(e, (int(W * ((k * 0.618) % 1.0) - e.width / 2), max(0, int(y))))
                    continue
                if it.get("who") in self.box:  # llueve solo sobre un personaje (el paraguas que llueve por dentro)
                    px, top, ww, hh = self.box[it["who"]]
                    y0, alto_ = top - it.get("sube", 0.35) * hh, (1.0 + it.get("sube", 0.35)) * hh
                    for k in range(n):
                        v_ = 1.5 + 0.3 * (k % 3)
                        u_ = (((k * 0.377) % 1.0) + tt * v_) % 1.0
                        x = px + it.get("ancho", 1.1) * ww * (((k * 0.618) % 1.0) - 0.5)
                        y = y0 + u_ * alto_
                        LLUVIA.poner(layer, x, y, 0.085 * hh * (0.85 + 0.15 * (k % 3)), it.get("col", (120, 195, 255)), min(1.0, u_ / 0.08, (1 - u_) / 0.15))
                    continue
                for k in range(n):
                    x = (W * ((k * 0.618) % 1.0) + tt * 0.05 * W) % (W + 40) - 20
                    y = (H * ((k * 0.377) % 1.0) + tt * 0.9 * H * (1 + (k % 3) * 0.2)) % H
                    LLUVIA.poner(layer, x, y, (0.030 + 0.006 * (k % 3)) * H, (140, 200, 255), 0.9)
            elif m == "sparkle":
                hd = self.heads.get(who)
                if hd:
                    cyc = int(tt / 1.2)
                    self.sparkles(layer, hd, tt - cyc * 1.2, cyc * 7.31 + 1)

    def _esquivar_caras(self, x, y, rx, ry):
        """Las burbujas que suben se desvían de costado al pasar por una cara (suave: el desvío crece al acercarse
        a la franja de la cara y se va al dejarla atrás)."""
        for w in list(self.box):
            f0, f1, f2, f3 = self.cara(w)
            m = 1.2 * ry
            if not (f1 - ry - m < y < f3 + ry + m):
                continue
            dy = max(0.0, f1 - ry - y, y - (f3 + ry))
            k = 1.0 - min(1.0, dy / m)
            k = k * k * (3 - 2 * k)
            cxf = (f0 + f2) / 2
            if x < cxf:
                need = min(0.0, (f0 - rx) - x)
            else:
                need = max(0.0, (f2 + rx) - x)
            x += need * k
        return x

    def sparkles(self, layer, head, since, seed):
        if since < 0 or since > 1.2:
            return
        d = ImageDraw.Draw(layer, "RGBA")
        rng = np.random.default_rng(int(seed * 1000) % 100000)
        hx, hy = head
        cols = [(255, 214, 60), (255, 90, 150), (90, 200, 255), (140, 230, 90), (190, 120, 255)]
        k = since / 1.2
        for j in range(14):
            ang = rng.uniform(0, 2 * math.pi)
            ang = math.pi + ang / 2  # solo arriba y a los costados de la cabeza, nunca sobre la cara
            dist = (0.16 + 0.10 * rng.random()) * self.H * (0.6 + 0.6 * k)
            x = hx + math.cos(ang) * dist
            y = hy - 0.10 * self.H + math.sin(ang) * dist * 0.6
            r = (0.012 * self.H) * (1 - k) * (0.6 + rng.random())
            if r < 1:
                continue
            if self._tapa_cara((x - 2 * r, y - 2 * r, x + 2 * r, y + 2 * r)) is not None:
                continue  # las chispas nunca tapan una cara
            c = cols[j % len(cols)] + (int(255 * (1 - k)),)
            d.polygon([(x, y - r * 2), (x + r * 0.6, y - r * 0.6), (x + r * 2, y), (x + r * 0.6, y + r * 0.6),
                       (x, y + r * 2), (x - r * 0.6, y + r * 0.6), (x - r * 2, y), (x - r * 0.6, y - r * 0.6)], fill=c)

    def props_now(self, sg, si, tt):
        lp = sg.get("line_props")
        if not lp:
            return sg["props"]
        li = max(0, sum(1 for e in self.events if e["seg"] == si and e["t"] <= tt) - 1)
        return lp[min(li, len(lp) - 1)]

    def draw_props(self, frame, sg, st, tt):
        W, H = self.W, self.H
        land = W > H
        if sg["theme"] == "board":
            bx0, by0, bx1, by1 = board_box(W, H)
            n = len(sg["props"])
            for i, em in enumerate(sg["props"]):
                if st < 0.2 + i * 0.7:
                    continue
                k = min(1, (st - 0.2 - i * 0.7) / 0.25)
                e = emoji(em, int((by1 - by0) * 0.55 * (0.6 + 0.4 * k)))
                cx = bx0 + (bx1 - bx0) * (i + 1) / (n + 1)
                cy = (by0 + by1) / 2 + 10 * math.sin(tt * 2 + i)
                frame.paste(e, (int(cx - e.width / 2), int(cy - e.height / 2)), e)
            return
        if sg.get("stage"):
            return
        if STYLE2 and sg["props"]:
            return  # se dibujan en el piso desde stage_auto (capa de personajes)
        spots = [(0.20, 0.30), (0.80, 0.33), (0.50, 0.22)] if land else [(0.24, 0.33), (0.76, 0.36), (0.5, 0.5)]
        for i, em in enumerate(sg["props"][:3]):
            if st < 0.15 + i * 0.8:
                continue
            k = min(1, (st - 0.15 - i * 0.8) / 0.25)
            sz = int((0.20 * H if land else 230) * (0.6 + 0.4 * k))
            e = emoji(em, max(30, sz))
            cx, cy = spots[i]
            frame.paste(e, (int(cx * W - e.width / 2), int(cy * H - e.height / 2 + 14 * math.sin(tt * 2.2 + i))), e)

    def text(self, d, x, y, s, size, fill, sw=None, maxw=None, path=F700):
        f = font(path, size)
        maxw = maxw or self.W - 80
        while d.textlength(s, font=f) > maxw and size > 24:
            size -= 4
            f = font(path, size)
        d.text((x, y), s, font=f, fill=fill, anchor="mm", stroke_width=sw if sw is not None else max(3, size // 10),
               stroke_fill=INK)

    def title_card(self, frame, sg, st):
        W, H = self.W, self.H
        d = ImageDraw.Draw(frame, "RGBA")
        if self.logo:
            sz = int(0.46 * min(W, H) * (0.85 + 0.15 * min(1, st / 0.4)))
            lg = self.logo.resize((sz, sz), Image.LANCZOS)
            frame.paste(lg, (W // 2 - sz // 2, int(0.30 * H - sz / 2)), lg)
        t = TXT[self.lang]
        self.text(d, W // 2, int(0.62 * H), t["show"], int(0.085 * H), (255, 214, 60), sw=8)
        title = self.ep["tes"] if self.lang == "es" else self.ep["ten"]
        self.text(d, W // 2, int(0.76 * H), title, int(0.065 * H), (255, 255, 255), sw=7)
        self.text(d, W // 2, int(0.86 * H), f"{t['ep']} {self.ep['n']}", int(0.04 * H), (255, 255, 255), sw=5, path=F600)

    def album(self, frame, sg, st, tt):
        W, H = self.W, self.H
        d = ImageDraw.Draw(frame, "RGBA")
        land = W > H
        bx0, by0, bx1, by1 = (0.37 * W, 0.08 * H, 0.97 * W, 0.80 * H) if land else (0.05 * W, 0.12 * H, 0.95 * W, 0.50 * H)
        tapa = (150, 90, 60) if (self.ep["n"] - 1) // 16 == 0 else (60, 110, 200)  # álbum 2: tapa azul
        d.rounded_rectangle([bx0, by0, bx1, by1], 30, fill=tapa)
        mid = (bx0 + bx1) / 2
        d.rounded_rectangle([bx0 + 20, by0 + 20, mid - 6, by1 - 20], 18, fill=(255, 250, 235))
        d.rounded_rectangle([mid + 6, by0 + 20, bx1 - 20, by1 - 20], 18, fill=(255, 250, 235))
        cols, rows = 4, 4
        cw = (bx1 - bx0 - 60) / cols
        rh = (by1 - by0 - 60) / rows
        page0 = (self.ep["n"] - 1) // 16 * 16 + 1
        nuevo = None
        hechos = [n for n in range(page0, page0 + 16) if n in EPISODES]  # seguidos: un número salteado no deja hueco (29/12)
        for k in range(16):
            n = hechos[k] if k < len(hechos) else 10 ** 6
            # se llena primero la página izquierda (2 columnas x 4 filas) y después la derecha
            pg, kk = divmod(k, 8)
            r, c = divmod(kk, 2)
            c += 2 * pg
            cx = bx0 + 30 + cw * (c + 0.5)
            cy = by0 + 30 + rh * (r + 0.5)
            d.rounded_rectangle([cx - cw * 0.40, cy - rh * 0.40, cx + cw * 0.40, cy + rh * 0.40], 14,
                                outline=(220, 200, 170), width=4)
            if n < self.ep["n"]:
                e = emoji(EPISODES[n]["sticker"], int(min(cw, rh) * 0.68))
                frame.paste(e, (int(cx - e.width / 2), int(cy - e.height / 2)), e)
            elif n == self.ep["n"]:
                nuevo = (cx, cy)
        if nuevo is not None and st > 0.6:
            # la figurita del día: aparece grande en el centro con brillo y vuela a su lugar
            cx, cy = nuevo
            ox, oy = (0.5 * W, 0.45 * H)
            small = min(cw, rh) * 0.68
            big = 0.42 * H if land else 0.30 * H
            a1, a2, a3 = 0.6, 1.0, 3.2  # aparece, queda en el centro, termina de volar
            if st < a2:
                u = (st - a1) / (a2 - a1)
                sz = big * (0.3 + 0.8 * u - 0.1 * u * u)
                px, py = ox, oy
            elif st < a3 - 0.8:
                sz, px, py = big * (1 + 0.03 * math.sin((st - a2) * 6)), ox, oy
            else:
                u = min(1.0, (st - (a3 - 0.8)) / 0.8)
                u = u * u * (3 - 2 * u)
                sz = big + (small - big) * u
                px, py = ox + (cx - ox) * u, oy + (cy - oy) * u - 0.12 * H * math.sin(math.pi * u)
            if st < a3:  # brillo detrás
                rr = sz * 0.75
                g = Image.new("RGBA", (int(rr * 2) + 4, int(rr * 2) + 4), (0, 0, 0, 0))
                gd = ImageDraw.Draw(g)
                for i in range(12, 0, -1):
                    q = rr * i / 12
                    gd.ellipse([rr - q, rr - q, rr + q, rr + q], fill=(255, 236, 140, int(150 * (1 - i / 12) ** 0.7)))
                for i in range(10):  # rayos que giran
                    ang = st * 1.2 + i * math.pi / 5
                    gd.polygon([(rr, rr), (rr + rr * math.cos(ang - 0.08), rr + rr * math.sin(ang - 0.08)),
                                (rr + rr * math.cos(ang + 0.08), rr + rr * math.sin(ang + 0.08))], fill=(255, 245, 190, 70))
                frame.paste(g, (int(px - rr), int(py - rr)), g)
            e = emoji(EPISODES[self.ep["n"]]["sticker"], int(sz))
            frame.paste(e, (int(px - e.width / 2), int(py - e.height / 2)), e)
        if self.ep["n"] % 16 == 0 and len(hechos) == 16 and st > 3.2:  # ¡álbum completo! confeti y cartel
            rng = np.random.default_rng(16)
            cols = [(255, 95, 95), (255, 200, 60), (90, 200, 120), (90, 160, 255), (190, 120, 240)]
            for i in range(90):
                x0, sp_, ph = rng.uniform(0, W), rng.uniform(0.15, 0.35), rng.uniform(0, 1)
                yy = ((st - 3.2) * sp_ + ph) % 1.0 * H * 1.1 - 0.05 * H
                xx = x0 + 0.02 * W * math.sin(st * 2 + i)
                r_ = 0.006 * H
                d.rectangle([xx - r_, yy - r_ * 0.6, xx + r_, yy + r_ * 0.6], fill=cols[i % 5] + (235,))
            pul = 1 + 0.04 * math.sin(st * 5)
            self.text(d, int((bx0 + bx1) / 2), int(by0 + (by1 - by0) * 0.5), "¡ÁLBUM COMPLETO!",
                      int((0.085 if land else 0.05) * H * pul), (255, 214, 60), sw=9)
        if any(ev["text"].startswith(TXT[self.lang]["learned"][:10]) and ev["t"] <= self.now < ev["t"] + len(ev["a"]) / SR
               for ev in self.events):
            self.text(d, W // 2 if not land else int(0.62 * W), int(0.90 * H) if land else int(0.07 * H),
                      TXT[self.lang]["banner"], int(0.075 * H) if land else 80, (255, 214, 60), sw=8)

    def subtitles(self, d, ev, tt):
        W, H = self.W, self.H
        words = ev["text"].split()
        dur = max(0.3, len(ev["a"]) / SR)
        w = np.array([len(x) + 2 for x in words], float)
        cum = np.cumsum(w) / w.sum() * dur
        wi = min(int(np.searchsorted(cum, tt - ev["t"])), len(words) - 1)
        chunks = R.chunk_words(words)
        ch = next(c for c in chunks if wi in c)
        key = ev["sp"]
        col = R.COLOR.get(key, R.COLOR["GUEST"]) if not key.startswith("G:") else R.COLOR["GUEST"]
        sz = 84
        f = font(F700, sz)
        full = " ".join(words[j] for j in ch)
        while d.textlength(full, font=f) > W - 80 and sz > 50:
            sz -= 4
            f = font(F700, sz)
        xx = (W - d.textlength(full, font=f)) / 2
        y = 1560
        for j in ch:
            wt = words[j] + " "
            d.text((xx, y), wt, font=f, fill=col if j == wi else (255, 255, 255), anchor="lm", stroke_width=8,
                   stroke_fill=INK)
            xx += d.textlength(wt, font=f)

    def camera(self, si, sg, st, tt, ev, speaking):
        """Plano general / medio / primer plano según la frase, siempre con un movimiento lento."""
        W, H = self.W, self.H
        land = W > H
        # el cambio de frase cuenta desde el mismo instante para todo (quién habla, el plan del mundo 3D, el plano):
        # 0,05 s antes de que suene; antes el plano cambiaba 3 cuadros después que el resto y la cámara saltaba dos veces
        mine = [e["t"] - 0.05 for e in self.events if e["seg"] == si and e["t"] - 0.05 <= tt]
        idx = len(mine) - 1
        t_shot = tt - (mine[-1] if mine else sg["t0"])
        drift = 1 + 0.035 * min(1.0, t_shot / 4.0)
        target = speaking if speaking in self.heads else None
        kind = 0 if (idx < 0 or target is None or sg.get("closing")) else (idx % 3)
        if self._acc_cam in self.heads:  # «mirar_camara»: primer plano del que le habla al chico
            target, kind = self._acc_cam, 2
        mc = self.mcur
        if mc is not None:
            return self.camera_mundo(si, tt, t_shot, drift)
        if kind == 0:  # general con paneo suave
            z = 1.04 * drift
            cx = W / 2 + 0.03 * W * math.sin(tt * 0.35 + si)
            cy = H * (0.55 if land else 0.56)
        else:
            hx, hy = self.heads[target]
            z = (1.35 if kind == 1 else 1.75) * drift if land else (1.15 if kind == 1 else 1.38) * drift
            cx = hx + 0.01 * W * math.sin(tt * 0.5)
            cy = hy + (H / z) * (0.22 if kind == 1 else 0.08)
        return cx, cy, z

    def plano_id(self, si, tt, speaking):
        """Qué plano es este cuadro: si cambia, es un corte (la cámara salta adrede); si no, se mueve suave."""
        if self.mcur is not None:
            p = self.mcur["esc"].plan_at(tt)
            return (si, self.mcur["vn"]) + ((p.get("kind"), p.get("sp")) if p else (None, None)) + (getattr(self, "_cam_auto", None),)
        idx = sum(1 for e in self.events if e["seg"] == si and e["t"] - 0.05 <= tt)
        return (si, idx, speaking)

    def camara_estable(self, si, tt, cam, speaking):
        """La corrección «ninguna cara cortada» con memoria dentro de un mismo plano. Antes se buscaba de cero en cada
        cuadro y, cuando una cara rozaba el borde (por el rebote al hablar, un brazo, un poste), un cuadro salía el
        recorte corregido y el siguiente el original: la cámara saltaba 1/60 s y volvía (los «parpadeos»).
        Ahora, dentro de un plano, se mantiene la corrección anterior mientras siga sirviendo, y cuando hace falta otra
        la cámara va hacia ella en ~0,12 s. Al cambiar de plano se usa la corrección nueva directo (es un corte)."""
        base = np.array(cam, dtype=np.float64)
        if self.mcur is not None and ((self.mcur["esc"].plan_at(tt) or {}).get("abierto") or getattr(self, "_cam_auto", None)):
            self._cam_st = None  # plano abierto pedido: entra todo el escenario, sin buscar recortes
            return float(cam[0]), float(cam[1]), float(max(1.0, cam[2]))
        raw = np.array(self.sin_cortes(*cam, speaking), dtype=np.float64)
        key = self.plano_id(si, tt, speaking)
        st = self._cam_st
        if st is None or st["key"] != key or st["fi"] != self._fi - 1:
            off = tgt = raw - base
            bs = base
        else:
            a = 1 - math.exp(-1 / (FPS * 0.12))
            bs = st["base"] + (base - st["base"]) * (1 - math.exp(-1 / (FPS * 0.06)))
            prev = st["off"]
            # la meta elegida se mantiene mientras sirva: «raw» se busca de cero en cada cuadro y saltaba entre dos
            # soluciones, así que la cámara iba y volvía (el tirón del 0:57 del día 27)
            meta = st.get("meta")
            if self._cam_ok(*(bs + prev), speaking):
                tgt = prev
            elif meta is not None and self._cam_ok(*(bs + meta), speaking):
                tgt = meta
            else:
                tgt = raw - bs
            off = prev + (tgt - prev) * a
            # tope de velocidad dentro del plano: la corrección nunca da un tirón (máx. 0,25 % del ancho por cuadro)
            lim = np.array([0.0025 * self.W, 0.0025 * self.H, 0.003])
            off = prev + np.clip(off - prev, -lim, lim)
        self._cam_st = dict(key=key, fi=self._fi, off=off, base=bs, meta=tgt)
        cx, cy, z = bs + off
        return float(cx), float(cy), float(max(1.0, z))

    def camera_mundo(self, si, tt, t_shot, drift):
        """Mundo 3D: el plano de la frase (general / medio con el que escucha / primer plano) que planeó la Escena,
        encuadrado con las posiciones de este cuadro (la cara del que habla en el tercio de arriba)."""
        W, H = self.W, self.H
        esc = self.mcur["esc"]
        p = esc.plan_at(tt)
        seg_ = esc.seguimiento(tt, W, H, self.mcur["ox"]) if not self.mcur["ox"] or (W < H and esc.carrera is None) else None  # la cámara acompaña a alguien (mundo.seguimiento)
        if seg_:
            self._cam_auto = next((c["ta"] for c in esc.auto if c["ta"] <= tt < c["tb"]), None) if getattr(esc, "auto", None) else None
            return seg_
        self._cam_auto = None
        sp = p["sp"] if p else None
        if p:  # el acercamiento lento cuenta desde que empezó el plano (no desde la frase: si el plano sigue, no salta)
            j = esc.plan.index(p)
            while j > 0 and all(esc.plan[j - 1].get(k_) == p.get(k_) for k_ in ("vista", "kind", "sp", "lis", "z")):
                j -= 1
            drift = 1 + 0.035 * min(1.0, (tt - (esc.plan[j]["t"] - 0.05)) / 4.0)
        if not p:
            return W / 2 + 0.006 * W * math.sin(tt * 0.35 + si), H * 0.55, 1.04 * drift
        if not p["kind"] or sp not in self.box:  # general: la ventana que eligió el plan (sin caras cortadas)
            return p["cx"] + 0.006 * W * math.sin(tt * 0.35 + si), p["cy"], p["z"] * drift

        def fbox(w):
            px, top, ww, hh = self.cbox.get(w) or self.box[w]
            key = w[2:] if w.startswith("G:") else w
            (f0, f1), hw, xo, _ = MW.FACE.get(key, MW.FACE_G)
            cx = px + xo * hh * (-1 if FACING.get(key, 0) and self._flip.get(w) else 1)
            return cx - hw * hh, top + f0 * hh, cx + hw * hh, top + f1 * hh
        sb = fbox(sp)
        lb = fbox(p["lis"]) if p["lis"] in self.box else None
        px, top, ww, hh = self.cbox.get(sp) or self.box[sp]
        bot = self.foot.get(sp, top + hh)  # pies (los que vuelan: el cuerpo termina antes)
        z = p["z"] * drift
        cx, cy = esc.encuadre(p["kind"], p["z"], sb, lb, (top, max(top + hh, min(bot, top + hh * 1.05))))
        return cx + p["dx"] + 0.004 * W * math.sin(tt * 0.5), cy + p.get("dy", 0.0), z

    def frame(self, fi, hook=None):
        self.variant = {}
        self._todo_stage = []
        self.mcur = None
        self._stage_items, self._hechos, self._grounds = [], set(), []
        self._fi = fi
        self._acc, self._acc_cam, self._inv = [], None, {}
        tt = fi / FPS
        self.now = tt
        W, H = self.W, self.H
        si = next((i for i, s in enumerate(self.segs) if tt < s["t1"]), len(self.segs) - 1)
        sg = self.segs[si]
        st = tt - sg["t0"]
        ev = None
        for e in self.events:
            if e["t"] - 0.05 <= tt < e["t"] + len(e["a"]) / SR + 0.3:
                ev = e
        speaking = ev["sp"] if ev else None
        self.cur_ev = ev
        if sg["kind"] == "title":
            fr = cached_bg("title", W, H, 7).copy()
            self.title_card(fr, sg, st)
        elif sg["kind"] == "bumper":
            fr = cached_bg("show", W, H, 11).copy()
            e = emoji(sg["icon"], int(0.40 * min(W, H) * (0.8 + 0.2 * min(1, st / 0.3))))
            fr.paste(e, (W // 2 - e.width // 2, int(0.38 * H - e.height / 2)), e)
            dd = ImageDraw.Draw(fr, "RGBA")
            self.text(dd, W // 2, int(0.75 * H), sg["label"], int(0.10 * min(W, H) * 1.2), (255, 214, 60), sw=9)
        elif sg["kind"] in ("album", "end"):
            fr = self.bg(si, "room").copy()
            if sg["kind"] == "album":
                self.album(fr, sg, st, tt)
                fake = dict(chars=["PIPO", "TOTO", "LULA", "ZUMBI", "ABU"] if W < H else ["PIPO", "ABU"], guests=[],
                            mood="happy")
                if W > H:
                    # los personajes articulados son anchos (Abu Tortu): se dibujan con más espacio y se achican,
                    # así no se tapan entre ellos ni tapan el libro
                    sub = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                    self.W = int(W * 0.90)
                    self.draw_cast(sub, fake, fi, tt, speaking)
                    self.W = W
                    k = 0.42
                    sub = sub.crop((0, 0, int(W * 0.90), H)).resize((int(W * 0.90 * k), int(H * k)), Image.LANCZOS)
                    fr.paste(sub, (int(0.005 * W), H - sub.height - int(0.04 * H)), sub)
                else:
                    self.draw_cast(fr, fake, fi, tt, speaking)
            else:
                fr = cached_bg("title", W, H, 9).copy()
                d = ImageDraw.Draw(fr, "RGBA")
                if self.logo:
                    sz = int(0.5 * min(W, H))
                    lg = self.logo.resize((sz, sz), Image.LANCZOS)
                    fr.paste(lg, (W // 2 - sz // 2, int(0.36 * H - sz / 2)), lg)
                self.text(d, W // 2, int(0.74 * H), TXT[self.lang]["bye"], int(0.08 * H), (255, 214, 60), sw=8)
                self.text(d, W // 2, int(0.86 * H), TXT[self.lang]["show"], int(0.05 * H), (255, 255, 255), sw=6)
        else:
            theme = self._tema_now = sg["theme"]
            rc = self.race.get(si)
            self.race_cur = rc
            esc = self.mundo.get(si)
            self.mcur = None
            if esc is not None:  # mundo 3D: la vista de esta frase, con su profundidad escalada (en caché)
                vn, since_cam, trans = esc.vista_at(tt)
                V = esc.vistas[vn]
                if esc.sigue(V):  # la tira de seguimiento (o la carrera en vertical): la ventana sigue a los corredores
                    ox = esc.ox_at(V, tt)
                    V.ox0 = ox
                else:
                    ox = esc.offset_x(vn, W, H)
                self.mcur = dict(esc=esc, V=V, ox=ox, D=V.depth(W, H, ox), vn=vn, since=since_cam, trans=trans)
                self.race_v = 0.0
                bgl = None  # se recorta del fondo grande cuando se sabe el encuadre
            elif rc:  # carrera: el piso se mueve según la velocidad de cada frase
                j = min(len(rc["off"]) - 1, max(0, fi - rc["f0"]))
                self.race_v, self.race_off = float(rc["v"][j]), float(rc["off"][j])
                mine = [e["t"] for e in self.events if e["seg"] == si and e["t"] <= tt]
                self.race_li = (len(mine) - 1, tt - mine[-1] if mine else tt - sg["t0"])
                bgl = self.track_bg(self.race_off)
            else:
                self.race_v = 0.0
                bgl = self.bg(si, theme).copy()
            if sg.get("kind") == "scene" and (sg.get("line_props") or sg.get("props")):
                # las ideas que no son objetos («none» en props3d: tristeza, turnarse...) no se dibujan
                sg = dict(sg, props=visible_props(self.props_now(sg, si, tt)))
            if bgl is not None:
                self.draw_props(bgl, sg, st, tt)
                if STYLE2:
                    self.ambient(bgl, theme, tt)
            layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            self.heads = {}
            self._box_prev = self.box or getattr(self, "_box_prev", {})  # el objeto que vuela sale de donde estaba la mano
            self.box = {}
            self.cbox = {}
            self._zd_prev = dict(self.zd)  # (los objetos vivos usan la del cuadro anterior antes de dibujar)
            self.zd, self.foot = {}, {}
            stage = sg.get("stage") or []
            if STYLE2 and not stage and not sg.get("race") and not sg.get("clip") and sg.get("theme") != "board" \
                    and sg.get("props") and self.mcur is None:
                # (en el mundo 3D no: los objetos que no se nombran quedaban cortados en los bordes; ahí cada
                # objeto va con su lugar en staging.py)
                pr = list(sg["props"])[:3]
                if sg.get("closing"):
                    stage = [dict(em=pr[0], mode="ground", x=0.88, size=0.15 if W > H else 0.10)]
                elif sg.get("theme") == "show":  # juegos y canciones: los objetos grandes y en fila, como en un concurso
                    rows = {1: [0.5], 2: [0.36, 0.64], 3: [0.25, 0.5, 0.75]}[len(pr)]
                    stage = [dict(em=e, mode="sky", x=x, y=0.30 if W > H else 0.34, size=0.22 if W > H else 0.12)
                             for e, x in zip(pr, rows)]
                else:
                    xs = [0.09, 0.91, 0.5]
                    stage = [dict(em=e, mode="ground", x=x, size=0.18 if W > H else 0.11, back=(k == 2))
                             for k, (e, x) in enumerate(zip(pr, xs))]
            li = sum(1 for e in self.events if e["seg"] == si and e["t"] <= tt) - 1
            # acciones (acciones.py): van aparte, cada personaje las aplica a su pose
            self._acc = [it for it in stage if it.get("mode") == "accion"] if STYLE2 else []
            self._caras = [it for it in stage if it.get("mode") == "cara"]
            self._poses = [it for it in stage if it.get("mode") == "pose"]
            self._giros = [it for it in stage if it.get("mode") == "giro"]
            self._si, self._acc_cam = si, None
            self._seg_luz = any(it.get("mode") == "luz" and it.get("nivel") == "atardecer" for it in list(sg.get("ret") or []) + list(sg.get("stage") or []))  # cielo de la tarde
            self._todo_stage = [it for it in stage if it.get("mode") in ("puente", "cuerpo", "chapuzon", "remolino", "tormenta")]  # puente.py y cuerpos.py
            stage = [it for it in stage if it.get("mode") not in ("accion", "cara", "giro", "pose", "puente", "cuerpo", "chapuzon")]
            if self.mcur is not None and self._todo_stage:
                import puente
                self._tema_now_p = theme
                self.mcur["esc"].P = self
                puente.profundidad(self, tt)
            # antes de la primera frase (la intro instrumental de un estribillo) ya se ven los objetos de la frase 0:
            # el primer cuadro del programa tiene que ser la miniatura (personaje + objeto)
            items = [it for it in stage if max(li, 0) >= it.get("frm", 0) and self._a_tiempo(it, si, tt)]
            self.variant = {it["who"]: f'{it["who"]}-{it["name"]}' for it in items if it["mode"] == "variant"}
            self.hide = {it["who"]: it.get("hide", 0.0) for it in items if it["mode"] == "front" and it.get("hide")
                         and not self.variant.get(it["who"])}
            self._stage_items, self._hechos = items, set()
            self._grounds, self._tt_z = [], tt
            if self.mcur is not None:
                for it in items:
                    if it["mode"] == "ground":
                        zg = self._z_ground(it)
                        if zg is not None:
                            self._grounds.append((zg, it))
                self._grounds.sort(key=lambda g: -g[0])
            self._vivo_peg = {}
            if self.mcur is not None and si in self.vivos:  # objetos con vida propia: por profundidad o pegados
                for z_, peg, fn in VV.Dibujo(self, self.vivos[si], tt, li).dibujables():
                    if peg is not None:
                        self._vivo_peg.setdefault(peg, []).append(fn)
                    else:
                        self._grounds.append((z_, dict(mode="_vivo", fn=fn)))
                self._grounds.sort(key=lambda g: -g[0])
            if self.mcur is not None and getattr(self.mcur["esc"], "plaza", None):  # hamacas y subibaja (juegos.py)
                self._grounds += [(z_, dict(mode="_vivo", fn=fn)) for z_, fn in self._juegos_z()]
                self._grounds.sort(key=lambda g: -g[0])
            if self.mcur is not None and any(i["mode"] == "chapuzon" for i in self._todo_stage):
                import cuerpos
                self._grounds += [(z_, dict(mode="_vivo", fn=fn)) for z_, fn in cuerpos.salpicaduras(self, tt)]
                self._grounds.sort(key=lambda g: -g[0])
            if self.mcur is not None and any(i["mode"] == "remolino" for i in self._todo_stage):
                import remolino
                self._grounds += [(z_, dict(mode="_vivo", fn=fn)) for z_, fn in remolino.activos(self, tt)]
                self._grounds.sort(key=lambda g: -g[0])
            if items:
                self.stage_back(layer, items, tt)
            pos = self.draw_cast(layer, sg, fi, tt, speaking)
            if self.mcur is not None and any(i["mode"] == "tormenta" for i in self._todo_stage):
                import remolino
                remolino.tormenta(self, layer, tt)
            if items:
                self.stage_front(layer, [it for it in items if id(it) not in self._hechos], tt)
            if STYLE2 and ev is not None and ev["text"].strip().endswith("!") and speaking in self.heads:
                self.sparkles(layer, self.heads[speaking], tt - ev["t"], ev["t"])
            cx, cy, z = self.camera(si, sg, st, tt, ev, speaking)
            if STYLE2 and ev is not None and not getattr(self, "corte_seco", False):  # (en los shorts daba un cuadro suelto)
                since = tt - (ev["t"] - 0.05)
                if 0 <= since < 0.35:
                    # (en canciones no hay cámara estable: el golpe seco del 3 % se veía como un segundo corte; ahora late suave)
                    z *= 1 + (0.014 * math.sin(math.pi * since / 0.35) ** 2 if sg.get("clip") else 0.03 * (1 - since / 0.35))
            if STYLE2 and not sg.get("clip"):  # ninguna cara cortada por el borde (también en el mundo 3D)
                cx, cy, z = self.camara_estable(si, tt, (cx, cy, z), speaking if speaking in self.box else None)
            self._cam_now = (cx, cy, z)
            # paralaje: el fondo se mueve y acerca menos que los personajes (sensación de profundidad)
            zb = 1 + (z - 1) * 0.55
            bx, by = W / 2 + (cx - W / 2) * 0.55, H / 2 + (cy - H / 2) * 0.55
            if self.mcur is not None:  # mundo 3D: fondo y personajes juntos (si no, la oclusión no coincide)
                big, ks = self.mundo_bg(theme, self.mcur["vn"], self.mcur["V"], self.mcur["ox"])
                if self._todo_stage:
                    import puente
                    big = puente.fondo(self, theme, big, ks, tt)
                x0, y0, x1, y1 = self.mcur["esc"].ventana(max(1.0, z), cx, cy)
                rec = big.crop(tuple(int(round(v_ * ks)) for v_ in (x0, y0, x1, y1)))
                hog = self._hogar(theme, big, ks) if MEJORAS else None
                if hog is not None:  # 26/12, mejora 5: cortinas, ventana, sol y reloj (hogar.py)
                    rec = Image.fromarray(hog[0].fondo(np.array(rec.convert("RGB")), (int(round(x0 * ks)) + hog[1], int(round(y0 * ks)) + hog[2]), tt))
                fr = rec.resize((W, H), Image.BILINEAR)
                if MEJORAS:
                    fr = self._viento(fr, theme, (x0, y0, x1, y1), tt)
                    fr = self._lava(fr, theme, big, (x0, y0, x1, y1), tt)
                    fr = self._fuego(fr, theme, big, (x0, y0, x1, y1), tt)
                    zz = W / max(1.0, x1 - x0)  # cuánto se acercó la cámara
                    if zz > 1.18:  # mejora 6: primer plano = el fondo se desenfoca (los personajes siguen nítidos)
                        fr = fr.filter(ImageFilter.GaussianBlur(float(min(3.2, (zz - 1.18) * 7) * W / 1920)))
                    if self._apagon_item(sg, si, tt) is None:  # apagón: las lucecitas del árbol no titilan
                        self._luces(fr, theme, self.mcur["vn"], big, ks, (x0, y0, x1, y1), tt)
                        if hog is not None:
                            e_ = W / max(1.0, x1 - x0)
                            hog[0].brillos(lambda *q: self._bola_suave(fr, *q),
                                           lambda px, py: (((px - hog[1]) / ks - x0) * e_, ((py - hog[2]) / ks - y0) * e_, e_ / ks), tt)
                    layer = self._reluz(layer, theme, self.mcur["vn"], big, cx, cy, z)
                if STYLE2:
                    self.ambient(fr, theme, tt)
                    fr = vignette_fast(fr)
                if self._pirotecnia:  # fuegos artificiales sobre el mar (pirotecnia.py, especial de Año Nuevo)
                    if self._cielo is None:
                        import pirotecnia
                        self._cielo = pirotecnia.Cielo(self)
                    fr = self._cielo.cielo(self, fr, theme, (x0, y0, x1, y1), tt)
                    layer = self._cielo.alumbrar(layer)
                if not rapido.ON:
                    fr = fr.convert("RGBA")
            else:
                fr = cam_crop(bgl, bx, by, zb, W, H).convert("RGBA")
            if rapido.ON:
                fr = rapido.mezclar(fr, layer, cx, cy, z, W, H)
            else:
                fr.alpha_composite(cam_crop(layer, cx, cy, z, W, H, Image.BICUBIC))  # más nítido en los acercamientos
                fr = fr.convert("RGB")
        if ev and sg["kind"] == "scene":  # una cuenta, hablada o cantada: el número gigante justo en su palabra
            import numeros
            cxn, cyn, zn = self._cam_now if getattr(self, "_cam_now", None) else (W / 2, H / 2, 1.0)
            cajas = [((b[0] - b[2] / 2 - cxn) * zn + W / 2, (b[1] - cyn) * zn + H / 2, (b[0] + b[2] / 2 - cxn) * zn + W / 2, (b[1] + 0.7 * b[3] - cyn) * zn + H / 2)
                     for k_, b in self.box.items() if k_ in sg["chars"] or k_[2:] in sg["guests"]]
            fr = numeros.pintar(W, H, fr, ev, tt, SR, F700, cajas, self)
        d = ImageDraw.Draw(fr, "RGBA")
        if ev and sg["kind"] == "scene" and sg.get("clip") and ev.get("words") and ev["text"] != "♪":
            import cancion
            cancion.karaoke(self, d, ev, tt)
        if ev and sg["kind"] == "scene" and not sg.get("clip") and not sg.get("dance") and not getattr(self, "corte_seco", False) and R.is_countdown(ev["text"]) and not ev.get("pals"):
            dur = len(ev["a"]) / SR
            k = int(min(2, (tt - ev["t"]) / (dur / 3)))
            ph = ((tt - ev["t"]) % (dur / 3)) / (dur / 3)
            r = int((0.16 if W > H else 0.12) * H * (1 + 0.15 * (1 - ph)))
            cx, cy = W // 2, int(0.36 * H) if W > H else 800
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 90, 120, 235), outline=(255, 255, 255), width=12)
            self.text(d, cx, cy, str(3 - k), int(r * 1.3), (255, 255, 255), sw=10)
        if STYLE2 and sg["kind"] == "scene" and sg.get("stage"):
            li = sum(1 for e in self.events if e["seg"] == si and e["t"] <= tt) - 1
            for it in sg["stage"]:
                if it["mode"] == "dark" and li >= it.get("frm", 0):
                    d.rectangle([0, 0, W, H], fill=(10, 15, 45, it.get("alpha", 120)))
                if it["mode"] == "apagon" and it is self._apagon_item(sg, si, tt):
                    fr = self._apagon(fr, it, tt)
                    d = ImageDraw.Draw(fr, "RGBA")
                if it["mode"] == "ficha" and it.get("frm", 0) <= li <= it.get("hasta", it.get("frm", 0)):
                    self._ficha(fr, it, si, tt)
                if it["mode"] == "flash" and li in it.get("lines", [0]):
                    t0 = next((e["t"] for e in self.events if e["seg"] == si and
                               sum(1 for e2 in self.events if e2["seg"] == si and e2["t"] <= e["t"]) - 1 == li), None)
                    if t0 is not None and 0 <= tt - t0 < 0.5:
                        k = tt - t0
                        a = int(200 * (1 - k / 0.5) * (1 if int(k * 20) % 3 else 0.4))
                        d.rectangle([0, 0, W, H], fill=(255, 255, 235, a))
        # transición: en estilo 2, un círculo que se abre desde el centro (como en los dibujos animados)
        tr_t = st if (si > 0 and st < 0.34 and not getattr(self, "corte_seco", False)) else None  # shorts: corte directo
        mcur = self.mcur if sg["kind"] == "scene" else None
        if mcur is not None and mcur["trans"] == "circulo" and not getattr(self, "corte_seco", False) and 0 <= mcur["since"] < 0.34 and mcur["since"] < st:
            tr_t = mcur["since"]  # cambio de vista dentro de la escena: el mismo círculo que entre escenas
        # dentro de una canción, corte seco: el círculo amarillo tapaba justo la palabra que se canta (28/12)
        if tr_t is not None and si > 0 and "sec" in sg and (mcur is not None and tr_t != st or ("sec" in self.segs[si - 1] and not (sg.get("clip") or {}).get("first"))):
            tr_t = None
        if STYLE2 and tr_t is not None and sg["kind"] != "end":
            k = min(1.0, max(0.0, tr_t / 0.34))  # (un cuadro puede caer apenas antes del comienzo de la escena)
            r = max(1, int((0.05 + 0.95 * (1 - (1 - k) ** 3)) * math.hypot(W, H) / 2))
            mask = Image.new("L", (W, H), 255)
            ImageDraw.Draw(mask).ellipse([W // 2 - r, H // 2 - r, W // 2 + r, H // 2 + r], fill=0)
            fr.paste(Image.new("RGB", (W, H), (255, 200, 40)), (0, 0), mask)
            d = ImageDraw.Draw(fr, "RGBA")
            d.ellipse([W // 2 - r, H // 2 - r, W // 2 + r, H // 2 + r], outline=(255, 255, 255), width=14)
        elif not STYLE2 and si > 0 and st < 0.3 and sg["kind"] != "end":
            a = int(110 * (1 - st / 0.3))
            d.rectangle([0, 0, W, H], fill=(255, 255, 255, a))
        if STYLE2 and not self.short and hook and tt < 3.0:
            # gancho del programa: el título corto del día salta en grande al empezar
            pop = min(1.0, tt / 0.25)
            sz = int(0.13 * H * (0.6 + 0.4 * pop) * (1 + 0.03 * math.sin(tt * 9)))
            self.text(d, W // 2, int(0.15 * H), hook, sz, (255, 214, 60), sw=14, maxw=W - 120)
        if self.short:
            d.rounded_rectangle([W // 2 - 260, 40, W // 2 + 260, 110], 35, fill=(255, 255, 255, 215))
            d.text((W // 2, 75), TXT[self.lang]["show"], font=font(F700, 40), fill=(60, 150, 100), anchor="mm")
            if hook and tt < 3.6:
                self.text(d, W // 2, 330, hook, int(118 * (1 + 0.04 * math.sin(tt * 9))), (255, 214, 60), sw=12,
                          maxw=W - 70)
            if ev:
                self.subtitles(d, ev, tt)
        return fr


# ------------------------------------------------------------------ salida
def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def wrap2(text, n=42):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return "\n".join(lines)


def write_srt(events, path, offset=0.0):
    out = []
    for i, ev in enumerate(events, 1):
        a, b = ev["t"] + offset, ev["t"] + offset + len(ev["a"]) / SR + 0.2
        out.append(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{wrap2(ev['text'])}\n")
    open(path, "w", encoding="utf-8").write("\n".join(out))


def slug_title(ep, lang):
    t = ep["tes"] if lang == "es" else ep["ten"]
    return R.safe(t)


def render_job(job):
    kind, n, k, lang, vdir, out, cache = job
    R.set_lang(lang)
    ep = EPISODES[n]
    tag = "ES" if lang == "es" else "EN"
    if kind == "ep":
        W, H = 1920, 1080
        segs, events, total = build_timeline(ep, lang, vdir, cache)
        name = f"Bombolin_E{n:02d}_{slug_title(ep, lang)}_{tag}"
        hook = None
    else:
        W, H = 1080, 1920
        a, b, hes, hen = ep["shorts"][k]
        segs, events, total = build_timeline(ep, lang, vdir, cache, scene_range=(a, b), short=True)
        name = f"Bombolin_E{n:02d}_Short{k + 1}_{tag}"
        hook = hes if lang == "es" else hen
    mix = mix_audio(segs, events, total, kind == "short")
    wav_p = os.path.join(cache, name + ".wav")
    with wave.open(wav_p, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    nf = int(total * FPS) + 1
    P = Painter(W, H, ep, lang, segs, events, nf, kind == "short")
    mp4 = os.path.join(out, name + ".mp4")
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", wav_p, "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-shortest", "-movflags", "+faststart", mp4]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(nf):
        pr.stdin.write(P.frame(fi, hook).convert("RGB").tobytes())
    pr.stdin.close()
    pr.wait()
    os.remove(wav_p)
    if kind == "ep":
        write_srt(events, os.path.join(out, name + ".srt"))
        with open(os.path.join(out, name + ".json"), "w") as fh:
            import json
            json.dump({"duration": total, "srt": [(e["t"], len(e["a"]) / SR, e["text"]) for e in events]}, fh)
    return name, round(total, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voices", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--lang", default="es")
    ap.add_argument("--eps", default="")
    ap.add_argument("--what", default="ep,short")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    cache = os.path.join(a.out, "_cache")
    os.makedirs(cache, exist_ok=True)
    eps = [int(x) for x in a.eps.split(",") if x] or sorted(EPISODES)
    what = a.what.split(",")
    R.set_lang(a.lang)
    jobs = []
    for n in eps:
        if "ep" in what:
            jobs.append(("ep", n, 0, a.lang, a.voices, a.out, cache))
        if "short" in what:
            for k in range(len(EPISODES[n]["shorts"])):
                jobs.append(("short", n, k, a.lang, a.voices, a.out, cache))
    # voces primero (en serie, quedan en caché)
    for n in eps:
        build_timeline(EPISODES[n], a.lang, a.voices, cache)
        for k in range(len(EPISODES[n]["shorts"])):
            s0, s1 = EPISODES[n]["shorts"][k][:2]
            build_timeline(EPISODES[n], a.lang, a.voices, cache, scene_range=(s0, s1), short=True)
    print("voces listas", flush=True)
    jobs.sort(key=lambda j: j[0] != "ep")  # primero los episodios (los más largos)
    with Pool(a.jobs) as p:
        for name, dur in p.imap_unordered(render_job, jobs):
            print("OK", name, dur, flush=True)


if __name__ == "__main__":
    main()
