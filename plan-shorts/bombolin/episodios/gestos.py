"""El cuerpo habla con la voz (1/1/2027). Antes, al hablar, brazos y cabeza iban y venían con un vaivén fijo, como un robot. Ahora cada
palabra importante tiene su golpe de brazo, cabeza y cuerpo en el instante en que suena (labios.py), y algunas tienen su gesto:
«no» (niega), «sí» (asiente), «hola/chau» (saluda), «gigante» (abre los brazos), «arriba/cielo» (mira arriba), «mira/ahí» (muestra),
una pregunta (ladea la cabeza y la deja así). gesto(ev, t, i) → dict de sumas, o None si la voz no tiene tiempos."""
import math
import re
import unicodedata

CHICAS = set("a al ante con contra de del desde el ella en entre es esa ese eso esta este esto la las le les lo los me mi mis muy nos o para pero por que se "
             "ser si sin sobre son su sus te tu tus un una uno unos ya y yo mas".split())
NO = {"no", "nunca", "nada", "ningun", "ninguno", "ninguna", "nadie", "tampoco"}
SI = {"si", "siii", "sip", "claro", "listo", "listos", "bueno", "dale", "bravo", "gracias"}
HOLA = {"hola", "chau", "adios", "bienvenidos", "bienvenido", "bienvenida"}
GRANDE = {"gigante", "gigantes", "enorme", "enormes", "grande", "grandes", "inmenso", "todos", "todas", "todo", "muchisimo", "muchisimos", "mil", "cien", "montaña"}
ARRIBA = {"arriba", "cielo", "alto", "altisimo", "sube", "subo", "suben", "estrella", "estrellas", "luna", "sol", "volar", "nube", "nubes"}
ABAJO = {"abajo", "suelo", "piso", "huella", "huellas", "huellitas", "chiquito", "chiquitito", "cayo", "cae"}
MIRA = {"mira", "miren", "ahi", "alla", "aqui", "aca", "alli", "ven", "vengan", "vamos"}


def _n(w):
    w = unicodedata.normalize("NFD", w.lower().replace("ñ", "\u0001"))
    w = "".join(c for c in w if not unicodedata.combining(c)).replace("\u0001", "ñ")
    return re.sub(r"[^a-zñ]", "", w)


def _golpes(ev):
    if "_gp" in ev:
        return ev["_gp"]
    ps = ev.get("words") or ev.get("pals")
    ev["_gp"] = None
    if not ps:
        return None
    ws = [w for w in (ev.get("text") or "").split() if re.search(r"\w", w)]
    out, ult, lado = [], -9.0, 0
    for n_, (w, p) in enumerate(zip(ws, ps)):
        q = _n(w)
        if q == "claro" and [_n(x) for x in ws[n_ + 1:n_ + 3]] == ["que", "no"]:  # «¡Claro que no!» no asiente
            continue
        sg = ("no" if q in NO else "si" if q in SI or re.match(r"^si+$", q) and "í" in w.lower() else "hola" if q in HOLA else "grande" if q in GRANDE else
              "arriba" if q in ARRIBA else "abajo" if q in ABAJO else "mira" if q in MIRA else None)
        if q == "si" and "í" not in w.lower() and "Í" not in w:
            sg = None
        fuerte = w.isupper() and len(q) > 2 or "!" in w
        if sg is None and (q in CHICAS or len(q) < 3):
            continue
        if sg is None and p[0] - ult < 0.34:  # no más de tres golpes por segundo
            continue
        out.append((p[0], p[1], sg, 1.25 if fuerte else 1.0, lado))
        ult, lado = p[0], lado + 1
    ev["_gp"] = (out, ps[-1][1], "?" in (ev.get("text") or ""), ps)
    return ev["_gp"]


def _camp(u):
    """Golpe: sube rápido (0,10 s) y baja suave (0,45 s)."""
    if u < -0.06 or u > 0.55:
        return 0.0
    if u < 0.06:
        v = (u + 0.06) / 0.12
        return v * v * (3 - 2 * v)
    v = 1 - (u - 0.06) / 0.49
    return v * v * (3 - 2 * v)


def _vent(t, a, b, e=0.14):
    x = min((t - a) / e, (b - t) / e)
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def gesto(ev, t, i=0):
    """Sumas para quien habla: ra, rb (brazos, grados hacia arriba), head, gx, gy (mirada; w_g = cuánto manda), tilt, sq (estirón), dy (salto, alto 1)."""
    g = _golpes(ev) if ev else None
    if not g:
        return None
    gs, fin, preg, ps = g
    o = dict(ra=6.0, rb=6.0, head=0.0, gx=0.0, gy=0.0, wg=0.0, tilt=0.0, sq=0.0, dy=0.0, saluda=0.0)
    s0 = 1 if (i + int(ev["t"] * 3)) % 2 else -1
    for a, b, sg, f, l_ in gs:
        if t < a - 0.2 or t > b + 1.0:
            continue
        k = _camp(t - a) * f
        lado = s0 * (1 if l_ % 2 else -1)
        o["ra"] += k * (30 if lado > 0 else 10)
        o["rb"] += k * (30 if lado < 0 else 10)
        o["head"] += k * 5.0 * lado
        o["sq"] += 0.030 * k - 0.022 * _camp(t - a + 0.12) * f  # se junta apenas antes y se estira en la palabra
        o["dy"] += 0.014 * k
        if sg == "no":
            w = _vent(t, a - 0.05, max(b, a + 0.55) + 0.15)
            x = math.sin(2 * math.pi * 2.3 * (t - a))
            o["gx"], o["wg"] = o["gx"] + 0.8 * x * w, max(o["wg"], w)
            o["tilt"] += 4.5 * x * w
            o["head"] += 7 * x * w
        elif sg == "si":
            w = _vent(t, a - 0.05, a + 0.75)
            x = 0.5 - 0.5 * math.cos(2 * math.pi * 2.7 * (t - a))
            o["sq"] -= 0.045 * x * w
            o["gy"], o["wg"] = o["gy"] + 0.55 * x * w, max(o["wg"], 0.7 * w)
        elif sg == "hola":
            w = _vent(t, a - 0.1, max(b, a + 1.0) + 0.3, 0.2)
            o["saluda"] = max(o["saluda"], w)
            o["tilt"] += 3.5 * math.sin(2 * math.pi * 1.6 * (t - a)) * w
        elif sg == "grande":
            w = _vent(t, a - 0.08, max(b, a + 0.5) + 0.3, 0.16)
            o["ra"] += 55 * w
            o["rb"] += 55 * w
            o["sq"] += 0.03 * w
        elif sg in ("arriba", "abajo"):
            w = _vent(t, a - 0.15, max(b, a + 0.5) + 0.35, 0.16)
            o["gy"], o["wg"] = o["gy"] + (-1.0 if sg == "arriba" else 0.9) * w, max(o["wg"], 0.85 * w)
            if sg == "arriba":
                o["rb" if lado > 0 else "ra"] += 60 * w
        elif sg == "mira":
            w = _vent(t, a - 0.08, max(b, a + 0.4) + 0.35, 0.16)
            o["rb" if lado > 0 else "ra"] += 48 * w
    if preg:  # la cabeza queda ladeada desde la última palabra importante
        w = _vent(t, max(ev["t"], fin - 0.7), fin + 0.45, 0.25)
        o["head"] += 9 * s0 * w
        o["tilt"] += 2.0 * s0 * w
        o["ra"] += 16 * w
        o["rb"] += 16 * w
    o["ra"], o["rb"] = min(o["ra"], 105), min(o["rb"], 105)
    return o
