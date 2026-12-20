"""Trabajos con las manos (20/12, pedido del usuario: «decían amasar, estirar, la forma del hombrecito… y no se veía»).

Cuando un personaje HACE algo sobre un objeto (amasar, estirar con el rodillo, cortar con el molde, recortar con la
tijera, pintar, pegar, echar brillantina, mezclar, escribir, lavarse, colgar), se tienen que ver las tres cosas:

1. el cuerpo trabajando: los brazos (o la panza, la colita, las alas) van y vienen al ritmo del trabajo y el cuerpo
   se inclina hacia el objeto (acciones.py: tipos nuevos con «pulso»); los brazos de Bombolín y Abu apuntan a la
   herramienta, así la mano la sostiene de verdad;
2. la herramienta moviéndose SOBRE el objeto (el rodillo va y viene, la cuchara da vueltas, la tijera abre y cierra
   avanzando por el borde, el pincel hace trazos, el molde baja y aprieta);
3. el objeto cambiando: se aplasta en cada golpe (amasar) y pasa por etapas (bola → plana → con la forma), cada
   cambio justo en un golpe y tapado por un «pop» y una nubecita, nunca de golpe en medio de la nada;
   más las partículas del material (harina, brillantina, gotitas de pintura, recortes de papel, espuma, agua, vapor).

En la puesta en escena:

    masa = M("dough_ball", 0.3)          # el objeto del piso / de la mesa (un dict de mode="ground")
    *TRABAJO("ABU", "amasar", masa, frm=1, hasta=2,
             etapas=["dough_ball", "dough_flat"], fx="harina", herramienta=None)

TRABAJO devuelve la acción del personaje, la herramienta y las partículas; además le agrega al objeto sus etapas.
El objeto tiene que estar también en la puesta en escena (el mismo dict). Tipos: ver RITMO.
"""
import math
import random

from PIL import Image, ImageDraw

import acciones as AC

# tipo: (golpes por segundo, herramienta por defecto, cómo se aplasta el objeto en cada golpe (sx, sy), partículas)
RITMO = {
    "amasar":     (1.7, None,         (0.13, -0.17), None),
    "rodillo":    (1.1, "rollpin22",  (0.04, -0.06), None),
    "cortar":     (0.9, "cutter22",   (0.06, -0.09), None),   # molde: baja, aprieta y sube
    "recortar":   (2.6, "scissors24", (0.0, 0.0), "recortes"),  # tijera: abre y cierra avanzando por el borde
    "morder":     (2.2, None,         (0.03, -0.04), "recortes"),  # Toto recorta mordiendo (ñam, ñam)
    "pintar":     (2.0, "brush24",    (0.0, 0.0), "pintura"),
    "pegar":      (1.2, "glue24",     (0.02, -0.03), "gotas"),
    "brillantina": (2.4, "glitter24", (0.0, 0.0), "brillo"),
    "mezclar":    (1.3, "spoon22",    (0.02, -0.02), None),
    "escribir":   (3.0, "pencil24",   (0.0, 0.0), None),
    "frotar":     (3.6, None,         (0.0, 0.0), "espuma"),   # lavarse las manos
    "colgar":     (0.8, None,         (0.0, 0.0), "brillo"),   # colgar un adorno (estirarse hacia arriba)
    "atar":       (1.6, None,         (0.0, 0.0), None),       # atar una cinta / un moño
}
TIPOS = tuple(RITMO)


def TRABAJO(who, que, obj, frm, hasta=None, etapas=None, herramienta="def", fx="def", color=None, mostrar=True,
            sin_herramienta=False, desde=None):
    """Items de la puesta en escena para que who haga «que» sobre obj (un dict mode="ground" de la misma escena).
    etapas = sprites del objeto en orden (el primero antes de empezar, el último al terminar; los del medio
    aparecen en golpes repartidos en la ventana). color = color de la pintura o de los recortes."""
    hasta = frm if hasta is None else hasta
    spec = dict(que=que, who=who, frm=frm, hasta=hasta, etapas=list(etapas or []), color=color)
    obj["_trab"] = spec
    if mostrar:
        obj["mostrar"] = True
    out = [dict(mode="accion", who=who, que=que, frm=frm, hasta=hasta, hacia=obj.get("sp"), _trab=spec, _obj=obj)]
    h = RITMO[que][1] if herramienta == "def" else herramienta
    if h and not sin_herramienta:
        out.append(dict(mode="herramienta", sp=h, em="•", frm=frm, hasta=hasta + 1, _trab=spec, _obj=obj))
    p = RITMO[que][3] if fx == "def" else fx
    if p:
        out.append(dict(mode="particulas", tipo=p, frm=frm, hasta=hasta + 1, _trab=spec, _obj=obj, color=color,
                        desde=desde))
    return out


def ventana(spec, evs):
    w = AC.ventana(dict(frm=spec["frm"], hasta=spec["hasta"]), evs)
    return w


def pulso(que, t):
    """(p, n): p = cuánto está apretando ahora (0..1, con el golpe en 1), n = número de golpe."""
    f = RITMO[que][0]
    ph = t * f
    n = int(ph)
    u = ph - n
    # baja rápido (0..0,35), queda un instante abajo y sube lento: se lee como «apretar»
    if u < 0.35:
        p = math.sin(0.5 * math.pi * u / 0.35)
    elif u < 0.5:
        p = 1.0
    else:
        p = 1.0 - (u - 0.5) / 0.5
        p = p * p * (3 - 2 * p)
    return max(0.0, min(1.0, p)), n


def cambios(spec, ta, tb):
    """Instantes en que el objeto pasa a la etapa siguiente (en golpes: cuando p llega a 1)."""
    n = len(spec["etapas"]) - 1
    if n <= 0:
        return []
    f = RITMO[spec["que"]][0]
    out = []
    for i in range(n):
        t = ta + (tb - ta) * (i + 1) / (n + 1)
        k = round((t - ta) * f)  # golpe más cercano
        out.append(ta + (k + 0.4) / f)
    return out


def estado_obj(spec, evs, tt):
    """(sprite de la etapa, sx, sy, rot, pop) del objeto en tt. pop (0..1) = recién cambió (se infla un poquito)."""
    w = ventana(spec, evs)
    et = spec["etapas"]
    if w is None:
        return (et[0] if et else None), 1.0, 1.0, 0.0, 0.0
    ta, tb = w
    sp, pop = (et[0] if et else None), 0.0
    for i, tc in enumerate(cambios(spec, ta, tb)):
        if tt >= tc:
            sp = et[i + 1]
            pop = max(0.0, 1.0 - (tt - tc) / 0.35)
    if et and tt > tb:
        sp = et[-1]
    sx = sy = 1.0
    rot = 0.0
    if ta <= tt <= tb:
        p, _ = pulso(spec["que"], tt - ta)
        ax, ay = RITMO[spec["que"]][2]
        sx, sy = 1 + ax * p, 1 + ay * p
        if spec["que"] in ("mezclar", "recortar", "morder"):
            rot = 3.0 * math.sin((tt - ta) * 2 * math.pi * RITMO[spec["que"]][0])
    if pop > 0:
        s = 1 + 0.10 * math.sin(math.pi * pop)
        sx, sy = sx * s, sy * s
    return sp, sx, sy, rot, pop


def punto_herramienta(que, box, t, prog):
    """Dónde va la herramienta (x, y, giro) sobre el objeto. box = (u centro, y de arriba, ancho, alto) en la capa;
    t = segundos desde que empezó; prog = avance del trabajo (0..1)."""
    u, top, w, h = box
    f = RITMO[que][0]
    s = math.sin(2 * math.pi * f * t)
    p, _ = pulso(que, t)
    if que == "rodillo":
        return u + 0.32 * w * s, top + 0.05 * h, 0.0
    if que == "mezclar":
        a = 2 * math.pi * f * t
        return u + 0.22 * w * math.cos(a), top - 0.05 * h + 0.06 * w * math.sin(a), 18 + 12 * math.cos(a)
    if que == "cortar":
        return u, top - (1 - p) * 0.45 * h - 0.05 * h, 0.0
    if que == "recortar":
        return u - 0.45 * w + 0.9 * w * prog, top + 0.45 * h + 0.06 * h * s, 14 * s
    if que == "pintar":
        return u + 0.28 * w * s, top + 0.35 * h + 0.12 * h * math.cos(4 * math.pi * f * t), -28 + 8 * s
    if que == "escribir":
        return u - 0.3 * w + 0.6 * w * prog + 0.04 * w * s, top + 0.4 * h + 0.05 * h * math.cos(6 * math.pi * f * t), -35
    if que == "pegar":
        return u + 0.08 * w, top - 0.55 * h - 0.06 * h * p, 150.0
    if que == "brillantina":
        return u, top - 0.75 * h + 0.06 * h * s, 160 + 18 * s
    return u, top, 0.0


class Particulas:
    """Partículas deterministas (la misma semilla en cada cuadro: no titilan) que nacen en cada golpe."""

    COL = dict(harina=[(250, 250, 246)], brillo=[(255, 220, 60), (255, 120, 190), (120, 220, 255), (200, 255, 140)],
               pintura=[(240, 70, 80)], gotas=[(250, 250, 255)], recortes=[(250, 80, 80)], espuma=[(255, 255, 255)],
               agua=[(110, 190, 255)], vapor=[(255, 255, 255)], migas=[(196, 140, 70)],
               arcoiris=[(240, 70, 80), (255, 160, 50), (255, 220, 60), (90, 200, 100), (70, 150, 240), (160, 100, 230)])

    @staticmethod
    def dibujar(layer, tipo, origen, escala, t0s, tt, color=None, seed=0):
        """origen = (x, y) de donde salen; escala = alto del objeto en px; t0s = instantes de los golpes."""
        cols = [color] if color else Particulas.COL.get(tipo, [(255, 255, 255)])
        d = ImageDraw.Draw(layer, "RGBA")
        x0, y0 = origen
        vida = dict(harina=1.6, vapor=1.8, espuma=1.4, recortes=1.5).get(tipo, 1.0)
        for gi, tg in enumerate(t0s):
            age = tt - tg
            if age < 0 or age > vida:
                continue
            rnd = random.Random(seed * 1000 + gi)
            n = dict(harina=10, brillo=9, recortes=4, pintura=3, gotas=1, espuma=5, vapor=3, migas=5, agua=6,
                     arcoiris=8).get(tipo, 5)
            for j in range(n):
                vx = rnd.uniform(-1, 1)
                vy = rnd.uniform(-1.2, -0.3)
                a = max(0.0, 1 - age / vida)
                c = cols[j % len(cols)]
                if tipo == "harina":  # nubecitas blancas que se abren despacio y quedan flotando
                    r = escala * (0.05 + 0.10 * age) * rnd.uniform(0.7, 1.3)
                    x = x0 + vx * escala * 0.6 * (1 - math.exp(-3 * age))
                    y = y0 + vy * escala * 0.35 * (1 - math.exp(-3 * age)) + 0.05 * escala * age
                    d.ellipse([x - r, y - r, x + r, y + r], fill=c + (int(170 * a),))
                elif tipo in ("brillo",):  # estrellitas que caen girando
                    x = x0 + vx * escala * 0.35 + 0.05 * escala * math.sin(age * 9 + j)
                    y = y0 + escala * (0.1 + 0.9 * age) * rnd.uniform(0.6, 1.0)
                    r = escala * 0.025 * rnd.uniform(0.7, 1.4)
                    pts = [(x + (r if q % 2 == 0 else r * 0.4) * math.cos(age * 6 + q * math.pi / 4),
                            y + (r if q % 2 == 0 else r * 0.4) * math.sin(age * 6 + q * math.pi / 4)) for q in range(8)]
                    d.polygon(pts, fill=c + (int(255 * a),))
                elif tipo in ("recortes", "migas"):  # papelitos que caen balanceándose
                    x = x0 + vx * escala * 0.5 + 0.08 * escala * math.sin(age * 5 + j)
                    y = y0 + escala * (0.05 + 0.5 * age * age + 0.2 * age)
                    r = escala * (0.035 if tipo == "recortes" else 0.02)
                    ang = age * 7 + j
                    pts = [(x + r * math.cos(ang + q * math.pi / 2) * (1.6 if q % 2 else 0.7),
                            y + r * math.sin(ang + q * math.pi / 2) * (1.6 if q % 2 else 0.7)) for q in range(4)]
                    d.polygon(pts, fill=c + (int(255 * a),))
                elif tipo == "arcoiris":  # lluvia de colores (Lula pinta lloviendo): gotas de todos los colores
                    x = x0 + vx * escala * 0.45
                    y = y0 + escala * (0.05 + 2.6 * age * age)
                    r = escala * 0.035
                    d.ellipse([x - r * 0.7, y - r * 1.3, x + r * 0.7, y + r], fill=c + (int(240 * a),))
                elif tipo in ("pintura", "gotas", "agua"):  # gotitas que caen
                    x = x0 + vx * escala * 0.08
                    y = y0 + escala * (0.05 + 1.4 * age * age)
                    r = escala * (0.03 if tipo != "agua" else 0.02)
                    d.ellipse([x - r, y - r * 1.3, x + r, y + r], fill=c + (int(235 * a),))
                elif tipo in ("espuma", "vapor"):  # burbujas / vapor que sube
                    x = x0 + vx * escala * 0.3 + 0.05 * escala * math.sin(age * 4 + j)
                    y = y0 - escala * (0.1 + 0.5 * age)
                    r = escala * (0.035 + 0.04 * age) * rnd.uniform(0.7, 1.3)
                    if tipo == "espuma":
                        d.ellipse([x - r, y - r, x + r, y + r], fill=c + (int(150 * a),), outline=(200, 230, 255, int(220 * a)),
                                  width=max(1, int(r * 0.15)))
                    else:
                        d.ellipse([x - r, y - r, x + r, y + r], fill=c + (int(90 * a),))


def tool_img(prop_img, sp, alto_px, rot):
    e = prop_img(sp, h=max(12, int(alto_px)))
    if rot:
        e = e.rotate(rot, resample=Image.BICUBIC, expand=True)
    return e
