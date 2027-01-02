"""Bocas que siguen la voz de verdad (1/1/2027). Antes la boca se abría y cerraba con un ritmo fijo de 4 veces por segundo y parecía
fuera de sincronía. Ahora: (1) el tiempo de cada letra de la voz grabada sale del alineador de ElevenLabs (una sola vez por voz; queda en
labios.jsonl, en el repositorio); (2) cada letra tiene su boca: a grande, e/i estirada, o/u redonda, m/b/p cerrada; (3) entre letra y letra
la boca se mueve de a poco, y las aperturas intermedias se fabrican con los dos dibujos de siempre (boca cerrada y boca abierta).
Uso: poner(eventos) agrega ev["letras"]; boca(ev, t) → 0 o «1A3» (forma y nivel); sintetizar(im0, im1, «A3») → imagen."""
import hashlib
import json
import math
import os
import re
import subprocess
import tempfile
import unicodedata
import wave
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from PIL import Image

ARCH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "labios.jsonl")
NIV = 6          # niveles de apertura (1..NIV)
ADELANTO = 0.03  # la boca llega un poquito antes que el sonido, como en la vida
_DATOS = None
# apertura y forma de cada letra
VOC = {"a": (1.0, "A"), "e": (0.72, "E"), "i": (0.5, "E"), "o": (0.95, "O"), "u": (0.6, "O")}
CONS = {"m": 0.0, "b": 0.0, "p": 0.0, "v": 0.08, "f": 0.12, "h": None, "¡": None}


def _datos():
    global _DATOS
    if _DATOS is None:
        _DATOS = {}
        if os.path.exists(ARCH):
            for r in open(ARCH, encoding="utf-8"):
                if r.strip():
                    k, v = json.loads(r)
                    _DATOS[k] = v
    return _DATOS


def _pcm(a):
    a = np.asarray(a)
    return a.astype(np.int16) if a.dtype.kind == "i" else (np.clip(a, -1, 1) * 32767).astype(np.int16)


def clave(ev):
    p = _pcm(ev["a"])
    return hashlib.md5(p[::16].tobytes() + str(len(p)).encode() + ev["text"].encode()).hexdigest()[:16]


def _pedir(ev, sr):
    with tempfile.NamedTemporaryFile(suffix=".wav") as f:
        with wave.open(f.name, "wb") as w:
            w.setnchannels(1), w.setsampwidth(2), w.setframerate(sr)
            w.writeframes(_pcm(ev["a"]).tobytes())
        for _ in range(3):
            r = subprocess.run(["curl", "-s", "-m", "60", "-X", "POST", "https://api.elevenlabs.io/v1/forced-alignment", "-F", f"file=@{f.name}",
                                "--form-string", "text=" + ev["text"]], capture_output=True, text=True).stdout
            try:
                return [[c["text"], round(c["start"], 3), round(c["end"], 3)] for c in json.loads(r)["characters"]]
            except (ValueError, KeyError):
                continue
    return None


def poner(events, sr, pedir=None):
    """Agrega ev["letras"] = [[letra, inicio, fin], …] (segundos desde que empieza la frase). Las que faltan se piden una sola vez,
    salvo con BOMBOLIN_SOLO_CACHE. Las canciones ya traen ev["words"]."""
    d = _datos()
    pedir = not os.environ.get("BOMBOLIN_SOLO_CACHE") if pedir is None else pedir
    vs = [e for e in events if e.get("text") and not e.get("words") and len(e["a"]) > 0.15 * sr]
    ks = {id(e): clave(e) for e in vs}
    faltan = {ks[id(e)]: e for e in vs if ks[id(e)] not in d}
    if faltan and pedir:
        with ThreadPoolExecutor(5) as p:
            r = dict(zip(faltan, p.map(lambda e: _pedir(e, sr), faltan.values())))
        with open(ARCH, "a", encoding="utf-8") as f:
            for k, v in r.items():
                if v:
                    d[k] = v
                    f.write(json.dumps([k, v], ensure_ascii=False, separators=(",", ":")) + "\n")
        print(f"bocas: {sum(1 for v in r.values() if v)} voces alineadas, {sum(1 for v in r.values() if not v)} sin alinear", flush=True)
    for e in vs:
        if ks[id(e)] in d:
            e["letras"] = d[ks[id(e)]]
            e["pals"] = palabras(e)
    return events


def _letra(ch):
    return "".join(c for c in unicodedata.normalize("NFD", ch.lower()) if not unicodedata.combining(c))


def _reparte(txt, a, b):
    """Letras de una palabra repartidas en su tiempo: la vocal dura el doble que la consonante."""
    ls = [c for c in _letra(txt) if c.isalpha()]
    ps = [2.0 if c in VOC else 1.0 for c in ls]
    s, t, out = sum(ps) or 1, a, []
    for c, p in zip(ls, ps):
        out.append([c, t, t + (b - a) * p / s])
        t = out[-1][2]
    return out


def letras(ev):
    """[[letra, inicio, fin]] en segundos del video."""
    t0 = ev["t"]
    if ev.get("letras"):
        return [[c, a + t0, b + t0] for c, a, b in ev["letras"]]
    ws = ev.get("words")
    if ws:
        out = []
        for w, r in zip((ev.get("text") or "").split(), ws):
            out += _reparte(w, r[0], r[1])
        return out
    return None


def palabras(ev):
    """[(inicio, fin)] de cada palabra del texto (para efectos, números y acciones en una palabra)."""
    if ev.get("words"):
        return [(w[0], w[1]) for w in ev["words"]]
    ls = letras(ev)
    if not ls:
        return None
    out, cur = [], None
    for c, a, b in ls:
        if c.isspace():
            if cur:
                out.append(tuple(cur))
            cur = None
        elif c.isalnum():
            cur = [a, b] if cur is None else [cur[0], b]
    return out + ([tuple(cur)] if cur else [])


def _claves(ev, sr):
    """Puntos (tiempo, apertura, forma) de la frase; entre uno y otro la boca se mueve suave."""
    ls = letras(ev)
    if not ls:
        return None
    a = np.abs(_pcm(ev["a"]).astype(np.float32))
    n = max(1, int(sr * 0.02))
    env = a[:len(a) // n * n].reshape(-1, n).mean(1) if len(a) >= n else np.zeros(1)
    ref = float(np.percentile(env, 92)) or 1.0
    cant = bool(ev.get("words"))  # en las canciones el sonido de la frase puede traer música: no se usa la fuerza

    def fuerza(t0, t1):
        if cant:
            return 1.0
        i, j = int((t0 - ev["t"]) / 0.02), int((t1 - ev["t"]) / 0.02) + 1
        s = env[max(0, i):max(1, j)]
        return min(1.0, float(s.max()) / ref) if len(s) else 0.0
    ks, fin, forma = [], None, "A"
    for c, t0, t1 in ls:
        c = _letra(c)[:1]
        if not c.isalpha():
            continue
        if fin is not None and t0 - fin > 0.10:  # silencio entre palabras: se cierra
            ks += [(fin + 0.05, 0.0, forma), (t0 - 0.05, 0.0, forma)]
        elif fin is None:
            ks.append((t0 - 0.06, 0.0, forma))
        if c in VOC:
            ap, forma = VOC[c]
            if ks and len(ks) > 1 and ks[-1][1] > ap:
                pass
            ap *= 0.72 + 0.28 * fuerza(t0, t1)
            ks.append((t0 + 0.25 * (t1 - t0), ap, forma))
            if t1 - t0 > 0.14:  # vocal larga: se queda abierta, con un temblorcito de vida
                k = t0 + 0.14
                while k < t1 - 0.03:
                    ks.append((k, ap * (0.93 + 0.07 * math.cos(k * 17)), forma))
                    k += 0.09
                ks.append((t1, ap * 0.9, forma))
        elif CONS.get(c, 0.3) is not None:
            ks.append(((t0 + t1) / 2, CONS.get(c, 0.3), forma))
        fin = t1
    if fin is not None:
        ks.append((fin + 0.07, 0.0, forma))
    ks.sort(key=lambda k: k[0])
    return ks


def boca(ev, t, sr):
    """0 (cerrada) o «1» + forma + nivel, para el instante t del video; None si la frase no tiene tiempos."""
    if "_bk" not in ev:
        ev["_bk"] = _claves(ev, sr)
    ks = ev["_bk"]
    if not ks:
        return None
    t += ADELANTO
    if t <= ks[0][0] or t >= ks[-1][0]:
        return 0
    lo, hi = 0, len(ks) - 1
    while hi - lo > 1:
        m = (lo + hi) // 2
        lo, hi = (m, hi) if ks[m][0] <= t else (lo, m)
    (ta, aa, fa), (tb, ab, fb) = ks[lo], ks[hi]
    u = (t - ta) / max(1e-3, tb - ta)
    ap = aa + (ab - aa) * (0.5 - 0.5 * math.cos(math.pi * u))
    n = int(round(ap * NIV))
    return f"1{fa if u < 0.5 else fb}{n}" if n > 0 else 0


# ---------------------------------------------------------------- dibujo
VIRT = re.compile(r"_m1([AEO])(\d)")


def real(fname):
    """Nombre del archivo que existe detrás de una boca fabricada."""
    return VIRT.sub("_m1", fname)


def parche(im0, im1, cod):
    """(x, y, imagen, máscara): solo la zona de la boca. Boca de forma y nivel «cod» («A3») sobre la cara: piel sin boca + la boca abierta agrandada o achicada desde su centro."""
    import cv2
    f, n = cod[0], int(cod[1]) / NIV
    sx, sy = {"A": (0.72 + 0.28 * n, 0.12 + 0.95 * n), "E": (0.95 + 0.17 * n, 0.14 + 0.72 * n), "O": (0.42 + 0.30 * n, 0.25 + 1.0 * n)}[f]
    a0, a1 = np.asarray(im0.convert("RGBA")).astype(np.float32), np.asarray(im1.convert("RGBA")).astype(np.float32)
    p0, p1 = a0[..., :3] * a0[..., 3:] / 255, a1[..., :3] * a1[..., 3:] / 255
    dif = np.abs(p0 - p1).max(-1) + np.abs(a0[..., 3] - a1[..., 3])
    m = (dif > 24).astype(np.uint8)
    nc, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(m, np.ones((9, 9), np.uint8)))
    if nc < 2:
        return None
    k = 1 + int(np.argmax(st[1:, 4]))
    x, y, w, h = st[k][:4]
    if w * h > 0.022 * m.size and w > 2.6 * h or w * h > 0.07 * m.size:  # una mandíbula entera (Rosaura): abierta o cerrada, sin estirar
        return None
    pad = int(0.55 * max(w, h))
    X0, Y0, X1, Y1 = max(0, x - pad), max(0, y - pad), min(m.shape[1], x + w + pad), min(m.shape[0], y + h + pad)
    c0, c1, mm = a0[Y0:Y1, X0:X1], a1[Y0:Y1, X0:X1], (lab[Y0:Y1, X0:X1] == k) & (m[Y0:Y1, X0:X1] > 0)
    lum = lambda c: c[..., :3] @ np.array([.3, .59, .11], np.float32)  # noqa: E731
    l0, l1 = lum(c0), lum(c1)
    kr = np.ones((5, 5), np.uint8)
    sonrisa = mm & ((l0 < l1 - 14) | (l0 < 78) | ((np.ptp(c0[..., :3], -1) < 62) & (l0 > 135) & (l0 > l1 + 8)))   # la línea (y el dientito) de la cerrada
    abierta = cv2.morphologyEx((mm & ~(sonrisa & (l1 > l0 + 14) & (l1 > 95))).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    nn, lb, s2, _ = cv2.connectedComponentsWithStats(abierta)
    if nn < 2:
        return None
    j = 1 + int(np.argmax(s2[1:, 4]))
    boc = (lb == j).astype(np.uint8)
    cs, _ = cv2.findContours(boc, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)   # la boca llena, con dientes y lengua
    boc = cv2.drawContours(np.zeros_like(boc), [cv2.convexHull(np.vstack(cs))], -1, 1, -1)
    boc = cv2.morphologyEx(boc, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    ys, xs = np.nonzero(boc)
    if not len(xs):
        return None
    # si la «cerrada» ya es una boca entreabierta (sorpresa, risa, grito), se borra entera, con su lengua, y no solo lo oscuro
    yy, xx = np.nonzero(lab[Y0:Y1, X0:X1] == k)  # (marrón = boca abierta; la línea de la boca cerrada es azulada)
    caja = np.zeros_like(boc)
    caja[yy.min():yy.max() + 1, xx.min():xx.max() + 1] = 1
    os0 = cv2.morphologyEx(((l0 < 84) & (c0[..., 0] > c0[..., 2] + 8) & (c0[..., 3] > 30) & (caja > 0)).astype(np.uint8), cv2.MORPH_OPEN, kr)
    nn, lb, s2, _ = cv2.connectedComponentsWithStats(os0)
    if nn > 1:
        j = 1 + int(np.argmax(s2[1:, 4]))
        osc = (lb == j).astype(np.uint8)
        cs, _ = cv2.findContours(osc, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        hull = cv2.convexHull(np.vstack(cs))
        if s2[j, 4] > 0.6 * cv2.contourArea(hull) > 30 and s2[j, 3] > 0.45 * s2[j, 2]:
            r_, g_, b_ = c0[..., 0], c0[..., 1], c0[..., 2]
            lengua = (r_ > g_ + 60) & (b_ > g_ + 14) & (r_ > 150) & (cv2.dilate(osc, np.ones((3, 3), np.uint8), iterations=max(4, int(0.25 * s2[j, 3]))) > 0)
            cs, _ = cv2.findContours((osc | lengua.astype(np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            cs = [c for c in cs if cv2.contourArea(c) > 0.04 * s2[j, 4]] or cs
            hh = cv2.drawContours(np.zeros_like(boc), [cv2.convexHull(np.vstack(cs))], -1, 1, -1)
            if hh.sum() > 0.42 * boc.sum():  # risa, grito, «iih»: ya están bien abiertas; alternan sus dos dibujos
                return None
            sonrisa = sonrisa | (hh > 0)
        elif s2[j, 4] > 0.6 * cv2.contourArea(hull) > 0.3 * boc.sum():
            return None
    # piel: la cara cerrada sin su línea
    tapa = cv2.dilate(sonrisa.astype(np.uint8), kr, iterations=2)
    piel = c0.copy()
    opaco = c0[..., 3] > 250
    rgb = cv2.inpaint(c0[..., :3].astype(np.uint8), (tapa & opaco).astype(np.uint8), 9, cv2.INPAINT_TELEA).astype(np.float32)
    suave = cv2.GaussianBlur(tapa.astype(np.float32), (0, 0), 1.5)[..., None]
    piel[..., :3] = piel[..., :3] * (1 - suave) + rgb * suave
    ty = np.nonzero(tapa.any(1))[0]
    if not len(ty):  # no se encontró la línea de la boca cerrada: alternan sus dos dibujos (2/1: cortaba el render)
        return None
    y0_, y1_ = max(0, ty[0] - 3), min(len(tapa) - 1, ty[-1] + 3)
    op = c0[..., 3] > 128
    if (tapa.astype(bool) & ~op).any() and op[y0_].any() and op[y1_].any():  # de perfil la línea asoma fuera del cuerpo: se recompone el borde
        for lado in (1, -1):
            b = [np.nonzero(op[y])[0][-1 if lado > 0 else 0] for y in (y0_, y1_)]
            if (b[0] in (0, op.shape[1] - 1)) or (b[1] in (0, op.shape[1] - 1)):
                continue
            for y in range(y0_, y1_ + 1):
                xb = int(round(b[0] + (b[1] - b[0]) * (y - y0_) / max(1, y1_ - y0_))) + lado * 2
                fila = piel[y, xb + 1:] if lado > 0 else piel[y, :max(0, xb)]
                tp = tapa[y, xb + 1:] if lado > 0 else tapa[y, :max(0, xb)]
                fila[tp > 0] = 0
    # la boca, estirada desde su centro
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    M = np.array([[sx, 0, cx * (1 - sx)], [0, sy, cy * (1 - sy)]], np.float32)
    mk = cv2.GaussianBlur(boc.astype(np.float32), (0, 0), 1.0)
    H, W = boc.shape
    src = c1.copy()
    src[..., :3] *= 1.0
    fb = cv2.warpAffine(src[..., :3], M, (W, H), flags=cv2.INTER_AREA if sy < .7 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    ma = cv2.warpAffine(mk, M, (W, H), flags=cv2.INTER_LINEAR)[..., None] * (cv2.warpAffine(c1[..., 3], M, (W, H))[..., None] / 255)
    al = piel[..., 3:] / 255
    oa = ma + al * (1 - ma)
    col = (fb * ma + piel[..., :3] * al * (1 - ma)) / np.maximum(oa, 1e-4)
    zona = np.maximum(cv2.dilate(tapa, kr, iterations=2), (cv2.dilate(ma, kr) > 0.01).astype(np.uint8))
    zona = cv2.GaussianBlur(cv2.dilate(zona, kr).astype(np.float32), (0, 0), 1.5)
    yy, xx = np.nonzero(zona > 0.01)
    b = (slice(yy.min(), yy.max() + 1), slice(xx.min(), xx.max() + 1))
    im = Image.fromarray(np.concatenate([col, oa * 255], -1)[b].clip(0, 255).astype(np.uint8), "RGBA")
    return X0 + int(xx.min()), Y0 + int(yy.min()), im, Image.fromarray((zona[b] * 255).clip(0, 255).astype(np.uint8), "L")


def pegar(im, q):
    """La cara (con la boca cerrada) con el parche de boca puesto."""
    im = im.copy()
    if q is not None:
        im.paste(q[2], (q[0], q[1]), q[3])
    return im


def sintetizar(im0, im1, cod):
    q = parche(im0, im1, cod)
    return pegar(im0, q) if q is not None else im1 if int(cod[1]) >= 3 else im0


def girar(im, ang, centro):
    """Como Image.rotate alrededor de un punto, pero solo del recuadro con dibujo (mucho más rápido)."""
    b = im.getbbox()
    if not ang or b is None:
        return im
    m = 24 + int(abs(ang) / 57.3 * max(im.size))
    b = (max(0, b[0] - m), max(0, b[1] - m), min(im.width, b[2] + m), min(im.height, b[3] + m))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.paste(im.crop(b).rotate(ang, resample=Image.BICUBIC, center=(centro[0] - b[0], centro[1] - b[1])), b[:2])
    return out
