"""Plantas y palmeras que se mueven con el viento (25/12, pedido del usuario).

El escenario está renderizado una sola vez; con su profundidad se calcula en qué punto del mundo 3D está cada píxel y
se sabe cuáles son de una planta y a qué altura del piso. Esos píxeles se hamacan: nada en la base, más arriba más.
PLANTAS[tema] = [(x, y, radio, alto, vaivén en unidades del mundo)]. Los demás temas usan los «obstáculos» de la vista
que son plantas. No cuesta renders: se calcula una vez por vista y en cada cuadro solo se deforma el fondo."""
import math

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
    for o in (getattr(V, "cfg", None) or {}).get("obstaculos", []) or []:
        if any(n in o.get("nombre", "") for n in NOMBRES) and "navidad" not in o.get("nombre", ""):
            h = o.get("alto") or 1.2
            out.append((o["c"][0], o["c"][1], 1.3 * o["r"], h, 0.035 * h))
    return out


def campos(V, theme, W, H, ox, D):
    """(4 campos de vaivén a 1/4 de la resolución, en px de la salida sin acercamiento) o None si no hay plantas."""
    pl = _lista(V, theme)
    if not pl:
        return None
    q = 4
    w, h = W // q, H // q
    d = np.asarray(D)[q // 2::q, q // 2::q][:h, :w].astype(np.float32)
    s, x0, y0 = V.mapping(W, H, ox)
    u = (np.arange(d.shape[1], dtype=np.float32) * q + q / 2 - x0) / s
    v = (np.arange(d.shape[0], dtype=np.float32) * q + q / 2 - y0) / s
    a, b = np.meshgrid((u - V.cxv) / V.fv, -(v - V.cyv) / V.fv)
    vale = np.isfinite(d) & (d < 60)
    z = np.where(vale, d, 60.0)
    P = V.loc[None, None] + z[..., None] * (V.fwd[None, None] + a[..., None] * V.right[None, None] + b[..., None] * V.up[None, None])
    alto = P[..., 2] - V.piso
    amp, fase = np.zeros(d.shape, np.float32), np.zeros(d.shape, np.float32)
    for k, (x, y, r, hh, m) in enumerate(pl):
        rr = np.hypot(P[..., 0] - x, P[..., 1] - y) / r
        w_ = vale * np.clip((1.25 - rr) / 0.35, 0, 1) * np.clip((alto - 0.04 * hh) / (0.96 * hh), 0, 1.25) ** 1.5 * m * V.fv * s / z
        gana = w_ > amp
        amp = np.where(gana, w_, amp).astype(np.float32)
        fase = np.where(gana, k * 1.9 + 1.4 * rr, fase).astype(np.float32)
    if theme in AGUA:  # las olas: vaivén corto con la fase según la distancia, más chico lejos
        ag = AGUA[theme](P[..., 0], P[..., 1], alto) & vale
        w_ = np.minimum(0.10 * V.fv * s / z, 5.0) * ag
        gana = w_ > amp
        amp = np.where(gana, w_, amp).astype(np.float32)
        fase = np.where(gana, 1.3 * P[..., 1] + 0.5 * P[..., 0], fase).astype(np.float32)
    if float(amp.max()) < 0.4:
        return None
    # el borde se difumina hacia el fondo para que no se corte ni se pliegue
    co, si = amp * np.cos(fase), amp * np.sin(fase)
    co2, si2 = 0.4 * amp * np.cos(2.3 * fase), 0.4 * amp * np.sin(2.3 * fase)
    peso = (amp > 0.2).astype(np.float32)
    g = lambda m_: cv2.GaussianBlur(m_, (0, 0), 0.006 * W / q * 2.2)  # noqa: E731
    pb = np.maximum(g(peso), 1e-3)
    k_ = np.clip(pb * 1.6, 0, 1)
    return np.dstack([g(f * peso) / pb * k_ for f in (co, si, co2, si2)]).astype(np.float32)


def soplar(im, F, win, W, H, tt):
    """Deforma el cuadro del fondo (numpy h×w×3, ya recortado a la ventana win) con el viento del instante tt."""
    x0, y0, x1, y1 = win
    fh, fw = F.shape[:2]
    kx, ky = fw / W, fh / H
    M = np.float32([[(x1 - x0) / W * kx, 0, x0 * kx], [0, (y1 - y0) / H * ky, y0 * ky]])
    raf = 0.72 + 0.28 * math.sin(0.33 * tt + 0.8)  # el viento afloja y vuelve
    c = [raf * math.sin(1.25 * tt), raf * math.cos(1.25 * tt), math.sin(2.9 * tt), math.cos(2.9 * tt)]
    d = F[..., 0] * c[0] + F[..., 1] * c[1] + F[..., 2] * c[2] + F[..., 3] * c[3]
    e = F[..., 0] * c[1] - F[..., 1] * c[0]
    sx = W / max(1.0, x1 - x0)
    d = cv2.warpAffine(d, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE) * sx
    e = cv2.warpAffine(e, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE) * sx * 0.25
    gx, gy = _grilla(W, H)
    return cv2.remap(im, gx - d, gy - e, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


_G = {}


def _grilla(W, H):
    if (W, H) not in _G:
        _G[(W, H)] = tuple(m.astype(np.float32) for m in np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)))
    return _G[(W, H)]
