"""El puente del bosque baila de verdad (28/12): se dobla y rebota, y los que están arriba suben y bajan con él.
En la puesta: dict(mode="puente", golpes=[(frase, fuerza), …], hasta=frase)   fuerza en unidades del mundo (0.35 = golpe grande)
Las capas (fondo sin puente y puente solo) las hace 3d/capa_puente.py; solo para el bosque de noche, vistas «puente» y «der»."""
import math
import os

import cv2
import numpy as np
from PIL import Image

PX, PY, L = 7.1, 7.2, 1.9


def item(P):
    return next((i for i in getattr(P, "_todo_stage", []) if i.get("mode") == "puente"), None)


def _tabla(P, it, tt):
    evs = P._evs_de(P._si)
    if not evs:
        return 0.0, 0.0
    a = 0.045 * math.sin(5.6 * tt)
    b = 0.05 * math.sin(4.1 * tt + 0.6)
    for k, amp in it.get("golpes", []):
        if k < len(evs):
            s = tt - evs[k]["t"] - it.get("demora", 0.0)
            if 0 <= s < 4:
                e = amp * math.exp(-1.25 * s) * min(1.0, s / 0.06)
                a -= e * math.sin(9.0 * s)
                b += 0.4 * e * math.sin(7.3 * s + 0.5)
    return a, b


def _dz(ab, x):
    q = np.clip((x - PX) / L, -1, 1)
    return ab[0] * (1 - q * q) + ab[1] * np.sin(math.pi * q)


def alto(P, x, y, tt):
    """Altura de las tablas donde está parado alguien (el arco del puente más el baile), o None si no está arriba."""
    it = item(P)
    if it is None or abs(x - PX) > 2.05 or abs(y - PY) > 0.95:
        return None
    u = x - PX
    return max(0.0, 0.57 * (1 - (u / L) ** 2)) + float(_dz(_tabla(P, it, tt), x))


def _capas(P, theme, big, ks):
    mc = P.mcur
    V, ox = mc["V"], mc["ox"]
    k = ("puente", theme, mc["vn"], big.size, round(float(ox or 0)))
    if k in P._mbg:
        return P._mbg[k]
    solo, sin_, zsin = V.base + "_solopuente.png", V.base + "_sinpuente.png", V.base + "_sinpuente_z.png"
    if not all(os.path.exists(p) for p in (solo, sin_, zsin)):
        print("AVISO puente: faltan las capas de la vista", mc["vn"], "(3d/capa_puente.py)", flush=True)
        P._mbg[k] = None
        return None
    from PIL import ImageEnhance, ImageFilter
    import mundo as MW
    from episode import SKY, cielo_noche, vgrad
    BW, BH = big.size
    base0 = V.base
    d0 = np.asarray(mc["D"], np.float32)
    try:
        V.base = base0 + "_sinpuente"
        V._cache.clear()
        im = cielo_noche(vgrad(BW, BH, *SKY.get(theme, SKY["meadow"])).convert("RGBA"))
        im.alpha_composite(V.color(BW, BH, ox))
        d1 = np.asarray(V.depth(P.W, P.H, ox), np.float32)
        V.base = base0 + "_solopuente"
        V._cache.clear()
        cap = np.asarray(V.color(BW, BH, ox)).astype(np.float32)
    finally:
        V.base = base0
        V._cache.clear()
    f = ImageFilter.GaussianBlur(1.2 * BW / ks / 1920 * ks)
    im = ImageEnhance.Color(im.convert("RGB")).enhance(1.12).filter(f)
    al = cap[..., 3:] / 255
    rgb = np.asarray(ImageEnhance.Color(Image.fromarray(cap[..., :3].astype(np.uint8))).enhance(1.12), np.float32)
    pre = cv2.GaussianBlur(np.dstack([rgb * al, al]), (0, 0), 0.8 * BW / 1920)
    # columna del mundo (x) y píxeles por unidad de cada parte del puente
    es = cv2.resize(al[..., 0], (P.W, P.H), interpolation=cv2.INTER_AREA) > 0.5
    es &= np.isfinite(d0)
    s, x0, y0 = V.mapping(P.W, P.H, ox)
    yy, xx = np.mgrid[0:P.H, 0:P.W].astype(np.float32)
    ray = V.fwd[None, None] + V.right[None, None] * (((xx - x0) / s - V.cxv) / V.fv)[..., None] - V.up[None, None] * (((yy - y0) / s - V.cyv) / V.fv)[..., None]
    z = np.where(es, np.nan_to_num(d0, posinf=0), 0)
    X = V.loc[0] + ray[..., 0] * z
    # se extiende hacia afuera para que el borde se mueva igual que lo de al lado
    w = es.astype(np.float32)
    q = lambda m, r: cv2.GaussianBlur(m * w, (0, 0), r) / np.maximum(cv2.GaussianBlur(w, (0, 0), r), 1e-4)  # noqa: E731
    r1 = P.H / 360
    r2 = P.H / 24
    cerca = cv2.GaussianBlur(w, (0, 0), r1) > 0.02
    X = np.where(cerca, q(X, r1), q(X, r2)).astype(np.float32)
    ppu = np.where(cerca, q(V.fv * s / np.maximum(z, 0.1), r1), q(V.fv * s / np.maximum(z, 0.1), r2)).astype(np.float32)
    ys, xs = np.nonzero(es)
    m = int(0.09 * P.H)
    caja = (max(0, xs.min() - m), max(0, ys.min() - 2 * m), min(P.W, xs.max() + m), min(P.H, ys.max() + 2 * m))
    P._mbg[k] = dict(fondo=im, pre=pre.astype(np.float32), d1=d1, zp=np.where(es, d0, np.inf).astype(np.float32), X=X, ppu=ppu, caja=caja, k=BW / P.W)
    return P._mbg[k]


def _mapa(C, ab, esc):
    x0, y0, x1, y1 = C["caja"]
    d = -_dz(ab, C["X"][y0:y1, x0:x1]) * C["ppu"][y0:y1, x0:x1]          # hacia arriba = menos y
    gy, gx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    if esc != 1:
        n = (round((x1 - x0) * esc), round((y1 - y0) * esc))
        gx, gy, d = (cv2.resize(m, n, interpolation=cv2.INTER_LINEAR) for m in (gx, gy, d))
        gx, gy, d = gx * esc, gy * esc, d * esc
    return gx.astype(np.float32), (gy - d).astype(np.float32)


def profundidad(P, tt):
    """La profundidad del cuadro con el puente ya doblado (así la baranda tapa bien a los que están arriba)."""
    it = item(P)
    if it is None or P.mcur is None or P.mcur["V"].tira:
        return
    big, ks = P.mundo_bg(P._tema_now_p, P.mcur["vn"], P.mcur["V"], P.mcur["ox"])
    C = _capas(P, P._tema_now_p, big, ks)
    if C is None:
        return
    gx, gy = _mapa(C, _tabla(P, it, tt), 1)
    x0, y0, x1, y1 = C["caja"]
    D = C["d1"].copy()
    zp = cv2.remap(np.where(np.isfinite(C["zp"]), C["zp"], 1e4).astype(np.float32), gx, gy, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
    r = D[y0:y1, x0:x1]
    D[y0:y1, x0:x1] = np.where(zp < 1e3, zp, r)
    P.mcur["D"] = D


def fondo(P, theme, big, ks, tt):
    it = item(P)
    if it is None or P.mcur["V"].tira:
        return big
    C = _capas(P, theme, big, ks)
    if C is None:
        return big
    e = C["k"]
    gx, gy = _mapa(C, _tabla(P, it, tt), e)
    cap = cv2.remap(C["pre"], gx, gy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    x0, y0 = round(C["caja"][0] * e), round(C["caja"][1] * e)
    out = C["fondo"].copy()
    h, w = cap.shape[:2]
    f = np.asarray(out.crop((x0, y0, x0 + w, y0 + h)), np.float32)
    out.paste(Image.fromarray(np.clip(f * (1 - cap[..., 3:]) + cap[..., :3], 0, 255).astype(np.uint8)), (x0, y0))
    return out
