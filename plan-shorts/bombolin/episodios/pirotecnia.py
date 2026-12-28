"""Fuegos artificiales DENTRO de los capítulos (especial de Año Nuevo): estallan en su lugar del mundo 3D, sobre el mar.

En la puesta de una escena (hablada o de canción):
  dict(mode="fuegos", show="gran", frm=0)            # función continua: 2 ó 3 por segundo; sigue de una escena a la otra sin cortes
  dict(mode="fuegos", show="fondo")                  # tranquila: uno cada tanto, detrás de la charla
  dict(mode="fuegos", tipo="corazon", col="rosa", frm=2, x=0, z=12, r=5, at="inicio")   # uno solo, en una frase

Los tapa todo lo que está adelante (palmeras, guirnaldas, personajes), se reflejan en el agua y alumbran la arena y a los
personajes. Las partículas salen de fuegos_hd.py (tipo="letras", texto="10": lo escribe en el cielo; dt=segundos de corrimiento; vida=cuánto dura). El sonido lo agrega retencion.plan_sfx con `sonidos()` (suave: es para niños de 2 a 6).
"""
import math

import cv2
import numpy as np

import fuegos_hd as F       # 28/12: los de alta calidad del short (estelas, centro blanco, humo alumbrado, letras)

Y0 = 34.0                    # distancia (y del mundo) a la que estallan, detrás de la balsa de los cohetes
BALSA = (0.0, 26.2, 1.8)
ESC = 0.6                    # se pintan más chicos y se agrandan: es luz, no se nota, y tarda la mitad
GRAN = [("peonia", "rojo", "dorado"), ("crisantemo", "dorado", None), ("doble", "celeste", "rosa"), ("palmera", "dorado", None), ("anillo", "violeta", "blanco"),
        ("flor", "rosa", "dorado"), ("peonia", "verde", None), ("doble", "naranja", "celeste"), ("lluvia", "dorado", None), ("chispas", "blanco", None),
        ("corazon", "rosa", None), ("cruz", "celeste", None), ("peonia", "azul", "blanco"), ("estrella", "dorado", None), ("flor", "celeste", "blanco"), ("palmera", "verde", None)]
FONDO = [i for i, g in enumerate(GRAN) if g[0] in ("peonia", "flor", "doble", "anillo")]
PASO = dict(gran=0.62, fondo=2.3)
XS = (-9.5, 6.5, -2.0, 10.5, -6.0, 2.5, 8.5, -11.0, 0.0, 5.0)


# nombres de antes → tipo de fuegos_hd
TIPO = dict(doble="peonia", flor="peonia", lluvia="sauce", chispas="crepita")


def _items(sg):
    return [it for it in list(sg.get("ret") or []) + list(sg.get("stage") or []) if it.get("mode") == "fuegos"]


def plan(segs, events):
    """Lista ordenada de fuegos del programa: dict(t0, tipo, col, col2, x, z, r, sube)."""
    import retencion as RT
    fr = RT.frases(segs, events)
    out, tramos = [], []
    for si, sg in enumerate(segs):
        for it in _items(sg):
            evs = fr.get(si, [])
            t = (RT.t_de(it, evs) if (it.get("frm") or it.get("tipo")) and evs else sg["t0"]) + it.get("dt", 0.0)
            if it.get("tipo"):
                r = it.get("r", 4.5)
                out.append(dict(t0=t + it.get("sube", 0.8), tipo=it["tipo"], col=it.get("col", "dorado"), col2=it.get("col2"), x=it.get("x", 0.0), z=it.get("z", 11.0), r=r, sube=it.get("sube", 0.8), vol=it.get("vol", 0.6), texto=it.get("texto", ""), vida=it.get("vida"), fuerza=it.get("fuerza", 1.0)))
            else:
                show = it.get("show", "gran")
                if tramos and tramos[-1][2] == show and t - tramos[-1][1] < 0.4:
                    tramos[-1][1] = sg["t1"]
                else:
                    tramos.append([t, sg["t1"], show])
    for a, b, show in tramos:
        p = PASO[show]
        for k in range(int(math.ceil(a / p)), int(b / p) + 1):
            rng = np.random.default_rng(9173 + k)
            t0, sube = k * p + float(rng.uniform(0, 0.4 * p)) + 0.9, 0.9
            if t0 - sube < a or t0 > b + 0.2:
                continue
            tp, c, c2 = GRAN[FONDO[k % len(FONDO)] if show == "fondo" else (k * 4) % len(GRAN)]
            r = float(rng.uniform(3.9, 5.4)) * (0.8 if show == "fondo" else 1.0)
            out.append(dict(t0=t0, tipo=tp, col=c, col2=c2, x=XS[(k * 3) % len(XS)] + float(rng.uniform(-1, 1)), z=float(rng.uniform(9.5, 15.5)), r=r, sube=sube, vol=0.30 if show == "fondo" else 0.42))
    return sorted(out, key=lambda f: f["t0"])


def sonidos(segs, events):
    """(t, efecto, volumen): el silbidito que sube y el «pum» blandito; en la función grande no suena cada uno, para no aturdir."""
    out, ult = [], -9.0
    for i, f in enumerate(plan(segs, events)):
        if f["t0"] - ult >= 0.95:
            if i % 3 == 0:
                out.append((max(0.0, f["t0"] - f["sube"]), "silbido", f["vol"] * 0.6))
            out.append((f["t0"], "pum" if i % 2 else "chispitas", f["vol"]))
            ult = f["t0"]
    return out


class Cielo:
    """Un objeto por programa; se crea la primera vez que hace falta."""

    def __init__(self, P):
        self.lista = []
        for f in plan(P.segs, P.events):
            self.lista.append((f, F.Fuego(TIPO.get(f["tipo"], f["tipo"]), f["t0"], 0.5, 0.5, 0.2, f["col"], f["col2"], f["sube"], desde=0.5, semilla=int(f["x"] * 10), texto=f.get("texto", ""), vida=f.get("vida"), fuerza=f.get("fuerza", 1.0))))
        self.luz = (0.0, np.array([255, 240, 220], np.float32))
        self.mascaras = {}

    def _mascara(self, P, theme):
        m = P.mcur
        k = (theme, m["vn"], round(float(m["ox"] or 0)))
        if k not in self.mascaras:
            import viento
            V, D, W, H = m["V"], np.asarray(m["D"], np.float32), P.W, P.H
            s, x0, y0 = V.mapping(W, H, m["ox"])
            h, w = D.shape[:2]
            gy, gx = np.mgrid[0:h, 0:w].astype(np.float32)
            xv, yv = (gx * W / w - x0) / s, (gy * H / h - y0) / s
            ray = V.fwd[None, None] + V.right[None, None] * ((xv - V.cxv) / V.fv)[..., None] - V.up[None, None] * ((yv - V.cyv) / V.fv)[..., None]
            Q = np.asarray(V.loc)[None, None] + ray * D[..., None]
            cielo = (D > 59).astype(np.float32)
            agua = viento.AGUA[theme](Q[..., 0], Q[..., 1], Q[..., 2]).astype(np.float32) if theme in viento.AGUA else np.zeros_like(cielo)
            z = np.zeros((h, w), np.float32)
            self.mascaras[k] = (cv2.GaussianBlur(cielo, (0, 0), 0.9), cv2.GaussianBlur(np.maximum(agua * (Q[..., 1] > 8), z), (0, 0), 1.5))
        return self.mascaras[k]

    def activos(self, tt):
        return [(f, o) for f, o in self.lista if o.t0 - o.sube <= tt <= o.t0 + o.vida]

    def cielo(self, P, fr, theme, win, tt):
        """fr: PIL del fondo ya recortado por la cámara. Devuelve el fondo con los fuegos sumados."""
        from PIL import Image
        act = self.activos(tt)
        self.luz = (0.0, self.luz[1])
        if not act:
            return fr
        W, H = P.W, P.H
        x0, y0, x1, y1 = win
        sx = W / max(1.0, x1 - x0)
        V, ox = P.mcur["V"], P.mcur["ox"]
        u, v, _ = V.project((0.0, BALSA[1], BALSA[2]), W, H, ox)
        by = float((v - y0) * sx / H)
        _, vh, _ = V.project((0.0, 400.0, 0.0), W, H, ox)
        hor = float((vh - y0) * sx / H)
        for f, o in act:
            u, v, z = V.project((f["x"], Y0, f["z"]), W, H, ox)
            rr = f["r"] * V.ppu(z, W, H)                      # que entre entero en el cielo de la vista (28/12: salían cortados arriba)
            alto = rr * (0.42 if o.tipo in ("letras", "junta") else 1.0)
            if alto > 0.42 * vh:
                rr, alto = rr * 0.42 * vh / alto, 0.42 * vh
            v = max(v, 0.03 * H + alto)
            o.x, o.y, o.r = float((u - x0) * sx / W), float((v - y0) * sx / H), float(rr * sx / H)
            u, _, _ = V.project((max(-2.0, min(2.0, f["x"] * 0.25)), BALSA[1], BALSA[2]), W, H, ox)
            o.x0, o.suelo = float((u - x0) * sx / W), by
        w, h = int(W * ESC), int(H * ESC)
        capa = F.luz([o for _, o in act], tt, w, h)
        ci, ag = self._mascara(P, theme)
        kx, ky = ci.shape[1] / W, ci.shape[0] / H
        M = np.float32([[x1 * kx - x0 * kx, 0, x0 * kx], [0, y1 * ky - y0 * ky, y0 * ky]]) @ np.float32([[1 / w, 0, 0], [0, 1 / h, 0], [0, 0, 1]])
        fl = cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP
        ci = cv2.warpAffine(ci, M, (w, h), flags=fl, borderMode=cv2.BORDER_REPLICATE)
        suma = capa * ci[..., None]
        if float(ag.max()) > 0.2:   # el reflejo: el cielo dado vuelta desde el horizonte, estirado hacia abajo y con las olas
            ag = cv2.warpAffine(ag, M, (w, h), flags=fl, borderMode=cv2.BORDER_REPLICATE)
            yy, xx = np.mgrid[0:h // 2, 0:w // 2].astype(np.float32)
            hy = hor * h / 2
            d = np.maximum(0, yy - hy)
            ola = (1.2 + 0.05 * d) * np.sin(yy * (90 / max(20.0, h / 2)) * 4 + tt * 3.1 + np.sin(xx * 0.03 + tt) * 1.3) * (h / 324)
            ch = cv2.GaussianBlur(cv2.resize(capa, (w // 2, h // 2), interpolation=cv2.INTER_AREA), (0, 0), 1.2 + h / 220, sigmaY=4 + h / 60)
            rf = cv2.remap(ch, xx + ola, hy - d * 1.7, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
            suma += cv2.resize(rf, (w, h)) * (ag * 0.45)[..., None]
        k, col = F.destello([o for _, o in act], tt)
        self.luz = (k, col)
        a = np.asarray(fr.convert("RGB"), np.float32)
        tierra = cv2.resize(1 - ci, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
        a = a * (1 + tierra * (0.42 * k) * (col / 255.0)) + tierra * (9 * k) * (col / 255.0)
        a = F.mezclar(np.clip(a, 0, 255), cv2.resize(suma, (W, H), interpolation=cv2.INTER_LINEAR))
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

    def alumbrar(self, layer):
        """El destello también colorea a los personajes (suave)."""
        from PIL import Image
        k, col = self.luz
        if k < 0.03:
            return layer
        a = np.asarray(layer).copy()
        lut = np.empty((1, 256, 4), np.uint8)
        i = np.arange(256, dtype=np.float32)
        for c in range(3):
            lut[0, :, c] = np.clip(i * (1 + 0.20 * k * col[c] / 255) + 5 * k * col[c] / 255 * (i > 24), 0, 255)
        lut[0, :, 3] = np.arange(256)
        return Image.fromarray(cv2.LUT(a, lut), "RGBA")
