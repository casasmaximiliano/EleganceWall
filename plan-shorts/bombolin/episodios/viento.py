"""Plantas y palmeras que se mueven con el viento (25/12, pedido del usuario).

El escenario está renderizado una sola vez; con su profundidad se calcula en qué punto del mundo 3D está cada píxel y
se sabe cuáles son de una planta y a qué altura del piso. Esos píxeles se hamacan: nada en la base, más arriba más.
PLANTAS[tema] = [(x, y, radio, alto, vaivén en unidades del mundo)]. Los demás temas usan los «obstáculos» de la vista
que son plantas. No cuesta renders: se calcula una vez por vista y en cada cuadro solo se deforma el fondo.

2/1/2027: ráfagas que cruzan el lugar de izquierda a derecha (se ve venir el viento), hojitas que tiemblan y brillan cada una por su
lado, ondas de luz en el pasto y plantas que se sacuden cuando alguien las roza (roces())."""
import math
import os

import cv2
import numpy as np

_PALMAS = [(-8.4, 8.0, 1.25), (-12.4, 13.5, 1.5), (11.8, 9.6, 1.45), (7.2, 15.5, 1.25), (3.4, 20.5, 1.1), (15.5, 16, 1.5),
           (-15.5, 4.5, 1.4), (15.6, 2.6, 1.4), (-18.5, -3, 1.4), (18.5, -4, 1.4), (-20, 12, 1.6), (21, 11, 1.6)]
_BAJAS = [(-9.8, 4.6, 1.5), (-6.9, 11.4, 1.3), (9.7, 8.6, 1.5), (12.2, 4.6, 1.4), (3.4, 11.5, 1.2), (-11.8, 0.4, 1.3), (12.0, -0.6, 1.2),
          (-14.5, 9, 1.6), (15, 8, 1.6), (-15, -4, 1.4), (15.5, -5, 1.4), (0.6, 21, 1.2), (-10.6, 6.6, 1.25), (10.6, 11.0, 1.4),
          (-7.6, 14.6, 1.3), (13.4, 6.4, 1.3), (-13, -2.2, 1.2), (13.6, 1.6, 1.1), (5.4, 18.5, 1.3)]
_FLORES = [(-7.4, 0.2), (-10.2, 3.0), (9.2, -0.6), (-4.4, 6.2), (1.6, 9.2), (11.4, 2.2), (-5.6, 9.2), (6.8, 9.2), (-13.5, 2), (14, -2.5)]
VALLE = [(x, y, 3.6 * s, 4.4 * s, 0.17 * s) for x, y, s in _PALMAS] + [(x, y, 1.1 * s, 1.0 * s, 0.07 * s) for x, y, s in _BAJAS] + \
        [(x, y, 1.3, 0.75, 0.085) for x, y in _FLORES] + [(-5.6, 3.1, 1.7, 1.5, 0.035)]
_A = lambda L: [(x, y, 2.2 * s, 3.6 * s, 0.07 * s) for x, y, s in L]  # árboles: se hamaca la copa  # noqa: E731
_J = lambda L, h=1.0, m=0.05: [(x, y, 1.35, h, m) for x, y in L]  # arbustos, canteros y helechos  # noqa: E731
JARDIN = _A([(-7, 7, 1.35), (7.4, 9.4, 1.4), (-11.5, 13.6, 1.5), (12, 15.5, 1.4), (-8.5, 21, 1.4), (9.5, 22.5, 1.4), (-15.5, 3, 1.5), (15.5, 3, 1.5)]) + \
    _J([(-4.9, 0), (5.2, -0.9), (-7.6, 2.4), (8, 1.6), (-2.9, 5.6), (3.7, 6.9), (-11.2, 6.6), (12.4, 7), (-1.4, 10.4), (5, 13.2), (-9.3, 17.1)], 0.7, 0.06) + \
    _J([(-5.5, 3.5), (5.6, 4.2), (-9.5, 4), (-8.5, 10)], 1.1, 0.03)
PLAZA = _A([(-10.6, 8.6, 1.5), (10.8, 8.8, 1.55), (-13.5, 3, 1.45), (13.6, 2.6, 1.4), (-6.5, 13.6, 1.35), (7.6, 13.4, 1.3)]) + _J([(-11.2, 0.6), (-8.6, 10.2), (11.6, 0.4), (0.2, 10.2), (7.8, 9.9)], 0.7, 0.06)
BOSQUE = [(x, y, 2.6 * s, 6.4 * s, 0.08 * s) for x, y, s in [(3, 12.5, 1.15), (10.8, 11.5, 1.35), (-10.8, 11.5, 1.45), (-11.6, 4, 1.25), (12.6, 4.4, 1.3)]] + \
    _J([(-9.6, 6.6), (-7.9, 5.2), (0.6, 11), (4.4, 10.4), (9.4, 9.8), (12, 1), (5.9, 1.9), (-5.6, 2.6), (6.8, -1.6), (-0.6, 7.4)], 0.8, 0.06)
PLAYA = [(x, y, 3.4 * s, 4.4 * s, 0.16 * s) for x, y, s in [(-12.4, 8.4, 1.35), (11.8, 9.6, 1.3), (-7, 9, 1.05), (13.6, 3, 1.4), (-14.2, 1.6, 1.45)]]
# agua que se mueve: (x, y, z) del mundo -> ¿es agua?
AGUA = {"playa": lambda x, y, z: (y > 9.4 + 0.7 * np.sin(x * 0.22 + 0.6) + 0.35 * np.sin(x * 0.61) - 0.1) & (z < 0.2) & (y < 58),
        "meadow": lambda x, y, z: (((x + 6) / 3.5) ** 2 + ((y - 16) / 1.95) ** 2 < 1) & (z < 0.12)}
AGUA["night"] = AGUA["meadow"]
AGUA["noche_playa"] = AGUA["playa"]
PLANTAS = {"meadow": JARDIN, "night": JARDIN, "plaza": PLAZA, "bosque": BOSQUE, "noche_bosque": BOSQUE, "playa": PLAYA, "noche_playa": PLAYA, "noche_plaza": PLAZA, "valle_dinos": VALLE, "valle_tarde": VALLE, "valle_noche": VALLE}
DESIERTO = [(x, y, 3.4 * s, 4.4 * s, 0.13 * s) for x, y, s in [(-6.5, 4.5, 1.28), (6.5, 11.7, 1.15), (9.5, 12.5, 1.45), (12.2, 11.0, 1.2), (13.5, 8.0, 0.95), (-15.5, 3.0, 1.35), (17.0, 2.0, 1.4)]]
for _t in ("desierto", "desierto_seco", "noche_desierto", "noche_desierto_seco"):
    PLANTAS[_t] = DESIERTO
    if not _t.endswith("seco"):
        AGUA[_t] = lambda x, y, z: ((x - 9.0) ** 2 + (y - 8.0) ** 2 < 2.0 ** 2) & (z < 0.15)
NOMBRES = ("arbusto", "helecho", "planta", "flor", "palmera", "pino", "arbol", "árbol", "maceta", "junco")


def _lista(V, theme):
    if theme in PLANTAS:
        return PLANTAS[theme]
    out = []
    import hogar
    if theme in hogar.CASAS:  # adentro no hay viento (y la maceta deformaba los ladrillos de al lado)
        return out
    for o in (getattr(V, "cfg", None) or {}).get("obstaculos", []) or []:
        if any(n in o.get("nombre", "") for n in NOMBRES) and "navidad" not in o.get("nombre", ""):
            h = o.get("alto") or 1.2
            out.append((o["c"][0], o["c"][1], 1.3 * o["r"], h, 0.035 * h))
    return out


DIA = {"night": "meadow", "noche_bosque": "bosque", "noche_plaza": "plaza", "noche_playa": "playa", "valle_noche": "valle_dinos", "valle_tarde": "valle_dinos",
       "noche_desierto": "desierto", "noche_desierto_seco": "desierto", "desierto_seco": "desierto"}


def _relleno(a, m, ks):
    """Los colores de m se extienden hacia afuera (para que al correrse algo nunca aparezca lo que no es)."""
    f = m.astype(np.float32)
    out, tiene = a.copy(), m.copy()
    for s_ in (1.5, 4, 10, 26):
        k = int(max(1, s_ * ks // 4))  # las manchas anchas se calculan en chico: mismo resultado, mucho menos tiempo
        h, w = f.shape
        ac = cv2.resize(a * f[..., None], (w // k, h // k), interpolation=cv2.INTER_AREA)
        fc = cv2.resize(f, (w // k, h // k), interpolation=cv2.INTER_AREA)
        num, den = (cv2.resize(cv2.GaussianBlur(q, (0, 0), s_ * ks / k), (w, h), interpolation=cv2.INTER_LINEAR) for q in (ac, fc))
        nue = ~tiene & (den > 0.03)
        out[nue] = (num[nue] / den[nue][:, None])
        tiene |= nue
    return out


def campos(V, theme, W, H, ox, D, big=None):
    """Lo fijo de la vista, o None si no hay plantas. Tres capas (2/1/2027): lo de atrás (quieto), las plantas (se mueven) y lo que está
    delante de ellas (quieto). Antes se deformaba todo junto y los postes y las casas de al lado se doblaban como goma."""
    pl = _lista(V, theme)
    if not pl:
        return None
    q = 2
    w, h = W // q, H // q
    d = np.asarray(D)[::q, ::q][:h, :w].astype(np.float32)
    h, w = d.shape
    s, x0, y0 = V.mapping(W, H, ox)
    u = (np.arange(w, dtype=np.float32) * q - x0) / s
    v = (np.arange(h, dtype=np.float32) * q - y0) / s
    a, b = np.meshgrid((u - V.cxv) / V.fv, -(v - V.cyv) / V.fv)
    vale = np.isfinite(d) & (d < 60)
    z = np.where(vale, d, 60.0).astype(np.float32)
    X, Y, Z = (np.float32(V.loc[i]) + z * (np.float32(V.fwd[i]) + a * np.float32(V.right[i]) + b * np.float32(V.up[i])) for i in range(3))
    alto = Z - V.piso
    # de qué color es de día cada cosa (de noche todo es azul): separa la copa de lo que la cruza (postes, techos)
    dia = V.base.replace("/" + theme + "_", "/" + DIA.get(theme, theme) + "_") + ".png"
    from PIL import Image
    c = np.asarray((Image.open(dia).convert("RGB").resize((round(V.Wv * s / q), round(V.Hv * s / q))) if os.path.exists(dia) else big.resize((w, h))))
    X0, Y0 = int(round(-x0 / q)), int(round(-y0 / q))
    c = c[max(0, Y0):max(0, Y0) + h, max(0, X0):max(0, X0) + w].astype(np.float32)
    if c.shape[:2] != (h, w):
        c = cv2.resize(c, (w, h))
    R, G, B = c[..., 0], c[..., 1], c[..., 2]
    verde = (G > 1.04 * R) & (G > 1.12 * B)
    tronco = (R > 1.12 * G) & (G > 1.05 * B) & (R < 205) & (R < 2.3 * B)
    azul = (B > 1.12 * R) & (B > G)
    for fx, fy, fr in FIJOS.get(DIA.get(theme, theme), ()):  # cosas clavadas dentro de la copa de un árbol (la casita del pájaro)
        vale = vale & (np.hypot(X - fx, Y - fy) > fr)
    amp, fase = np.zeros(d.shape, np.float32), np.zeros(d.shape, np.float32)
    cual, copa = np.full(d.shape, -1, np.int16), np.zeros(d.shape, np.float32)
    k9 = np.ones((9, 9), np.uint8)
    for k, (x, y, r, hh, m) in enumerate(pl):
        rr = np.hypot(X - x, Y - y) / r
        es = vale & (rr < 1.25) & (alto > 0.04 * hh)
        if not es.any():
            continue
        if hh > 2:  # árbol o palmera: la copa es lo verde y lo chiquito que tiene adentro (manzanas); un poste o un techo no
            ve = (es & (verde | (tronco & (rr < 0.45)) | (rr < 0.28))).astype(np.uint8)
            n, lab, st, _ = cv2.connectedComponentsWithStats((es & (ve == 0)).astype(np.uint8), connectivity=4)
            lim = (0.55 * V.fv * s / max(1.0, float(np.median(z[es]))) / q) ** 2
            chico = np.zeros(n, bool)
            chico[1:] = st[1:, cv2.CC_STAT_AREA] < lim
            es &= (ve > 0) | (chico[lab] & ~azul & (cv2.blur(ve.astype(np.float32), (21, 21)) > 0.28))
        w_ = es * np.clip((1.25 - rr) / 0.35, 0, 1) * np.clip((alto - 0.04 * hh) / (0.96 * hh), 0, 1.25) ** 1.5 * m * FUERZA * V.fv * s / z
        gana = es & (w_ >= amp)
        amp = np.where(gana, w_, amp).astype(np.float32)
        fase = np.where(gana, k * 1.9 + 1.4 * rr, fase).astype(np.float32)
        cual[gana] = k
        copa = np.where(gana, np.clip((alto - 0.25 * hh) / (0.3 * hh), 0, 1) * np.clip((1.25 - rr) / 0.35, 0, 1), copa).astype(np.float32)
    es = cual >= 0
    agua = AGUA[theme](X, Y, alto) & vale & ~es if theme in AGUA else np.zeros(d.shape, bool)
    if not es.any() and not agua.any():
        return None
    g = lambda m_, s_: cv2.GaussianBlur(m_.astype(np.float32), (0, 0), s_ * 2 / q)  # noqa: E731

    def fuera(m_, mas, s_):  # el campo sigue suave más allá de la planta
        p_ = np.maximum(g(mas, s_), 1e-3)
        return (g(m_ * mas, s_) / p_ * np.clip(4 * p_, 0, 1)).astype(np.float32)
    co, si = amp * np.cos(fase), amp * np.sin(fase)
    co2, si2 = 0.4 * amp * np.cos(2.3 * fase), 0.4 * amp * np.sin(2.3 * fase)
    sg = 0.0030 * W
    F = np.dstack([fuera(f, es, sg) for f in (co, si, co2, si2)])
    pu = np.where(vale, V.fv * s / z, 0).astype(np.float32)
    # hojitas: cada zona de una hoja de ancho tiembla a su tiempo, siempre mucho menos que su tamaño para que no se pliegue
    rn = np.random.default_rng(7)
    capas, pesos = np.zeros(d.shape, np.float32), np.zeros(d.shape, np.float32)
    for hoja in (4.0, 8.0, 16.0):
        r_ = cv2.GaussianBlur(rn.normal(size=d.shape).astype(np.float32), (0, 0), hoja * W / 1920 * 2 / q)
        w_ = np.exp(-(np.log(np.maximum(pu * 0.16, 1.0) / (hoja * W / 1920 * 2)) / 0.5) ** 2)
        capas, pesos = capas + w_ * r_ / r_.std(), pesos + w_
    hojas = capas / np.maximum(pesos, 1e-3)
    fruta = es & ~verde & (amp > 0)
    tiemb = g(np.clip(pu * 0.008, 0, 1.2 * W / 1920) * copa * (es & ~(cv2.dilate(fruta.astype(np.uint8), k9) > 0)), 2.0)
    wa = np.minimum(0.10 * pu, 5.0 * W / 1920) * agua
    fa = 1.3 * Y + 0.5 * X
    A = np.dstack([fuera(f, agua, sg) for f in (wa * np.cos(fa), wa * np.sin(fa))]) if agua.any() else None
    pasto = g(verde & vale & (alto < 0.25) & (d < 45) & ~es, 3.0) * np.clip((45 - z) / 25, 0, 1)
    # las capas, a la resolución del fondo armado
    im = np.asarray(big.convert("RGB")).astype(np.float32)
    Hb, Wb = im.shape[:2]
    ks = Wb / W
    gr = lambda m_: cv2.resize(m_.astype(np.float32), (Wb, Hb), interpolation=cv2.INTER_LINEAR)  # noqa: E731
    k_ = int(round(9 * W / 1920 * 2 / q)) | 1
    zp = cv2.dilate(np.where(es, z, 0).astype(np.float32), np.ones((2 * k_ + 1,) * 2, np.uint8))
    delante = ~es & vale & (zp > 0) & (z < zp - 0.05)  # cerca de una planta y más adelante que ella
    alfa = gr(es)
    pura, resto, front = alfa > 0.98, alfa < 0.02, gr(delante)
    r1 = np.ones((3, 3), np.uint8)
    n_ = max(1, int(round(1.3 * ks * W / 1920 * 2 / q)))
    pura = cv2.erode(pura.astype(np.uint8), r1, iterations=n_) > 0
    # el color del fondo se volvió a renderizar con hojas nuevas y la profundidad es la de antes: el borde real se busca por color, no por profundidad
    cerca = cv2.dilate((alfa > 0.5).astype(np.uint8), np.ones((2 * int(9 * ks * W / 1920) + 1,) * 2, np.uint8)) > 0
    atras = cv2.erode((resto & (front < 0.02)).astype(np.uint8), r1, iterations=n_) > 0
    quieto = atras & ~cerca
    atras = quieto | (atras & (cv2.erode((resto & ~cerca).astype(np.uint8), r1) > 0))
    T_, B_ = _relleno(im, pura, ks), _relleno(im, atras, ks)
    # borde fino: cuánto de planta y cuánto de fondo tiene cada píxel, según su color (la profundidad viene serruchada)
    dif = T_ - B_
    n2 = (dif ** 2).sum(-1)
    ac = np.clip(((im - B_) * dif).sum(-1) / np.maximum(n2, 1), 0, 1)
    banda = ~pura & ~atras & (n2 > 900)
    ac = np.clip((ac - 0.30) / 0.45, 0, 1)
    alfa = np.where(banda, ac * ac * (3 - 2 * ac), alfa)
    alfa[atras] = 0
    # detrás de un poste la planta sigue: se completa con lo que se ve a los costados
    fr_ = cv2.dilate((front > 0.02).astype(np.uint8), r1, iterations=n_) > 0
    alfa = np.where(fr_, _relleno(np.dstack([alfa] * 3).astype(np.float32), ~fr_, ks)[..., 0], alfa).astype(np.float32)
    return dict(F=F, A=A, x=X, y=Y, hojas=(hojas * 2.2).astype(np.float32), tiemb=tiemb, copa=g(copa * es, 1.5), pasto=pasto.astype(np.float32), cual=cual, pl=pl,
                planta=T_.clip(0, 255).astype(np.uint8), atras=B_.clip(0, 255).astype(np.uint8), ks=ks,
                alfa=(255 * cv2.GaussianBlur(alfa, (0, 0), 0.6)).astype(np.uint8), hay=bool(es.any()),
                toca=(255 * np.clip(cv2.GaussianBlur((cv2.dilate((alfa > 0.02).astype(np.uint8), np.ones((int(22 * ks * W / 1920) | 1,) * 2, np.uint8)) > 0).astype(np.float32), (0, 0), 1.5)
                                    * (1 - np.clip(1.15 * front, 0, 1)), 0, 1)).astype(np.uint8))


FUERZA = 1.5
FIJOS = {"meadow": [(6.0, 7.6, 0.62), (-6.0, 16.0, 4.2)]}


def rafaga(x, y, tt):
    """Cuánto sopla en (x, y): una ráfaga que cruza de izquierda a derecha cada unos 7 s, sobre una brisa."""
    o = np.maximum(0, np.sin(0.16 * x + 0.05 * y - 0.88 * tt)) ** 3
    return 0.62 + 0.85 * o + 0.12 * np.sin(0.33 * tt + 0.8)


def lista_roces(pl, esc):
    """[(t, planta, quién)] de toda la escena: cada vez que alguien que camina o salta roza una planta. La usan el dibujo y el sonido."""
    out, ult = [], {}
    for who, tr in esc.tracks.items():
        if who in ("LULA",) or not tr["segs"]:
            continue
        t, fin = tr["segs"][0]["t0"], max(s_["t1"] for s_ in tr["segs"])
        while t < fin:
            x, y, vel = esc._track_raw(who, t)[:3]
            if vel > 0.2:
                for k, (px, py, r, hh, m) in enumerate(pl):
                    if hh > 0.4 and math.hypot(x - px, y - py) < 0.62 * r + 0.25 and t - ult.get(k, -9) > 0.9:
                        ult[k] = t
                        out.append((t, k, who))
            t += 0.1
    return sorted(out)


def soplar(im, C, win, W, H, tt, sacude=()):
    """El cuadro del fondo (numpy h×w×3, ya recortado a la ventana win) con el viento del instante tt. sacude: [(planta, segundos desde el roce)]."""
    F = C["F"]
    x0, y0, x1, y1 = win
    fh, fw = F.shape[:2]
    kx, ky, zx, zy = fw / W, fh / H, (x1 - x0) / W, (y1 - y0) / H
    M = np.float32([[zx * kx, 0, x0 * kx], [0, zy * ky, y0 * ky]])
    c = [math.sin(1.25 * tt), math.cos(1.25 * tt), math.sin(2.9 * tt), math.cos(2.9 * tt)]
    raf = rafaga(C["x"], C["y"], tt).astype(np.float32)
    fl = cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP
    wa = lambda m_: cv2.warpAffine(m_.astype(np.float32), M, (W, H), flags=fl, borderMode=cv2.BORDER_REPLICATE)  # noqa: E731
    gx, gy = _grilla(W, H)
    f_ = 1 + 1.3 * (raf - 0.62)  # las hojas tiemblan más con la ráfaga
    if C["A"] is not None:  # el agua: vaivén corto
        A = C["A"]
        da, ea = A[..., 0] * c[0] + A[..., 1] * c[1], 0.25 * (A[..., 0] * c[1] - A[..., 1] * c[0])
        im = cv2.remap(im, gx - wa(da) / zx, gy - wa(ea) / zy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if C["hay"]:
        am = np.hypot(F[..., 0], F[..., 1])
        d = (F[..., 0] * c[0] + F[..., 1] * c[1] + F[..., 2] * c[2] + F[..., 3] * c[3]) * raf + 0.55 * am * (raf - 0.62)  # la ráfaga empuja la copa
        e = 0.25 * (F[..., 0] * c[1] - F[..., 1] * c[0]) * raf
        d = d + C["tiemb"] * f_ * np.sin(6.3 * tt + C["hojas"])
        e = e + 0.8 * C["tiemb"] * f_ * np.cos(5.3 * tt + 1.7 * C["hojas"])
        for k, t_ in sacude:
            g = cv2.GaussianBlur((C["cual"] == k).astype(np.float32), (0, 0), 2.5)
            q = math.exp(-2.6 * t_) * min(1, t_ / 0.06)
            d = d + g * q * (1.6 * am + 2.4 * C["copa"]) * math.sin(19 * t_)
            e = e + g * q * 0.9 * C["copa"] * np.sin(23 * t_ + C["hojas"])
        ks = C["ks"]
        mx, my = ((x0 + gx * zx - wa(d)) * ks).astype(np.float32), ((y0 + gy * zy - wa(e)) * ks).astype(np.float32)
        al = cv2.remap(C["alfa"], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        pl = cv2.remap(C["planta"], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        Mb = np.float32([[zx * ks, 0, x0 * ks], [0, zy * ks, y0 * ks]])
        at, to = (cv2.warpAffine(m_, Mb, (W, H), flags=fl, borderMode=cv2.BORDER_REPLICATE) for m_ in (C["atras"], C["toca"]))
        if C["A"] is not None:  # detrás de la planta puede haber agua, que ya se movió
            at = np.where((cv2.warpAffine(C["alfa"], Mb, (W, H), flags=fl) < 3)[..., None], im, at)
        mez = lambda a_, b_, m_: cv2.blendLinear(a_, b_, 1 - m_, m_)  # noqa: E731
        k255 = np.float32(1 / 255)
        im = mez(im, mez(at, pl, al * k255), to * k255)
    # luz: las hojas que se dan vuelta brillan, y por el pasto pasan ondas claras con la ráfaga
    lu = 0.075 * C["copa"] * f_ * np.maximum(0, np.sin(2.6 * tt + 1.3 * C["hojas"])) ** 2
    fa = 0.9 * C["x"] + 0.35 * C["y"] + 0.9 * np.sin(0.55 * C["y"] + 0.3 * C["x"]) - 2.6 * tt
    lu = lu + C["pasto"] * (raf - 0.5) * 0.085 * (np.maximum(0, np.sin(fa)) ** 2 - 0.35)
    gan = 1 + wa(lu)
    return cv2.multiply(im, cv2.merge([gan, gan, gan * 0.6 + 0.4]), dtype=cv2.CV_8U)


_G = {}


def _grilla(W, H):
    if (W, H) not in _G:
        _G[(W, H)] = tuple(m.astype(np.float32) for m in np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)))
    return _G[(W, H)]
