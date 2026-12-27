"""Control automático de los shorts (27/12): dibuja el short 5 veces por segundo y mide, con los píxeles que se dibujan de verdad:
  TAPADA   la cara de alguien queda tapada (más de 25 %) por otro personaje u objeto
  CORTADA  una cara cortada por el borde (en los planos cortos solo cuenta el que manda en el plano)
  AFUERA   el que habla no se ve
  LETRA    la palabra gigante cae encima de una cara
  AIRE     congelado en «¡quieto!» con los pies en el aire
  LARGO    más de 4,5 s sin cambiar de plano
Avisa lo que dura 0,4 s o más. Uso: python3 revisar_vertical.py VOCES CACHE N [N …]   (tiene que dar 0)"""
import os, sys
from multiprocessing import Pool
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import corto as C  # noqa: E402
import mundo as MW  # noqa: E402
import episode as E  # noqa: E402
W, H, FPS = C.W, C.H, C.FPS
PASO = 12           # cuadros entre muestras (0,2 s)
LIBRES = ("mancha34",)  # lo que va sobre la cara a propósito


def cara(P, c):
    px, top, ww, hh = P.box[c]
    key = c[2:] if c.startswith("G:") else c
    (f0, f1), hw, xo, (e0, _) = MW.FACE.get(key, MW.FACE_G)
    b1 = MW.MOUTH.get(key, MW.MOUTH_G)[1]
    cx = px + xo * hh * (-1 if E.FACING.get(key, 0) and P._flip.get(c) else 1)
    return cx - 0.75 * hw * hh, top + e0 * hh, cx + 0.75 * hw * hh, top + b1 * hh  # de los ojos a la boca


def muestra(c, fi):
    P, puts = c.P, []
    orig = type(P)._put

    def espia(frame, im, xy, z=None, paste=False, eps=None):
        puts.append((im, int(xy[0]), int(xy[1]), paste, set(P.box)))
        return orig(P, frame, im, xy, z, paste, eps)
    P._put = espia
    P.box = {}
    try:
        P.frame(fi, None)
    finally:
        del P._put
    t, out = fi / FPS, []
    if P.mcur is None:
        return out
    cx, cy, z = P._cam_now
    x0, y0, x1, y1 = P.mcur["esc"].ventana(max(1.0, z), cx, cy)
    si = next((i for i, s in enumerate(P.segs) if t < s["t1"]), len(P.segs) - 1)
    ev = P.cur_ev
    habla = ev["sp"] if ev and ev["t"] <= t < ev["t"] + len(ev["a"]) / C.SR else None
    letra = next(((a, b, x) for a, b, x, _ in c.tx if a + 0.15 <= t < b), None)
    corto = z > 1.12
    # plano corto: manda el que está más cerca del centro
    centro = min(P.box, key=lambda w: abs((cara(P, w)[0] + cara(P, w)[2]) / 2 - (x0 + x1) / 2) + abs((cara(P, w)[1] + cara(P, w)[3]) / 2 - (y0 + y1) / 2)) if P.box else None
    dib = [i for i, p in enumerate(puts) if p[3]]
    for w in P.box:
        f = cara(P, w)
        fw, fh = f[2] - f[0], f[3] - f[1]
        if fw < 4 or fh < 4:
            continue
        dentro = max(0, min(f[2], x1) - max(f[0], x0)) * max(0, min(f[3], y1) - max(f[1], y0)) / (fw * fh)
        if habla == w and dentro < 0.3 and not corto:
            out.append(("AFUERA", w))
        if 0.12 < dentro < 0.9 and (not corto or w == centro):
            out.append(("CORTADA", w))
        if dentro <= 0.12:
            continue
        # el dibujo de w: el «paste» cuya caja estrenó a w
        yo = next((i for i in dib if w in puts[i][4]), None)
        if yo is not None:
            n = 24
            X = np.linspace(f[0], f[2], n).astype(int)
            Y = np.linspace(f[1], f[3], n).astype(int)
            tapa = np.zeros((n, n), bool)
            for im, px, py, pas, _ in puts[yo + 1:]:
                if px > f[2] or py > f[3] or px + im.width < f[0] or py + im.height < f[1] or getattr(im, "_libre", False):
                    continue
                a = np.asarray(im.getchannel("A"))
                xi, yi = X - px, Y - py
                ox, oy = (xi >= 0) & (xi < im.width), (yi >= 0) & (yi < im.height)
                sub = np.zeros((n, n), bool)
                sub[np.ix_(oy, ox)] = a[np.ix_(yi[oy], xi[ox])] > 170
                tapa |= sub
            if tapa.mean() > 0.25:
                out.append(("TAPADA", w))
        if letra:
            ly = c.y * H
            fy0, fy1 = (f[1] - y0) * z, (f[3] - y0) * z
            if fy0 < ly + 0.03 * H and fy1 > ly - 0.03 * H and dentro > 0.5:
                out.append(("LETRA", w))
        if any(a <= t < b for a, b in c.quieto) and w in P.foot and w not in ("LULA", "ZUMBI") and not w.startswith("G:"):
            _, top, _, hh = P.box[w]
            if P.foot[w] - (top + hh) > 0.05 * hh:
                out.append(("AIRE", w))
    p = P.mcur["esc"].plan_at(t)
    its = [i for i, k in enumerate(P.mcur["esc"].cam_items) if k.get("corte")]
    out.append(("_plano", (si, round(float(z), 1) if corto else 1.0, p["vista"] if p else "", centro if corto else "", len(its))))
    return out


def _parte(a):
    n, vd, ca, fis = a
    c = C.Corto(n, vd, ca)
    return [(fi, muestra(c, fi)) for fi in fis]


def revisar(n, vd, ca, pool):
    _, _, tot = C.armar(n, vd, ca)
    fis = list(range(0, int(tot * FPS), PASO))
    k = -(-len(fis) // 3)
    res = sorted(x for l in pool.map(_parte, [(n, vd, ca, fis[i:i + k]) for i in range(0, len(fis), k)]) for x in l)
    fallas, abiertas = [], {}
    for fi, ms in res + [(int(tot * FPS) + PASO, [])]:
        t, hoy = fi / FPS, {m for m in ms if m[0] != "_plano"}
        for m in list(abiertas):
            if m not in hoy:
                t0 = abiertas.pop(m)
                if t - t0 >= 0.39:
                    fallas.append((t0, t, *m))
        for m in hoy:
            abiertas.setdefault(m, t)
    ult, t0 = None, 0.0
    planos = 0
    for fi, ms in res:
        p = next((m[1] for m in ms if m[0] == "_plano"), None)
        clave = p and (p[0], p[1] > 1.12, p[2], p[3])
        if clave != ult:
            if ult is not None and fi / FPS - t0 > 4.5:
                fallas.append((t0, fi / FPS, "LARGO", "un solo plano"))
            ult, t0, planos = clave, fi / FPS, planos + 1
    if tot - t0 > 4.5:
        fallas.append((t0, tot, "LARGO", "un solo plano"))
    print(f"== {n}: {len(fallas)} fallas | {planos} planos en {tot:.1f} s (uno cada {tot / max(1, planos):.1f} s)")
    for a, b, q, w in sorted(fallas):
        print(f"   {a:5.1f}–{b:4.1f} s  {q:8s} {w}")
    return len(fallas)


if __name__ == "__main__":
    vd, ca, ns = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3:]]
    with Pool(3) as p:
        tot = sum(revisar(n, vd, ca, p) for n in ns)
    print("TOTAL", tot)
