"""Lo que les pasa a los cuerpos (28/12): quedar mojado, esponjoso, cubierto de nieve o metido en un huevo; y las salpicaduras.
En la puesta (frm = frase en la que empieza, dt = segundos de corrimiento, hasta = frase en la que termina, sin incluirla):
  dict(mode="cuerpo", who=…, como="mojado"|"esponjoso"|"nevado"|"huevo", frm=, dt=, hasta=)
  dict(mode="chapuzon", at=(x, y), frm=, dt=, de="agua"|"nieve", fuerza=1.0)"""
import math

import cv2
import numpy as np
from PIL import Image

_IM = {}


def _t(P, it, k="frm", d="dt"):
    evs = P._evs_de(P._si)
    n = it.get(k, 0)
    if not evs or n is None:
        return 0.0
    if n >= len(evs):
        return evs[-1]["t"] + evs[-1]["dur"] + 9
    return evs[n]["t"] + it.get(d, 0.0)


def activos(P, who, tt):
    for it in getattr(P, "_todo_stage", []):
        if it.get("mode") == "cuerpo" and it["who"] == who and _t(P, it) <= tt and (it.get("hasta") is None or tt < _t(P, it, "hasta", "dt_fin")):
            yield it, tt - _t(P, it)


def bolita(r, de="agua"):
    """Gota o copo con volumen: luz arriba a la izquierda y sombra abajo."""
    r = max(2, int(r))
    if (r, de) not in _IM:
        n = 4 * r
        y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]
        d = np.sqrt(x * x + y * y)
        luz = np.clip(0.62 - 0.32 * x - 0.5 * y, 0, 1)[..., None]
        if de == "agua":
            c = np.array([70, 150, 225]) * (1 - luz) + np.array([190, 232, 255]) * luz
            br = np.exp(-(((x + .32) ** 2 + (y + .38) ** 2) / .035))[..., None]
            c = c * (1 - br) + 255 * br
            a = np.clip((1 - d) * n / 4, 0, 1) * (170 + 70 * d ** 2)
        elif de == "arena":
            c = np.array([176, 122, 58]) * (1 - luz) + np.array([250, 212, 140]) * luz
            a = np.clip((1 - d) * n / 4, 0, 1) * 240
        elif de == "cascara":
            c = np.array([190, 40, 60]) * (1 - luz) + np.array([255, 120, 130]) * luz
            a = np.where((np.abs(x) + 0.7 * np.abs(y) < 0.75) & (y > -0.55), 255, 0)
        else:
            c = np.array([176, 200, 232]) * (1 - luz) + np.array([255, 255, 255]) * luz
            a = np.clip((1 - d) * n / 4, 0, 1) * 255
        _IM[(r, de)] = Image.fromarray(np.dstack([np.clip(c, 0, 255), a]).astype(np.uint8), "RGBA").resize((2 * r, 2 * r), Image.LANCZOS)
    return _IM[(r, de)]


def _pega(lienzo, im, x, y):
    x, y = int(x - im.width / 2), int(y - im.height / 2)
    if x > -im.width and y > -im.height and x < lienzo.width and y < lienzo.height:
        lienzo.alpha_composite(im.crop((max(0, -x), max(0, -y), im.width, im.height)), (max(0, x), max(0, y)))


def _caja_cuerpo(im):
    b = im.getchannel("A").point(lambda v: 255 if v > 90 else 0).getbbox()
    return b or (0, 0, im.width, im.height)


def _multiplica(im, k):
    a = np.asarray(im).copy()
    a[..., :3] = np.clip(a[..., :3].astype(np.float32) * np.array(k, np.float32), 0, 255).astype(np.uint8)
    return Image.fromarray(a, "RGBA")


def cuerpo(P, who, im, xy, tt):
    """Cambia el dibujo ya terminado del personaje (im, xy) según lo que le pasó. Devuelve (im, xy)."""
    for it, s in activos(P, who, tt):
        q = it["como"]
        if q == "mojado":
            k = min(1.0, s / 0.15)
            im = _multiplica(im, (1 - 0.20 * k, 1 - 0.14 * k, 1 - 0.02 * k))
            p = int(0.12 * im.height)
            o = Image.new("RGBA", (im.width + 2 * p, im.height + 2 * p))
            o.paste(im, (p, p))
            x0, y0, x1, y1 = _caja_cuerpo(o)
            w, h = x1 - x0, y1 - y0
            rng = np.random.default_rng(4)
            for j in range(30):                                   # gotas pegadas que resbalan, y las que se caen
                a, v, f = rng.uniform(-1, 1), rng.uniform(.10, .22), rng.uniform(0, 1)
                u = (f + s * v) % 1.0
                ax, ay = 0.5 + 0.44 * a, 0.10 + 0.86 * u
                if abs(a) < 0.62 and 0.18 < ay < 0.66:            # la cara, libre
                    continue
                if (2 * ax - 1) ** 2 + ((ay - 0.48) / 0.5) ** 2 > 0.97 and u < 0.8:
                    continue
                _pega(o, bolita(h * (0.012 + 0.012 * f)), x0 + ax * w, y0 + ay * h)
            im, xy = o, (xy[0] - p, xy[1] - p)
        elif q == "esponjoso":
            k = min(1.0, s / 0.35)
            k = k * (1 + 0.25 * math.sin(min(1.0, s / 0.35) * math.pi))
            p = int(0.12 * im.height)
            a = np.zeros((im.height + 2 * p, im.width + 2 * p), np.uint8)
            src = np.asarray(im)
            a[p:-p, p:-p] = src[..., 3]
            cs, _ = cv2.findContours((a > 128).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            if not cs:
                continue
            c = max(cs, key=len)[:, 0].astype(np.float32)
            n = len(c)
            E = 2
            pel = np.zeros((a.shape[0] * E, a.shape[1] * E, 4), np.uint8)
            t = np.roll(c, -6, 0) - np.roll(c, 6, 0)
            nor = np.stack([t[:, 1], -t[:, 0]], 1) / (np.linalg.norm(t, axis=1, keepdims=True) + 1e-3)
            if np.mean((c - c.mean(0)) * nor) < 0:
                nor = -nor
            h = src.shape[0]
            lim = c[:, 1].max() - 0.13 * (c[:, 1].max() - c[:, 1].min())
            paso = max(2, int(n / 260))
            for j in range(0, n, paso):
                if c[j, 1] > lim:
                    continue
                r = (j * 0.618) % 1.0
                largo = h * (0.035 + 0.035 * r) * k
                d = nor[j] + np.array([0.45 * math.sin(j * 1.7 + 2.2 * tt), 0.15])
                q0 = c[j] - nor[j] * 0.02 * h
                iy, ix = int(np.clip(c[j, 1] - nor[j, 1] * 0.05 * h - p, 0, h - 1)), int(np.clip(c[j, 0] - nor[j, 0] * 0.05 * h - p, 0, src.shape[1] - 1))
                col = np.clip(src[iy, ix, :3].astype(np.float32) * (0.94 + 0.16 * r), 0, 255)
                g = np.array([-nor[j, 1], nor[j, 0]]) * h * 0.011
                tri = np.array([q0 - g, q0 + (d * largo * 0.6) - g * 0.6, q0 + d * largo, q0 + (d * largo * 0.6) + g * 0.6, q0 + g]) * E
                cv2.fillPoly(pel, [tri.astype(np.int32)], (*[int(v) for v in col], 255), cv2.LINE_AA)
            o = Image.fromarray(pel, "RGBA").resize((a.shape[1], a.shape[0]), Image.LANCZOS)
            o.alpha_composite(im, (p, p))
            im, xy = o, (xy[0] - p, xy[1] - p)
        elif q == "nevado":
            k = min(1.0, s / 0.12)
            p = int(0.16 * im.height)
            o = Image.new("RGBA", (im.width + 2 * p, im.height + 2 * p))
            o.paste(im, (p, p))
            x0, y0, x1, y1 = _caja_cuerpo(o)
            w, h = x1 - x0, y1 - y0
            rng = np.random.default_rng(11)
            # capa de nieve sobre el cuerpo (la cara queda libre), con borde irregular y sombra azulada abajo
            a = np.asarray(o).astype(np.float32)
            gy, gx = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
            nx, ny = (gx - x0) / w - 0.5, (gy - y0) / h - 0.44
            an = np.arctan2(ny, nx)
            d = np.sqrt((nx / 0.375) ** 2 + (ny / 0.305) ** 2) + 0.05 * np.sin(5 * an + 1) + 0.035 * np.sin(11 * an) + 0.02 * np.sin(23 * an + 2)
            m = np.clip((d - 0.97) / 0.05, 0, 1) * np.clip((0.865 - (gy - y0) / h) / 0.02, 0, 1) * k
            borde = np.exp(-((d - 1.0) / 0.055) ** 2)
            luz = np.clip(1.0 - 0.75 * np.clip(ny, 0, 1) - 0.25 * np.clip(nx, 0, 1), 0, 1)
            gr = cv2.GaussianBlur(rng.normal(0, 1, m.shape).astype(np.float32), (0, 0), max(1, h / 60)) * (h / 60)
            col = np.array([196, 214, 240], np.float32) * (1 - luz[..., None]) + np.array([255, 255, 255], np.float32) * luz[..., None] + (gr * 4)[..., None] - 22 * borde[..., None]
            a[..., :3] = a[..., :3] * (1 - m[..., None]) + np.clip(col, 0, 255) * m[..., None]
            o = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
            pts = [(0.5 + dx, 0.055 - dy, r) for dx, dy, r in ((-.21, -.05, .09), (-.12, .0, .11), (0, .03, .13), (.12, .0, .11), (.21, -.05, .09), (-.03, .11, .085), (.05, .105, .075), (.01, .175, .05))]   # gorro
            for j in range(15):
                q_ = math.radians(-200 + 220 * j / 14 + rng.uniform(-6, 6))
                pts.append((0.5 + 0.455 * math.cos(q_), 0.45 + 0.40 * math.sin(q_), rng.uniform(.045, .085)))
            for x, y, r in sorted(pts, key=lambda q_: q_[1] if q_[1] > 0.2 else -q_[1]):
                _pega(o, bolita(h * r * k, "nieve"), x0 + x * w, y0 + y * h)
            im, xy = o, (xy[0] - p, xy[1] - p)
        elif q == "huevo":
            from episode import prop_img
            x0, y0, x1, y1 = _caja_cuerpo(im)
            h = y1 - y0
            pies = y0 + int(0.84 * h)
            esp = [e for e in P._evs_de(P._si)]
            k = next((i for i in range(len(esp) - 1, -1, -1) if esp[i]["t"] <= tt), 0)
            quieto = k < it.get("ojos", 0)
            e = prop_img(it.get("sp", "egg28") + ("" if quieto else "_eyes"), h=int(1.02 * h))
            if quieto:                                            # escondido: el huevo apoyado, sin patitas
                o = Image.new("RGBA", im.size)
                y_ = y1 - e.height + int(0.03 * h)
            else:
                m = np.asarray(im).copy()
                m[:pies, :, 3] = 0
                o = Image.fromarray(m, "RGBA")
                y_ = pies + int(0.045 * h) - e.height
                e = e.rotate(6 * math.sin(tt * 13), Image.BICUBIC, center=(e.width / 2, e.height * .9)) if P._huevo_corre else e
            p = max(0, -y_, e.width - im.width)
            r = Image.new("RGBA", (im.width + 2 * p, im.height + 2 * p))
            r.paste(o, (p, p))
            _pega(r, e, (x0 + x1) / 2 + p, y_ + e.height / 2 + p)
            im, xy = r, (xy[0] - p, xy[1] - p)
    return im, xy


def _linea(P, who, tt):
    """La línea del agua alrededor de quien está metido en el arroyo: (cu, cv, a, b) en píxeles, o None si no está hundido."""
    esc, V, ox, W, H = P.mcur["esc"], P.mcur["V"], P.mcur["ox"], P.W, P.H
    if esc._elev_base(who, tt) > -0.05:
        return None
    x, y = esc.track(who, tt)[:2]
    R = 0.40 * V.alto.get(who, 1.5)
    q = [V.project((x + R * math.cos(k), y + R * math.sin(k), V.piso + 0.02), W, H, ox)[:2] for k in np.linspace(0, math.tau, 24, endpoint=False)]
    q = np.array(q, float)
    return float(q[:, 0].mean()), float((q[:, 1].max() + q[:, 1].min()) / 2), float(np.ptp(q[:, 0]) / 2), float(np.ptp(q[:, 1]) / 2)


def en_agua(P, who, im, xy, tt):
    """Corta el cuerpo por la línea curva del agua (lo de abajo queda sumergido)."""
    li = _linea(P, who, tt)
    if li is None:
        return im, False
    cu, cv, a, b = li
    n = np.asarray(im).copy()
    u = np.arange(n.shape[1]) + int(xy[0]) - cu
    corte = cv + b * np.sqrt(np.clip(1 - (u / a) ** 2, 0, 1)) - int(xy[1])
    m = np.clip(corte[None] - np.arange(n.shape[0])[:, None], 0, 1)
    n[..., 3] = (n[..., 3] * m).astype(np.uint8)
    return Image.fromarray(n, "RGBA"), True


def espuma(P, who, layer, tt):
    """Espumita que rodea el cuerpo en la línea del agua."""
    cu, cv, a, b = _linea(P, who, tt)
    W, H = P.W, P.H
    o = np.zeros((H, W, 4), np.uint8)
    o[..., :3] = (232, 246, 255)
    for k, (e, al, g) in enumerate(((1.02, 230, .055), (1.16, 120, .03), (1.34, 70, .02))):
        e += 0.03 * math.sin(3.2 * tt + k)
        cv2.ellipse(o, (int(cu), int(cv)), (int(a * e), int(b * e)), 0, 5 - 8 * k, 175 + 8 * k, (232, 246, 255, al), max(1, int(g * a)), cv2.LINE_AA)
    layer.alpha_composite(Image.fromarray(o, "RGBA"))


def salpicaduras(P, tt):
    """[(z, función(layer))]: gotas que vuelan con su peso, corona, espuma y ondas en el agua; o nieve que estalla."""
    out = []
    V, ox, W, H = P.mcur["V"], P.mcur["ox"], P.W, P.H
    for it in getattr(P, "_todo_stage", []):
        if it.get("mode") != "chapuzon":
            continue
        s = tt - _t(P, it)
        if not 0 <= s < 2.4:
            continue
        x, y = P.mcur["esc"].track(it["who"], max(tt, _t(P, it) + 0.05))[:2] if it.get("who") else it["at"]
        de, F = it.get("de", "agua"), it.get("fuerza", 1.0)
        z0 = it.get("z", 0.02 if de == "agua" else 0.35)
        rng = np.random.default_rng(5)
        n = 260 if de == "arena" else 110
        an, vr, vz, r0 = rng.uniform(0, math.tau, n), rng.uniform(.5, 2.0, n) * F, rng.uniform(2.2, 5.4, n) * F ** .5, rng.uniform(.03, .10, n)
        partes = []
        for j in range(n):
            zz = z0 + vz[j] * s - 4.9 * s * s
            if zz < 0:
                continue
            px, py = x + math.cos(an[j]) * (0.35 + vr[j] * s), y + math.sin(an[j]) * (0.35 + vr[j] * s)
            u, v, z = V.project((px, py, V.piso + zz), W, H, ox)
            if z > 0.6:
                partes.append((float(z), float(u), float(v), r0[j] * V.ppu(z, W, H) * {"agua": 1.0, "arena": 0.5}.get(de, 1.35)))
        cu, cv, cz = (float(q) for q in V.project((x, y, V.piso + z0), W, H, ox))
        ppu = float(V.ppu(cz, W, H))

        def ondas(layer, s=s, cu=cu, cv=cv, cz=cz, ppu=ppu, x=x, y=y):
            if de != "agua":
                return
            o = np.zeros((H, W, 4), np.uint8)
            for j in range(3):
                q = s - 0.28 * j
                if 0 < q < 2:
                    R = 0.5 + 0.95 * q
                    P3 = np.array([V.project((x + R * math.cos(a), y + R * math.sin(a), V.piso + 0.02), W, H, ox)[:2] for a in np.linspace(0, math.tau, 60)])
                    cv2.polylines(o, [P3.astype(np.int32)], True, (225, 244, 255, int(190 * (1 - q / 2))), max(1, int(0.05 * ppu * (1 - q / 2.4))), cv2.LINE_AA)
            P._put(layer, Image.fromarray(o, "RGBA"), (0, 0), cz + 0.0, eps=0.9)

        def gotas(layer, lado, partes=partes, s=s, cu=cu, cv=cv, ppu=ppu, cz=cz):
            for z, u, v, r in partes:
                if (z < cz) == lado:
                    _pega(layer, bolita(r, de), u, v)
            if lado and s < 0.8:                                  # espuma o nube de nieve
                k = s / 0.8
                a0 = np.random.default_rng(3)
                for _ in range(16 if de == "agua" else 26):
                    a, d, t = a0.uniform(0, math.tau), a0.uniform(.2, 1.0), a0.uniform(.5, 1)
                    R = (0.34 if de == "agua" else 0.55) * t * ppu * (0.5 + 1.1 * k)
                    m = P._bola_suave_rgba(R, (232, 190, 120) if de == "arena" else (236, 246, 255), int({"agua": 150, "arena": 110}.get(de, 215) * (1 - k) ** .8))
                    _pega(layer, m, cu + math.cos(a) * d * ppu * (0.4 + 1.0 * k), cv - (0.25 + 0.5 * k) * ppu * abs(math.sin(a)) * (1 if de == "agua" else 1.6))
        out += [(cz + 1.0, ondas), (cz + 0.6, lambda layer, g=gotas: g(layer, False)), (cz - 0.75, lambda layer, g=gotas: g(layer, True))]
    return out
