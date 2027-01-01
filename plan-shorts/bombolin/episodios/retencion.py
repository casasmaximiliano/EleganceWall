"""Retención: música de fondo, efectos de sonido y contador de la misión (desde el día 11, 5/12/2026).

Se engancha en programa.py sin tocar episode.py:
  - mezclar(n, segs, events, total, short) reemplaza a E.mix_audio cuando el día tiene música en MUSICA
    (voz + canciones + colchón musical con ducking + efectos). Devuelve None si el día no la tiene.
  - Mision(segs, events, W, H) dibuja el contador arriba a la izquierda; .aplicar(img, t) en cada cuadro.
  - Luz(segs, events, W, H) oscurece el cuarto cuando se apaga la luz grande; .aplicar(img, t) antes del contador.
Música: musica/generar.py (ElevenLabs Music, loop sin costura). Efectos: sfx/generar.py (ElevenLabs sound-generation).

Puesta en escena (en STAGE, por escena; «frm» = índice de la frase dentro de la escena):
  dict(mode="musica", pieza="accion", frm=0)        variante de la música desde esa frase («base», «accion»,
                                                    «nada» o el id de una carpeta de musica/)
  dict(mode="sfx", name="boing", frm=2, at="inicio") efecto: at = "inicio" | "fin" | "mitad" | segundos desde
                                                    el comienzo de la frase; vol opcional (1 = normal)
  dict(mode="mision", accion="mostrar", total=3, frm=1)   aparece el contador (vacío)
  dict(mode="mision", accion="sumar", frm=4, at="fin")    se gana una estrella (vuela, rebota, brilla, «ding»)
  dict(mode="luz", nivel="bajita", frm=5, at="fin")   desde ahí el cuadro queda más oscuro y cálido (fundido 0,4 s);
                                                    sigue en las escenas siguientes con el mismo escenario (no en
                                                    canciones) hasta dict(mode="luz", nivel="normal", frm=...)
  dict(mode="accion", who=..., que="caer"|"saltar_alto"|"girar"|"dormir", frm=i)  (la agrega la animación)
      → efecto automático: caer = plop, saltar_alto = boing, girar = whoosh, dormir = ronquido a mitad de frase.
Automáticos: whoosh suave en cada cambio de escena; boing cuando Toto dice «¡Uy…».
"""
import math
import os
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import sonidos

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MUS_DIR = os.path.join(ROOT, "musica")
SFX_DIR = os.path.join(ROOT, "sfx")
SR = 44100

# día → piezas de musica/ (base para el diálogo, acción para persecuciones, sustos y apuros)
MUSICA = {11: dict(base="cuna", accion="cuna_accion"), 12: dict(base="juego", accion="juego_accion"),
          13: dict(base="juego", accion="juego_accion"),
          14: dict(base="juego", accion="juego_accion"), 15: dict(base="juego", accion="juego_accion"),
          16: dict(base="juego", accion="juego_accion"), 17: dict(base="juego", accion="juego_accion"),
          19: dict(base="navidad", accion="navidad_accion"),
          20: dict(base="navidad", accion="navidad_accion"), 21: dict(base="navidad", accion="navidad_accion"),
          22: dict(base="navidad", accion="navidad_accion"),
          23: dict(base="navidad", accion="navidad_accion"),
          24: dict(base="navidad", accion="navidad_accion"),
          25: dict(base="navidad", accion="navidad_accion"),
          26: dict(base="navidad", accion="navidad_accion"),
          27: dict(base="juego", accion="juego_accion"),
          28: dict(base="juego", accion="juego_accion"),
          29: dict(base="juego", accion="juego_accion"), 30: dict(base="juego", accion="juego_accion"),
          31: dict(base="juego", accion="juego_accion"),
          32: dict(base="juego", accion="juego_accion")}
for _d in range(33, 200):  # de aquí en adelante, la de siempre si el capítulo no trae otra
    MUSICA.setdefault(_d, dict(base="juego", accion="juego_accion"))
MODOS = ("sonido", "sfx", "mision", "musica", "luz", "fuegos")  # se sacan de seg["stage"] (no son para el dibujo de la escena)

DB_LIBRE = -16.0   # música sin voz encima, respecto del nivel de la voz
DB_DUCK = -24.0    # música mientras alguien habla
DB_SFX = -5.0      # efectos, respecto de la voz
ACCION_SFX = {"caer": ("plop", "inicio"), "saltar_alto": ("boing", "inicio"), "girar": ("whoosh", "inicio"),
              "dormir": ("ronquido", "mitad")}
VOL_SFX = {"whoosh": 0.55, "ronquido": 0.8, "pasos": 0.7, "brillito": 0.7, "ding": 1.0, "suspenso": 0.8}


# ------------------------------------------------------------------ audio
def _wav(path):
    with wave.open(path) as f:
        x = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32767
        if f.getnchannels() == 2:
            x = x.reshape(-1, 2).mean(1)
    return x


_CACHE = {}


def sfx(name):
    if name not in _CACHE:
        x = _wav(os.path.join(SFX_DIR, name + ".wav"))
        _CACHE[name] = x / max(1e-6, float(np.sqrt((x ** 2).mean())))  # RMS 1
    return _CACHE[name]


def pieza(pid):
    k = "mus:" + pid
    if k not in _CACHE:
        x = _wav(os.path.join(MUS_DIR, pid, "loop.wav"))
        _CACHE[k] = x / max(1e-6, float(np.sqrt((x ** 2).mean())))
    return _CACHE[k]


def _suave(x, seg):
    k = max(1, int(seg * SR))
    c = np.cumsum(np.concatenate([[0.0], x.astype(np.float64)]))
    n = len(x)
    lo = np.clip(np.arange(n) - k // 2, 0, n)
    hi = np.clip(np.arange(n) + k // 2, 0, n)
    return ((c[hi] - c[lo]) / np.maximum(hi - lo, 1)).astype(np.float32)


def frases(segs, events):
    """seg → lista de eventos (frases) en orden."""
    out = {}
    for ev in events:
        if not ev.get("mute"):
            out.setdefault(ev["seg"], []).append(ev)
    return out


def t_de(it, evs, default="inicio"):
    """Momento absoluto de un ítem con frm/at dentro de las frases de su escena."""
    if not evs:
        return None
    i = min(max(0, it.get("frm", 0)), len(evs) - 1)
    ev = evs[i]
    d = len(ev["a"]) / SR
    at = it.get("at", default)
    if at == "inicio":
        return ev["t"]
    if at == "fin":
        return ev["t"] + d
    if at == "mitad":
        return ev["t"] + d / 2
    return ev["t"] + float(at)


def items(sg):
    return sg.get("ret") or []


def plan_sfx(segs, events, n=None):
    """Lista de (t, nombre, volumen) de todos los efectos del programa. n (día): desde el 33 suma los de sonidos.py."""
    fr = frases(segs, events)
    if sonidos.activo(n):  # en las canciones las frases son mudas (ya suenan en la pista): igual marcan cuándo va cada efecto (2/1)
        for ev in events:
            if ev.get("mute") and segs[ev["seg"]].get("clip"):
                fr.setdefault(ev["seg"], []).append(ev)
    out = []
    prev_kind = None
    for si, sg in enumerate(segs):
        if si and not sg.get("clip") and sg["kind"] in ("scene", "bumper", "title", "album"):
            out.append((max(0.0, sg["t0"] - 0.12), "whoosh", 1.0))  # transición de escena
        prev_kind = "clip_cont" if sg.get("clip") else sg["kind"]
        evs = fr.get(si, [])
        for it in items(sg) + [x for x in sg.get("stage", []) if x.get("mode") == "accion"]:
            if it["mode"] == "sfx":
                t = t_de(it, evs)
                if t is not None:
                    out.append((t, it["name"], it.get("vol", 1.0) * (0.7 if sg.get("clip") and sonidos.activo(n) else 1.0)))
            elif it["mode"] == "accion" and it.get("que") in ACCION_SFX:
                nom, at = ACCION_SFX[it["que"]]
                t = t_de(dict(it, at=it.get("at_sfx", at)), evs)
                if t is not None:
                    out.append((t, nom, 1.0))
        for ev in evs:
            if ev["sp"] == "TOTO" and ev["text"].startswith(("¡Uy", "Uh-oh")):
                out.append((ev["t"], "boing", 0.7))
    for t, kind in Mision.tiempos(segs, events):
        if kind == "mostrar":
            out.append((t, "brillito", 0.8))
        else:
            out.append((t, "brillito", 0.7))
            out.append((t + Mision.T_LLEGA, "ding", 1.0))
    # sin repetidos: el mismo efecto no se pisa consigo mismo (p. ej. accion «caer» + sfx «plop», o dos ronquidos)
    out.sort()
    res = []
    for t, nom, vol in out:
        try:
            largo = len(sfx(nom)) / SR
        except FileNotFoundError:
            largo = 0.0
        if any(n2 == nom and abs(t - t2) < max(0.6, largo + 0.3) for t2, n2, _ in res[-6:]):
            continue
        res.append((t, nom, vol))
    if any(it.get("mode") == "fuegos" for sg in segs for it in list(items(sg)) + list(sg.get("stage") or [])):
        import pirotecnia
        res = sorted(res + pirotecnia.sonidos(segs, events))
    if sonidos.activo(n):
        res = sonidos.plan(segs, events, res)
    return res


def plan_musica(n, segs, events, nsamp):
    """Una envolvente por pieza (0..1, ya con fundidos), cero bajo las canciones cantadas."""
    cfg = MUSICA[n]
    fr = frases(segs, events)
    ids = {}
    sel = np.full(nsamp, -1, np.int16)  # índice de pieza elegido en cada muestra (-1 = nada)

    def idx(nombre):
        pid = cfg.get(nombre, nombre)
        if nombre == "nada" or pid is None:
            return -1
        return ids.setdefault(pid, len(ids))

    actual = idx("base")
    sel[int(segs[-1]["t1"] * SR):] = actual  # después del último tramo (relleno hasta el final del archivo)
    for si, sg in enumerate(segs):
        a, b = int(sg["t0"] * SR), min(nsamp, int(sg["t1"] * SR))
        if sg.get("clip"):
            sel[a:b] = -1
            continue
        cambios = sorted((t_de(it, fr.get(si, [])) or sg["t0"], it.get("pieza", "base"))
                         for it in items(sg) if it["mode"] == "musica")
        if sg["kind"] == "scene" and not any(it["mode"] == "musica" for it in items(sg)):
            actual = idx("base")  # cada escena vuelve a la base si no pide otra cosa
        sel[a:b] = actual
        for t, nom in cambios:
            actual = idx(nom)
            sel[int(t * SR):b] = actual
    envs = {}
    for pid, k in ids.items():
        envs[pid] = _suave((sel == k).astype(np.float32), 1.2)  # fundido de ~1,2 s entre piezas y escenas
    clip = np.zeros(nsamp, np.float32)
    for sg in segs:
        if sg.get("clip"):
            clip[int(sg["t0"] * SR):int(sg["t1"] * SR)] = 1
    clip = _suave(clip, 0.6)
    for pid in envs:
        envs[pid] *= 1 - clip
    return envs


def mezclar(n, segs, events, total, short=False):
    if n not in MUSICA:
        return None
    nsamp = int(total * SR) + SR
    voice = np.zeros(nsamp, np.float32)
    for ev in events:
        if ev.get("mute"):
            continue
        a = int(ev["t"] * SR)
        voice[a:a + len(ev["a"])] += ev["a"][: max(0, nsamp - a)]
    habla = voice.copy()
    for sg in segs:  # canciones cantadas: su audio completo
        bed = (sg.get("clip") or {}).get("bed")
        if bed is not None:
            a = int(sg["t0"] * SR)
            voice[a:a + len(bed)] += bed[: max(0, nsamp - a)] * 0.9
    # nivel de referencia: RMS de la voz hablada donde suena
    h50 = int(0.05 * SR)
    nb50 = nsamp // h50
    e50 = np.sqrt((habla[:nb50 * h50].reshape(nb50, h50) ** 2).mean(1))
    act = e50 > 10 ** (-30 / 20)  # ventanas de 50 ms con voz (más de -30 dBFS)
    ref = float(np.sqrt((e50[act] ** 2).mean())) if act.any() else 0.1
    # ducking (sidechain): detector de voz con anticipo y caída suave
    hop = 441
    nb = nsamp // hop
    e = np.sqrt((habla[:nb * hop].reshape(nb, hop) ** 2).mean(1))
    on = (e > ref * 0.08).astype(np.float32)
    # mantener el ducking 0,25 s después de cada sílaba y adelantarlo 0,1 s (no sube entre palabras)
    k_hold = 25
    pad = np.pad(on, (k_hold, 10))
    on = np.lib.stride_tricks.sliding_window_view(pad, k_hold + 10 + 1).max(1)[:nb]
    duck = np.repeat(on, hop)
    duck = np.pad(duck, (0, nsamp - len(duck)))
    duck = _suave(duck, 0.25)
    g_db = DB_LIBRE + (DB_DUCK - DB_LIBRE) * duck
    gain = ref * 10 ** (g_db / 20)
    mus = np.zeros(nsamp, np.float32)
    for pid, env in plan_musica(n, segs, events, nsamp).items():
        x = pieza(pid)
        rep = int(math.ceil(nsamp / len(x)))
        mus += np.tile(x, rep)[:nsamp] * env
    # fundido al principio y al final del video
    fi, fo = int(0.5 * SR), int(1.5 * SR)
    mus[:fi] *= np.linspace(0, 1, fi)
    end = int(total * SR)
    mus[max(0, end - fo):end] *= np.linspace(1, 0.15, min(fo, end))
    mus[end:] *= 0.15
    mix = voice + mus * gain
    efx = np.zeros(nsamp, np.float32)
    g_sfx = ref * 10 ** (DB_SFX / 20)
    for i, (t, nom, vol) in enumerate(plan_sfx(segs, events, n)):
        try:
            s = (sonidos.tono(sfx(nom), i, nom) if sonidos.activo(n) else sfx(nom)) * g_sfx * vol * VOL_SFX.get(nom, 1.0)
        except FileNotFoundError:
            continue
        a = int(t * SR)
        efx[a:a + len(s)] += s[: max(0, nsamp - a)]
    mix += efx
    if sonidos.activo(n):
        mix += sonidos.colchon(segs, nsamp, duck, ref, sfx, _suave)
    return (np.tanh(mix * 1.1) * 0.95).astype(np.float32)


# ------------------------------------------------------------------ contador de la misión
def _estrella(r, ri=0.45, n=5, rot=-90):
    pts = []
    for k in range(2 * n):
        rr = r if k % 2 == 0 else r * ri
        a = math.radians(rot + k * 180 / n)
        pts.append((rr * math.cos(a), rr * math.sin(a)))
    return pts


def dibujar_estrella(sz, llena):
    """Estrella de sz×sz px (RGBA), dibujada al cuádruple y reducida: vacía (contorno gris) o llena (amarilla)."""
    S = 4
    big = sz * S
    im = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    c = big / 2
    r = big * 0.40
    pts = [(c + x, c + y + big * 0.02) for x, y in _estrella(r)]
    if llena:
        glow = Image.new("RGBA", (big, big), (0, 0, 0, 0))
        ImageDraw.Draw(glow).polygon([(c + x * 1.12, c + y * 1.12 + big * 0.02) for x, y in _estrella(r)],
                                     fill=(255, 220, 80, 200))
        im = Image.alpha_composite(im, glow.filter(ImageFilter.GaussianBlur(big * 0.05)))
    sh = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    ImageDraw.Draw(sh).polygon([(x + big * 0.025, y + big * 0.04) for x, y in pts], fill=(0, 0, 30, 140))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(big * 0.02)))
    d = ImageDraw.Draw(im)
    lw = int(big * 0.045)
    if llena:
        # relleno con degradé vertical (amarillo claro arriba, dorado abajo)
        mask = Image.new("L", (big, big), 0)
        ImageDraw.Draw(mask).polygon(pts, fill=255)
        grad = Image.new("RGBA", (big, big))
        gd = ImageDraw.Draw(grad)
        for y in range(big):
            f = y / big
            gd.line([(0, y), (big, y)], fill=(255, int(240 - 70 * f), int(110 - 90 * f), 255))
        im.paste(grad, (0, 0), mask)
        d = ImageDraw.Draw(im)
        d.line(pts + [pts[0]], fill=(214, 110, 10, 255), width=lw, joint="curve")
        # brillo: una estrella chiquita blanca y un reflejo en la punta de arriba a la izquierda
        hl = [(c - r * 0.22 + x, c - r * 0.18 + y) for x, y in _estrella(r * 0.28, 0.5)]
        d.polygon(hl, fill=(255, 255, 235, 150))
        d.ellipse([c - r * 0.46, c - r * 0.30, c - r * 0.30, c - r * 0.14], fill=(255, 255, 255, 230))
    else:
        mask = Image.new("L", (big, big), 0)
        ImageDraw.Draw(mask).polygon(pts, fill=255)
        im.paste(Image.new("RGBA", (big, big), (30, 34, 70, 150)), (0, 0), mask)
        d = ImageDraw.Draw(im)
        d.line(pts + [pts[0]], fill=(205, 208, 222, 255), width=lw, joint="curve")
    return im.resize((sz, sz), Image.LANCZOS)


def destello(sz, a):
    """Brillito de 4 puntas (para el rebote y el titileo)."""
    S = 3
    big = sz * S
    im = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = big / 2
    pts = _estrella(big * 0.48, 0.16, 4, -90)
    d.polygon([(c + x, c + y) for x, y in pts], fill=(255, 255, 255, int(255 * a)))
    im = im.filter(ImageFilter.GaussianBlur(big * 0.01))
    return im.resize((sz, sz), Image.LANCZOS)


class Mision:
    T_POP, T_VUELO, T_REB = 0.35, 0.65, 0.45
    T_LLEGA = 0.35 + 0.25 + 0.65  # aparece en el centro, se queda un instante, vuela y llega

    @staticmethod
    def tiempos(segs, events):
        fr = frases(segs, events)
        out = []
        for si, sg in enumerate(segs):
            for it in items(sg):
                if it["mode"] == "mision":
                    t = t_de(it, fr.get(si, []), "inicio" if it.get("accion") == "mostrar" else "fin")
                    if t is not None:
                        out.append((t, it.get("accion", "sumar")))
        return sorted(out)

    def __init__(self, segs, events, W, H, ocultar_en_canciones=True):
        self.W, self.H = W, H
        tl = self.tiempos(segs, events)
        self.activo = bool(tl)
        if not self.activo:
            return
        total = 3
        for sg in segs:
            for it in items(sg):
                if it["mode"] == "mision" and it.get("accion") == "mostrar":
                    total = it.get("total", 3)
        self.total = total
        self.t_show = next((t for t, k in tl if k == "mostrar"), tl[0][0])
        self.sumas = [t for t, k in tl if k == "sumar"][:total]
        # tramos ocultos: canciones cantadas, presentaciones y el cartel final
        # tramos ocultos: presentaciones, el cartel final y las canciones largas (> 30 s, por el karaoke y el
        # baile); en los jingles cortos (la canción de la estrella) el contador se queda, que es el festejo
        self.ocultos = [(sg["t0"], sg["t1"]) for sg in segs if sg["kind"] in ("title", "bumper", "end")]
        if ocultar_en_canciones:
            blq = []
            for sg in segs:
                if sg.get("clip"):
                    if blq and abs(blq[-1][1] - sg["t0"]) < 0.05:
                        blq[-1][1] = sg["t1"]
                    else:
                        blq.append([sg["t0"], sg["t1"]])
            self.ocultos += [(a, b) for a, b in blq if b - a > 30]
        # nunca se oculta mientras una estrella vuela o rebota
        self.ocultos = [(a, b) for a, b in self.ocultos
                        if not any(a - 0.3 < ts + self.T_LLEGA + 1.2 and ts < b + 0.3 for ts in self.sumas)]
        u = H / 1080
        self.u = u
        self.sz = int(118 * u)            # estrella en su casillero
        self.gap = int(14 * u)
        self.pad = int(18 * u)
        self.x0, self.y0 = int(36 * u), int(30 * u)
        pw = self.pad * 2 + total * self.sz + (total - 1) * self.gap
        ph = self.pad * 2 + self.sz
        self.pw, self.ph = pw, ph
        S = 3
        pan = Image.new("RGBA", (pw * S, ph * S), (0, 0, 0, 0))
        dp = ImageDraw.Draw(pan)
        dp.rounded_rectangle([0, 0, pw * S - 1, ph * S - 1], radius=ph * S // 2, fill=(20, 24, 60, 150),
                             outline=(255, 255, 255, 200), width=int(4 * u * S))
        self.panel = pan.resize((pw, ph), Image.LANCZOS)
        sh = Image.new("RGBA", (pw + int(40 * u), ph + int(40 * u)), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([int(20 * u), int(26 * u), int(20 * u) + pw, int(26 * u) + ph],
                                             radius=ph // 2, fill=(0, 0, 20, 90))
        self.sombra = sh.filter(ImageFilter.GaussianBlur(9 * u))
        self.vacia = dibujar_estrella(self.sz, False)
        self.llena = dibujar_estrella(self.sz, True)
        self.grande = dibujar_estrella(int(self.sz * 3.2), True)
        self._esc = {}

    def casillero(self, i):
        """Centro del casillero i en la pantalla."""
        return (self.x0 + self.pad + i * (self.sz + self.gap) + self.sz / 2, self.y0 + self.pad + self.sz / 2)

    def visible(self, t):
        if t < self.t_show:
            return 0.0
        a = min(1.0, (t - self.t_show) / 0.4)
        for t0, t1 in self.ocultos:
            if t0 - 0.3 <= t <= t1 + 0.3:
                a = min(a, max(0.0, max(t0 - t, t - t1) / 0.3) if not (t0 <= t <= t1) else 0.0)
        return a

    def estrella_esc(self, k):
        k = round(k, 2)
        if k not in self._esc:
            s = max(4, int(self.sz * k))
            self._esc[k] = self.llena.resize((s, s), Image.LANCZOS)
        return self._esc[k]

    def aplicar(self, img, t):
        if not self.activo:
            return img
        a = self.visible(t)
        vuela = [ts for ts in self.sumas if ts <= t < ts + self.T_LLEGA]
        if a <= 0 and not vuela:
            return img
        if img.mode != "RGBA":
            img = img.convert("RGBA")
        u = self.u
        if a > 0:
            # entra deslizándose desde la izquierda
            dx = int(-(1 - a) ** 2 * (self.pw + self.x0))
            lay = Image.new("RGBA", (self.pw + int(60 * u), self.ph + int(60 * u)), (0, 0, 0, 0))
            lay.alpha_composite(self.sombra, (0, 0))
            lay.alpha_composite(self.panel, (int(20 * u), int(20 * u)))
            for i in range(self.total):
                cx, cy = self.casillero(i)
                ox, oy = cx - self.x0 + 20 * u, cy - self.y0 + 20 * u
                llegada = self.sumas[i] + self.T_LLEGA if i < len(self.sumas) else None
                if llegada is not None and t >= llegada:
                    dt = t - llegada
                    # rebote: 1,35 → 1 con oscilación amortiguada
                    k = 1 + 0.35 * math.exp(-dt * 7) * math.cos(dt * 22) if dt < self.T_REB * 2 else 1.0
                    # titileo suave cada 3 s (cada estrella en su turno)
                    ph = (t + i * 1.0) % 3.0
                    if dt >= self.T_REB * 2 and ph < 0.5:
                        k = 1 + 0.06 * math.sin(ph / 0.5 * math.pi)
                    e = self.estrella_esc(k)
                    lay.alpha_composite(e, (int(ox - e.width / 2), int(oy - e.height / 2)))
                    if dt < 0.7:  # destellos al llegar
                        f = dt / 0.7
                        for j in range(4):
                            ang = j * math.pi / 2 + 0.6
                            rr = self.sz * (0.45 + 0.5 * f)
                            ds = destello(int(self.sz * 0.45 * (1 - f) + 6), 1 - f)
                            lay.alpha_composite(ds, (int(ox + rr * math.cos(ang) - ds.width / 2),
                                                     int(oy + rr * math.sin(ang) - ds.height / 2)))
                    elif dt >= self.T_REB * 2 and ph < 0.5:
                        ds = destello(int(self.sz * 0.38), math.sin(ph / 0.5 * math.pi))
                        lay.alpha_composite(ds, (int(ox + self.sz * 0.22 - ds.width / 2),
                                                 int(oy - self.sz * 0.26 - ds.height / 2)))
                else:
                    lay.alpha_composite(self.vacia, (int(ox - self.sz / 2), int(oy - self.sz / 2)))
            if a < 1:
                al = lay.getchannel("A").point(lambda v: int(v * a))
                lay.putalpha(al)
            img.alpha_composite(lay, (max(-lay.width, self.x0 - int(20 * u) + dx), self.y0 - int(20 * u)))
        for ts in vuela:  # la estrella grande aparece en el centro y vuela a su casillero
            i = self.sumas.index(ts)
            dt = t - ts
            cx0, cy0 = self.W / 2, self.H * 0.40
            cx1, cy1 = self.casillero(i)
            g = self.grande
            if dt < self.T_POP:
                f = dt / self.T_POP
                k = 1.15 * math.sin(f * math.pi / 2) ** 0.7  # crece con un poquito de pasada
                x, y = cx0, cy0
            elif dt < self.T_POP + 0.25:
                k = 1.15 - 0.15 * (dt - self.T_POP) / 0.25
                x, y = cx0, cy0
            else:
                f = (dt - self.T_POP - 0.25) / self.T_VUELO
                f = f * f * (3 - 2 * f)
                k = 1.0 + (self.sz / g.width - 1.0) * f
                x = cx0 + (cx1 - cx0) * f
                y = cy0 + (cy1 - cy0) * f - self.H * 0.12 * math.sin(f * math.pi)  # arco hacia arriba
            s = max(4, int(g.width * k))
            e = g.resize((s, s), Image.BILINEAR)
            # halo
            if dt < self.T_POP + 0.25:
                hs = int(s * 1.5)
                halo = Image.new("RGBA", (hs, hs), (0, 0, 0, 0))
                ImageDraw.Draw(halo).ellipse([hs * 0.15, hs * 0.15, hs * 0.85, hs * 0.85], fill=(255, 240, 150, 110))
                halo = halo.filter(ImageFilter.GaussianBlur(hs * 0.08))
                img.alpha_composite(halo, (int(x - hs / 2), int(y - hs / 2)))
            img.alpha_composite(e, (int(x - s / 2), int(y - s / 2)))
        return img


# ------------------------------------------------------------------ luz bajita (cuarto de noche)
class Luz:
    """dict(mode="luz", nivel="bajita", frm=i, at="fin"): desde ese momento (fundido de 0,4 s) el cuadro queda más
    oscuro y cálido: velo azul-violeta en los bordes y un halo cálido en el centro (los personajes se siguen viendo).
    Sigue en las escenas siguientes con el mismo escenario (no en las canciones) hasta dict(mode="luz", nivel="normal")."""
    T_FUNDIDO = 0.4

    def __init__(self, segs, events, W, H):
        self.W, self.H = W, H
        fr = frases(segs, events)
        self.tramos = []  # (t_inicio, t_fin, fundido_de_entrada)
        tema, t_on, nv = None, None, "bajita"
        self.niveles = []  # nivel de cada tramo («bajita» = noche; «atardecer» = luz naranja de la tarde)
        for si, sg in enumerate(segs):
            its = [it for it in items(sg) if it["mode"] == "luz"]
            on_seg = tema is not None and sg["kind"] == "scene" and not sg.get("clip") and sg.get("theme") == tema
            if on_seg:
                self.tramos.append((sg["t0"], sg["t1"], False)); self.niveles.append(nv)
            for it in its:
                if it.get("at") == "escena":  # toda la escena, desde el primer cuadro y sin fundido (también las cantadas)
                    self.tramos.append((sg["t0"], sg["t1"], False)); self.niveles.append(it.get("nivel", "bajita"))
                    continue
                t = t_de(it, fr.get(si, []), "fin")
                if t is None:
                    continue
                if it.get("nivel", "bajita") == "normal":
                    if on_seg:
                        a, _, f = self.tramos.pop(); self.niveles.pop()
                        self.tramos.append((a, t, f)); self.niveles.append(nv)
                    tema = None
                else:
                    tema = sg.get("theme"); nv = it.get("nivel", "bajita")
                    self.tramos.append((t, sg["t1"], True)); self.niveles.append(nv)
        self.activo = bool(self.tramos)
        self._cache = {}

    def nivel(self, t):
        for (a, b, f), nv in zip(self.tramos, self.niveles):
            if a <= t < b + 0.02:
                self._nv = nv
                return min(1.0, (t - a) / self.T_FUNDIDO) if f else 1.0
        return 0.0

    def mapa(self, a):
        nv = getattr(self, "_nv", "bajita")
        k = (round(a, 2), nv)
        if k not in self._cache:
            W, H = self.W, self.H
            w, h = 192, 108
            yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
            d = np.sqrt(((xx - w * 0.5) / (w * 0.62)) ** 2 + ((yy - h * 0.55) / (h * 0.75)) ** 2)
            f = np.clip(d, 0, 1) ** 1.4  # 0 en el centro, 1 en los bordes
            centro = np.array([238, 212, 178], np.float32)   # cálido (la lucecita)
            borde = np.array([118, 112, 178], np.float32)    # azul-violeta de noche
            if nv == "atardecer":  # tarde: todo más naranja y apenas más oscuro en los bordes
                centro = np.array([255, 238, 214], np.float32)
                borde = np.array([242, 184, 156], np.float32)
            m = centro * (1 - f[..., None]) + borde * f[..., None]
            m = 255 - (255 - m) * a
            mul = Image.fromarray(m.astype(np.uint8), "RGB").resize((W, H), Image.BILINEAR)
            # halo cálido suave (se suma con «screen»), más fuerte en el centro
            g = np.clip(1 - d, 0, 1) ** 2 * 22 * a
            scr = Image.fromarray(np.stack([g, g * 0.72, g * 0.35], -1).astype(np.uint8), "RGB").resize((W, H),
                                                                                                       Image.BILINEAR)
            if len(self._cache) > 40:
                self._cache.clear()
            self._cache[k] = (mul, scr)
        return self._cache[k]

    def aplicar(self, img, t):
        if not self.activo:
            return img
        a = self.nivel(t)
        if a <= 0:
            return img
        from PIL import ImageChops
        mul, scr = self.mapa(a)
        rgb = img.convert("RGB")
        rgb = ImageChops.screen(ImageChops.multiply(rgb, mul), scr)
        return rgb
