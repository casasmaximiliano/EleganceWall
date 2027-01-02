"""Personajes articulados: arma cada cuadro con las capas 3D de 3d/partes.py (cuerpo, cabeza, brazos, alas y pupilas).

Carpeta en BOMBOLIN_RIG (una subcarpeta por personaje con rig.json). Convenciones del rig:
- capas a lienzo completo 900x900, mismo encuadre que los sprites; se dibujan en el orden de rig.json["order"];
- X_front.png se dibuja además de X.png con la misma rotación (parte del brazo/ala que queda delante del cuerpo);
- pupil.png se pega centrada en cada ojo + la mirada, recortada con eyes_mask.png; con ojos cerrados no hay pupilas;
- ángulos antihorarios (PIL), L/R = izquierda/derecha de la pantalla.
"""
import json
import math
import os
import numpy as np
from collections import OrderedDict

from PIL import Image, ImageChops

import codos
import lagrimas as LG
import labios as LB

# resolución de trabajo: con las capas en alta (<rig>/hd, 1440 px) se arma a 900 px o más; sin ellas, 630 px
_HD = os.path.isdir(os.path.join(os.environ.get("BOMBOLIN_RIG") or ".", "PIPO", "hd"))
WS = float(os.environ.get("BOMBOLIN_WS") or (1.0 if _HD else 0.7))
CODOS = os.environ.get("BOMBOLIN_CODOS", "1") == "1"  # codos de Bombolín (codos.py); 0 = brazos de una pieza


class _Memoria:
    """Las imágenes de todos los personajes comparten un tope de memoria (con 10 lados por personaje no entran todas):
    se sueltan las que hace más que no se usan y se vuelven a leer del disco si hacen falta."""
    TOPE = int(float(os.environ.get("BOMBOLIN_RIG_MB") or 650) * 1e6)

    def __init__(self):
        self.d, self.total = OrderedDict(), 0

    def get(self, key, fn):
        if key in self.d:
            self.d.move_to_end(key)
            return self.d[key]
        v = fn()
        self.d[key] = v
        self.total += v.width * v.height * 4 if v is not None else 0
        while self.total > self.TOPE and len(self.d) > 40:
            _, o = self.d.popitem(last=False)
            self.total -= o.width * o.height * 4 if o is not None else 0
        return v


MEM = _Memoria()


def _cajas(carpeta, files):
    """Caja (bbox) de cada capa, guardada en _cajas.json para no abrir cientos de imágenes en cada arranque."""
    f = os.path.join(carpeta, "_cajas.json")
    try:
        d = json.load(open(f))
    except Exception:
        d = {}
    nuevo = False
    for n in files:
        p = os.path.join(carpeta, n)
        mt = int(os.path.getmtime(p))
        if n not in d or d[n][0] != mt:
            b = Image.open(p).getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
            d[n], nuevo = [mt, list(b) if b else None], True
    if nuevo:
        try:
            tmp = f"{f}.{os.getpid()}"
            json.dump(d, open(tmp, "w"))
            os.replace(tmp, f)
        except OSError:
            pass
    return {n: d[n][1] for n in files}


# corrimiento de la pupila móvil en reposo, de costado (px de 900); de frente se centra sola (Rig._centrar)
REPOSO = {("PIPO", "leve"): (-14.0,), ("PIPO", "tres4"): (-12.0,), ("TOTO", "tres4"): (-7.0,)}


def centrar_ojos(cfg, name, orient=None):
    """Mueve el reposo de las pupilas (y su recorrido, para que el tope del blanco siga en el mismo lugar)."""
    for i, d in enumerate(REPOSO.get((name, orient), ())):
        if i < len(cfg.get("eyes") or []):
            _correr(cfg, i, d)
    return cfg


def _correr(cfg, i, d):
    cfg["eyes"][i][0] += d
    per = cfg.get("pupil_range_per_eye") or []
    if i < len(per):
        per[i]["x"], per[i]["-x"] = max(4, per[i]["x"] - d), max(4, per[i]["-x"] + d)


PARCHES = {}  # bocas fabricadas (labios.py): solo la zona de la boca, livianas


class Rig:
    enojo = False  # con la cara de enojo, las pupilas se recortan con el párpado bajo (3d/caras.py)

    def __init__(self, folder, name, box, full=None):
        self.dir = os.path.join(folder, name)
        self.cfg = centrar_ojos(json.load(open(os.path.join(self.dir, "rig.json"))), name)
        self.N = int(900 * WS)
        self._centrar()
        # recorte: el cuadro del sprite normal (box, en px de 900) con margen arriba y a los costados para brazos y cabeza
        x0, y0, x1, y1 = box
        mx, my = (x1 - x0) * 0.18, (y1 - y0) * 0.14
        cx0, cy0, cx1, cy1 = max(0, x0 - mx), max(0, y0 - my), min(900, x1 + mx), y1
        if full:  # recorte más grande para lo que sale del cuerpo (lluvia, chispas), simétrico para no correr el centro
            ex = max(0, cx0 - full[0], full[2] - cx1)
            cx0, cx1 = max(0, cx0 - ex), min(900, cx1 + ex)
            cy0, cy1 = min(cy0, full[1]), max(cy1, full[3])
        self.crop = tuple(int(v * WS) for v in (cx0, cy0, cx1, cy1))
        self.core_h = (y1 - y0) * WS
        self.core_w = (x1 - x0) * WS
        self.pad_top = (y0 * WS) - self.crop[1]
        self.box = box  # cuadro del cuerpo en px de 900 (los pies en box[3])

    def img(self, fname):
        return MEM.get((self.dir, fname), lambda: self._leer(fname))

    def _hay(self, fname):
        """¿Existe el dibujo? (las bocas fabricadas de labios.py existen si existe la boca abierta)."""
        return os.path.exists(os.path.join(self.dir, LB.real(fname)))

    llora = None  # (t, k): llorando (lagrimas.py)

    def _borde_ojos(self):
        """[(x, y del borde de abajo, lado)] de cada ojo, para que nazcan ahí las lágrimas."""
        if not hasattr(self, "_bo"):
            import cv2
            import numpy as np
            self._bo = []
            m = self.img("eyes_mask.png")
            if m is not None:
                n, _, st, _c = cv2.connectedComponentsWithStats((np.asarray(m.getchannel("A")) > 60).astype(np.uint8))
                cs = sorted((st[j] for j in range(1, n) if st[j][4] >= 200 * WS), key=lambda v: v[0])
                for i, v in enumerate(cs):
                    lado = (-1 if i == 0 else 1) if len(cs) > 1 else 0.25
                    self._bo.append((v[0] + v[2] * (0.5 + 0.22 * lado), v[1] + v[3] * 0.97, lado))
        return self._bo

    def _cara(self, f, gx, gy, pup, hd=0, hp=(0, 0)):
        im = self._cara0(f, gx, gy, pup, hd, hp)
        if self.llora is None or not (f.startswith("head") or "head" not in self.cfg.get("order", [])):
            return im
        import math
        a = math.radians(-hd)
        c, s_ = math.cos(a), math.sin(a)
        X, Y = hp[0] * WS, hp[1] * WS
        pts = [(X + (x - X) * c - (y - Y) * s_, Y + (x - X) * s_ + (y - Y) * c, l_) for x, y, l_ in self._borde_ojos()]
        return LG.pintar(im, pts, self.llora[0], self.llora[1], WS)

    def _cara0(self, f, gx, gy, pup, hd=0, hp=(0, 0)):
        """Cara o cuerpo con su boca. Boca fabricada («…_m1A3_c0.png»): la cara cerrada con sus pupilas + el parche de la boca."""
        k = LB.VIRT.search(f)
        f0, f1 = (LB.VIRT.sub("_m0", f), LB.real(f)) if k else (f, None)
        if k and not self._hay(f0):
            f0, f1, k = f1, None, None
        mk = lambda: self._with_pupils(self.img(f0), gx, gy)  # noqa: E731
        if not k:
            def todo():
                b = mk() if pup else self.img(f0)
                return b.rotate(hd, resample=Image.BICUBIC, center=(hp[0] * WS, hp[1] * WS)) if hd else b
            return self._memo(("head" if hd else "bodyp", f0, gx, gy, hd, pup), todo) if (pup or hd) else self.img(f0)
        base = self._memo(("bodyp", f0, gx, gy, 0, True), mk) if pup else self.img(f0)
        kk = (self.dir, f, self.N)
        if kk not in PARCHES:
            PARCHES[kk] = LB.parche(self.img(f0), self.img(f1), k.group(1) + k.group(2))
        if PARCHES[kk] is None:
            return self._cara0(f1 if int(k.group(2)) >= 3 else f0, gx, gy, pup, hd, hp)
        return LB.girar(LB.pegar(base, PARCHES[kk]), hd, (hp[0] * WS, hp[1] * WS))

    def _leer(self, fname):
        fname = LB.real(fname)
        p = os.path.join(self.dir, fname)
        if not os.path.exists(p):
            return None
        hd = os.path.join(self.dir, "hd", fname)
        k = 1.0
        if WS > 0.7 and os.path.exists(hd):  # la capa en alta (1440 px)
            p, k = hd, 1.6
        im = Image.open(p).convert("RGBA")
        if fname != "pupil.png":
            return im if im.width == self.N else im.resize((self.N, self.N), Image.LANCZOS)
        return im.resize((max(1, int(im.width * WS / k)), max(1, int(im.height * WS / k))), Image.LANCZOS)

    ojo = 0.0  # gesto de los ojos (25/12): 1 = bien abiertos (sorpresa), -1 = entornados (medio parpadeo)

    def _memo(self, key, fn):
        if self.ojo and key[0] in ("bodyp", "head"):
            key = tuple(key) + ("ojo", self.ojo)
        return MEM.get((self.dir,) + tuple(key), fn)

    def _rot(self, fname, ang, pivot):
        ang = round(ang)
        if ang == 0:
            return self.img(fname)
        b = self._codo(fname, ang, pivot)

        def mk():
            im = self.img(fname)
            if im is None:
                return None
            if b:
                im = codos.doblar(im, *b)
            return im.rotate(ang, resample=Image.BICUBIC, center=(pivot[0] * WS, pivot[1] * WS))
        return self._memo((fname, ang), mk)

    def _codo(self, fname, ang, pivot):
        """(eje, flexión) del codo si es un brazo y corresponde doblarlo (codos.py), o None."""
        if not fname.startswith("arm_") or not CODOS:
            return None
        b = codos.flexion(ang, isinstance(self, Orient))
        if not b:
            return None
        base = fname.replace("_front", "")  # la parte de adelante se dobla igual que el brazo entero
        if not hasattr(self, "_ejes"):
            self._ejes = {}
        if base not in self._ejes:
            im = self.img(base)
            self._ejes[base] = codos.eje(im, (pivot[0] * WS, pivot[1] * WS)) if im is not None else None
        return (self._ejes[base], b) if self._ejes[base] else None

    def _centrar(self):
        """De frente: cada iris en reposo queda en el centro de su ojo (28/12). Los modelos los traían corridos distinto en cada ojo
        (Bombolín, 15 px hacia la nariz en los dos) y se veían bizcos aun quietos. Un ojo que se ve angosto lleva el iris angosto."""
        self.ancho_iris = [1.0] * len(self.cfg.get("eyes") or [])
        m, pup = self.img("eyes_mask.png"), self.img("pupil.png")
        if len(self.ancho_iris) != 2 or m is None or pup is None:
            return
        import numpy as np
        a = np.asarray(m.getchannel("A")) > 60
        bb = pup.getchannel("A").point(lambda v: 255 if v > 60 else 0).getbbox()
        medio = int(sum(e[0] for e in self.cfg["eyes"]) / 2 * WS)
        for i in (0, 1):
            col = np.nonzero((a[:, :medio] if i == 0 else a[:, medio:]).any(0))[0] + (0 if i == 0 else medio)
            if not len(col):
                return
            x0, x1 = col[0], col[-1] + 1
            _correr(self.cfg, i, (x0 + x1) / 2 / WS - self.cfg["eyes"][i][0])
            self.ancho_iris[i] = min(1.0, max(0.7, (x1 - x0) / (1.12 * (bb[2] - bb[0]))))

    def _eye_data(self):
        """Por ojo: máscara del blanco (solo ese ojo) y área visible del iris en reposo (A0)."""
        if not hasattr(self, "_eyes_d"):
            import numpy as np
            m = self.img("eyes_mask.png")
            pup = self.img("pupil.png")
            self._eyes_d = None
            if m is not None and pup is not None:
                ma = np.asarray(m.getchannel("A"), dtype=np.float32) / 255
                pa = np.asarray(pup.getchannel("A"), dtype=np.float32) / 255
                eyes = self.cfg["eyes"]
                cxs = [ex * WS for ex, _ in eyes]
                xs = np.arange(self.N)[None, :]
                data = []
                for i, (ex, ey) in enumerate(eyes):
                    # cada ojo se queda con los píxeles más cercanos a su centro que a los otros
                    own = np.ones_like(ma, dtype=bool)
                    for j, cj in enumerate(cxs):
                        if j != i:
                            own &= np.abs(xs - cxs[i]) <= np.abs(xs - cj)
                    mi = ma * own
                    data.append((mi, self._vis(mi, pa, ex * WS, ey * WS)))
                self._eyes_d = (data, pa, float(pa.sum()))
        return self._eyes_d

    def _vis(self, mi, pa, cx, cy):
        """Área del iris (pupil.png centrada en cx, cy) que queda dentro del blanco mi."""
        h, w = pa.shape
        x0, y0 = int(cx - w / 2), int(cy - h / 2)
        X0, Y0 = max(0, x0), max(0, y0)
        X1, Y1 = min(self.N, x0 + w), min(self.N, y0 + h)
        if X1 <= X0 or Y1 <= Y0:
            return 0.0
        return float((mi[Y0:Y1, X0:X1] * pa[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]).sum())

    def _with_pupils(self, base, gx, gy):
        """base + pupilas desplazadas (gx, gy en -1..1), recortadas por la máscara de los ojos.
        El recorrido de cada ojo se acorta hasta que el iris no quede más cortado que en reposo
        (área visible >= A0 - 2 %): así nunca se ve una «D» ni parece que bizquea."""
        c = self.cfg
        per = c.get("pupil_range_per_eye")
        rx = c.get("pupil_range_xy", {})
        r = c.get("pupil_range", 8)
        gx, gy = max(-1.0, min(1.0, gx)), max(-1.0, min(1.0, gy))
        pup = self.img("pupil.png")
        ed = self._eye_data()
        if ed is None:
            print("AVISO rig: sin eyes_mask/pupil, pupilas sin control", self.dir, flush=True)
        lay = Image.new("RGBA", (self.N, self.N), (0, 0, 0, 0))
        # los dos ojos miran juntos (25/12 y 28/12): de frente se mueven EXACTAMENTE igual (manda el que menos puede moverse);
        # de costado hay una sola pupila móvil y la del otro ojo viene pintada: si una se mueve y la otra no, queda bizco
        if len(c["eyes"]) < 2:
            gx = gy = 0.0
        mov = []
        for i, (ex, ey) in enumerate(c["eyes"]):
            rr = per[i] if per and i < len(per) else rx
            dx = gx * (rr.get("x", r) if gx > 0 else rr.get("-x", r)) * WS
            dy = gy * (rr.get("y", r) if gy > 0 else rr.get("-y", r)) * WS
            cx, cy = ex * WS, ey * WS
            if ed is not None:
                data, pa, tot = ed
                mi, a0 = data[i]
                t = 1.0
                while t > 0 and self._vis(mi, pa, cx + dx * t, cy + dy * t) < a0 - 0.02 * tot:
                    t -= 0.05
                dx, dy = dx * max(0.0, t), dy * max(0.0, t)
            mov.append((dx, dy))
        if len(mov) > 1:
            mov = [(min((m_[0] for m_ in mov), key=abs), min((m_[1] for m_ in mov), key=abs))] * len(mov)
        for i, ((ex, ey), (dx, dy)) in enumerate(zip(c["eyes"], mov)):
            q = getattr(self, "ancho_iris", None)
            pu = pup if not q or q[i] > 0.99 else pup.resize((max(1, round(pup.width * q[i])), pup.height), Image.LANCZOS)
            lay.alpha_composite(pu, (int(ex * WS + dx - pu.width / 2), int(ey * WS + dy - pu.height / 2)))
        mask = (self.img("eyes_mask_enojo.png") if self.enojo else None) or self.img("eyes_mask.png")  # con el párpado
        if mask is not None:
            a = ImageChops.multiply(lay.getchannel("A"), mask.getchannel("A"))
            lay.putalpha(a)
        out = base.copy()
        out.alpha_composite(lay)
        return self._gesto_ojos(out) if self.ojo else out

    def _gesto_ojos(self, im):
        """Agranda o entorna los ojos estirando la zona de cada ojo (no agrega nada a la cara): la piel de alrededor
        acompaña y no se corta."""
        import cv2
        import numpy as np
        m = self.img("eyes_mask.png")
        if m is None:
            return im
        a = np.asarray(m.getchannel("A")) > 60
        n, _, st, cen = cv2.connectedComponentsWithStats(a.astype(np.uint8))
        xx, yy = np.meshgrid(np.arange(self.N, dtype=np.float32), np.arange(self.N, dtype=np.float32))
        mx, my = xx.copy(), yy.copy()
        comps = [j for j in range(1, n) if st[j][4] >= 200 * WS]
        if len(comps) < 2:  # de costado hay un solo ojo móvil (el otro viene pintado): los dos iguales o ninguno
            return im
        if self.ojo < 0:
            return self._parpado(im, a, st, comps)
        k = self.ojo
        esx, esy = 1 + 0.10 * k, 1 + 0.15 * k

        def eje(d, r, e, lim):  # distancia de salida -> de origen: dentro del ojo escala, afuera vuelve a la normal
            t = np.abs(d)
            q = np.where(t < e * r, t / e, np.where(t < lim * r, r + (t - e * r) * (lim * r - r) / (lim * r - e * r), t))
            return np.sign(d) * q
        for j in comps:
            cx, cy = st[j][0] + st[j][2] / 2, st[j][1] + st[j][3] / 2
            rx, ry = st[j][2] / 2 + 3 * WS, st[j][3] / 2 + 3 * WS
            dx, dy = xx - cx, yy - cy
            vx = np.clip((1.45 - np.abs(dx) / rx) / 0.4, 0, 1)
            vy = np.clip((1.45 - np.abs(dy) / ry) / 0.4, 0, 1)
            mx += (eje(dx, rx, esx, 1.45) - dx) * vy
            my += (eje(dy, ry, esy, 1.45) - dy) * vx
        s_ = np.asarray(im).astype(np.float32)
        al = s_[..., 3:4] / 255
        s_[..., :3] *= al
        o = cv2.remap(s_, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        o[..., :3] /= np.maximum(o[..., 3:4] / 255, 1e-3)
        return Image.fromarray(o.clip(0, 255).astype(np.uint8), "RGBA")

    def _parpado(self, im, a, st, comps):
        """Medio párpado: la piel de la cara con ojos cerrados (sin la rayita) baja sobre la mitad de arriba del ojo."""
        import cv2
        import numpy as np
        cer = self.img(self._cerrada) if getattr(self, "_cerrada", None) else None
        if cer is None:
            return im
        out = np.asarray(im).copy()
        c = np.asarray(cer.convert("RGBA"))
        yy = np.arange(self.N, dtype=np.float32)[:, None]
        xx = np.arange(self.N, dtype=np.float32)[None, :]
        for j in comps:
            x, y, w, h = (int(v) for v in st[j][:4])
            g = int(8 * WS)
            Y0, Y1, X0, X1 = max(0, y - g), y + h + g, max(0, x - g), x + w + g
            piel = c[Y0:Y1, X0:X1, :3].copy()
            lum = piel.max(-1)
            raya = cv2.dilate((lum < 0.62 * np.median(lum)).astype(np.uint8), np.ones((int(7 * WS) | 1,) * 2, np.uint8))
            piel = cv2.inpaint(piel, raya, 5, cv2.INPAINT_TELEA)
            cae = y + 0.50 * h + 0.05 * h * (1 - ((xx[:, X0:X1] - x - w / 2) / (w / 2)) ** 2)  # borde apenas curvo
            d = cae - yy[Y0:Y1]
            zona = cv2.GaussianBlur(cv2.dilate(a[Y0:Y1, X0:X1].astype(np.uint8), np.ones((int(5 * WS) | 1,) * 2, np.uint8)).astype(np.float32), (0, 0), 1.2 * WS)
            m = (np.clip(d / (1.5 * WS) + 0.5, 0, 1) * zona)[..., None]
            som = (1 - 0.30 * np.clip(1 - np.abs(d) / (5 * WS), 0, 1))[..., None]  # filo del párpado
            blq = out[Y0:Y1, X0:X1, :3]
            out[Y0:Y1, X0:X1, :3] = (blq * (1 - m) + piel * som * m).clip(0, 255).astype(np.uint8)
        return Image.fromarray(out, "RGBA")

    def garras(self, arm_l=0.0, arm_r=0.0):
        """La punta de cada brazo (la mano) sola, con esos ángulos: se dibuja DELANTE de lo que sostiene, así lo agarra
        de verdad y no queda pegado encima (25/12). {"L": recorte del tamaño de compose, "R": ...}."""
        import numpy as np
        pts = self.manos(arm_l, arm_r)
        out = {}
        for side, ang in (("L", arm_l), ("R", arm_r)):
            arm = self.cfg.get("arms", {}).get(side)
            if side not in pts or not arm:
                continue

            def mk(side=side, ang=ang, arm=arm):
                im = self._rot(f"arm_{side}.png", ang, arm["pivot"]).crop(self.crop)
                fr = self._rot(f"arm_{side}_front.png", ang, arm["pivot"]) if self.img(f"arm_{side}_front.png") is not None else None
                if fr is not None:
                    im = im.copy()
                    im.alpha_composite(fr.crop(self.crop))
                x, y = pts[side]
                r = 58 * WS
                yy, xx = np.mgrid[0:im.height, 0:im.width]
                m = np.clip((r - np.hypot(xx - x, yy - y)) / (0.22 * r), 0, 1)
                a = np.asarray(im.getchannel("A"), dtype=np.float32) * m
                im = im.copy()
                im.putalpha(Image.fromarray(a.astype(np.uint8)))
                return im
            out[side] = self._memo(("garra", side, round(ang)), mk)
        return out

    def manos(self, arm_l=0.0, arm_r=0.0):
        """Dónde quedan las manos (punta de cada brazo) con esos ángulos, en px del recorte: {"L": (x, y), "R": ...}.
        La punta es el punto del brazo más lejano a su pivote."""
        import numpy as np
        out = {}
        for side, ang in (("L", arm_l), ("R", arm_r)):
            arm = self.cfg.get("arms", {}).get(side)
            im = self.img(f"arm_{side}.png")
            if not arm or im is None:
                continue
            if not hasattr(self, "_punta"):
                self._punta = {}
            if side not in self._punta:
                a = np.asarray(im.getchannel("A")) > 100
                ys, xs = np.nonzero(a)
                px, py = arm["pivot"][0] * WS, arm["pivot"][1] * WS
                if len(xs) == 0:
                    continue
                k = int(np.argmax((xs - px) ** 2 + (ys - py) ** 2))
                # un poco hacia adentro de la punta: el centro de la mano
                self._punta[side] = (px + 0.85 * (xs[k] - px), py + 0.85 * (ys[k] - py), px, py)
            tx, ty, px, py = self._punta[side]
            cd = self._codo(f"arm_{side}.png", round(ang), arm["pivot"])
            if cd:
                tx, ty = codos.punto(cd[0], cd[1], tx, ty)
            r = math.radians(ang)  # antihorario, como PIL
            x = px + (tx - px) * math.cos(r) + (ty - py) * math.sin(r)
            y = py - (tx - px) * math.sin(r) + (ty - py) * math.cos(r)
            out[side] = (x - self.crop[0], y - self.crop[1])
        return out

    def toma(self, nombre):
        """Pose entera ya renderizada (rodar_07, capa_3...; 3d/poses.py), recortada como compose(), o None."""
        im = self.img(nombre + ".png") if os.path.exists(os.path.join(self.dir, nombre + ".png")) else None
        return im.crop(self.crop) if im is not None else None

    def _cuerpo_sentado(self, body_f, base, k):
        """(cuerpo, pies delante, cuánto baja la cabeza en px) sentado, paso k de 1 a 4 (3d/poses.py)."""
        ab = os.path.join(self.dir, f"body_sent_{k}.png")
        if os.path.exists(ab):  # Abu dobla las patas y baja
            return self.img(f"body_sent_{k}.png"), None, self.cfg.get("sentado", {}).get("baja", [0] * 4)[k - 1] * WS
        if not os.path.exists(os.path.join(self.dir, "body_sinpies.png")):
            return base, None, 0
        sp = self.img("body_sinpies.png")
        if "head" not in self.cfg.get("order", []):  # Toto es todo cara: de la boca para arriba, la cara de siempre
            y0, y1 = int(0.735 * self.N), int(0.765 * self.N)  # debajo de la boca más abierta (0,73) y arriba de los pies (0,77)
            def mk():
                import numpy as np
                r = np.clip((np.arange(self.N) - y0) / (y1 - y0), 0, 1)[:, None, None]
                a, b = np.asarray(base).astype(np.float32), np.asarray(sp).astype(np.float32)
                return Image.fromarray((a * (1 - r) + b * r).astype(np.uint8), "RGBA")
            cu = self._memo(("bodysent", body_f, self.ojo), mk)
        else:
            cu = sp
        return cu, self.img(f"pies_sent_{k}.png"), 0

    def compose(self, m, c, mood=None, head=0.0, arm_l=0.0, arm_r=0.0, wings=0.0, gx=0.0, gy=0.0, pie=None, sentado=0.0):
        cfg = self.cfg
        self.enojo = mood == "enojo"
        q = lambda v: round(v * 4) / 4  # noqa: E731
        gx, gy = q(gx), q(gy)
        has_head = "head" in cfg.get("order", [])
        body_f = "body.png" if has_head else (f"body_{mood}_m{m}_c{c}.png" if mood and
                                              self._hay(f"body_{mood}_m{m}_c{c}.png")
                                              else f"body_m{m}_c{c}.png")
        pie_lay, baja = None, 0
        ks = min(4, int(round(sentado * 4)))
        if pie and not ks and pie[1] > 0.02 and cfg.get("pies"):  # patada (3d/pies.py): el cuerpo sin ese pie y el pie movido
            s_ = "R" if pie[0] > 0 else "L"
            sin = f"body_sinpie_{s_}.png" if has_head else f"body_sinpie_{s_}_m{m}_c0.png"
            if self._hay(sin) and s_ in cfg["pies"]:
                body_f = sin
                u = round(pie[1] * 8) / 8
                pv = cfg["pies"][s_]["pivot"]
                paso = len(pie) > 2 and pie[2] == "paso"
                if paso:  # caminata de frente (mejora 3): el pie sube derecho, apenas girado
                    ang = (7.0 if s_ == "R" else -7.0) * u
                    dx, dy = 0.0, -0.07 * self.N * u
                else:
                    ang = (24.0 if s_ == "R" else -24.0) * u  # la punta sube hacia el lado de la patada
                    dx, dy = (1 if s_ == "R" else -1) * 0.07 * self.N * u, -0.06 * self.N * u

                def mk(s_=s_, ang=ang, dx=dx, dy=dy, pv=pv):
                    im = self.img(f"pie_{s_}.png")
                    if im is None:
                        return None
                    im = im.rotate(ang, resample=Image.BICUBIC, center=(pv[0] * WS, pv[1] * WS))
                    out_ = Image.new("RGBA", im.size, (0, 0, 0, 0))
                    out_.paste(im, (int(dx), int(dy)), im)
                    return out_
                pie_lay = self._memo(("pie", s_, u, paso), mk)
        out = Image.new("RGBA", (self.N, self.N), (0, 0, 0, 0))
        for name in cfg.get("order", ["body"]):
            if name == "body":
                body_f = body_f if self._hay(body_f) else LB.real(body_f)
                # (con un pie en el aire no hay capa de ojos cerrados: se ven abiertos, con sus pupilas, no en blanco)
                self._cerrada = body_f.replace("_c0.png", "_c1.png")
                lay = self._cara(body_f, gx, gy, not has_head and (c == 0 or body_f.endswith("_c0.png")))
                if ks:
                    lay, pie_lay, baja = self._cuerpo_sentado(body_f + f"{gx}{gy}", lay, ks)
            elif name == "head":
                hf = f"head_m{m}_c{c}.png"
                if mood and self._hay(f"head_{mood}_m{m}_c{c}.png"):
                    hf = f"head_{mood}_m{m}_c{c}.png"  # cara con emoción (sorpresa, triste)
                self._cerrada = hf.replace("_c0.png", "_c1.png")
                hp = cfg["head_pivot"]
                hd = round(head)

                lay = self._cara(hf, gx, gy, c == 0, hd, hp)
            elif name.startswith("arm_"):
                side = name.split("_")[1]
                lay = self._rot(name + ".png", arm_l if side == "L" else arm_r, cfg["arms"][side]["pivot"])
            elif name.startswith("wing_"):
                side = name.split("_")[1]
                lay = self._rot(name + ".png", wings if side == "L" else -wings, cfg["wings"][side]["pivot"])
            else:
                lay = self.img(name + ".png")
            if lay is not None:
                out.alpha_composite(lay, (0, int(baja)) if name == "head" else (0, 0))
            if name == "body" and pie_lay is not None:
                out.alpha_composite(pie_lay)
        return out.crop(self.crop)


ORIENTS = ("leve", "tres4", "perfil", "atras4", "espalda")  # 24, 45, 90, 135 y 180 grados; a la izquierda, espejadas
GRADOS = {"frente": 0, "leve": 24, "tres4": 45, "perfil": 90, "atras4": 135, "espalda": 180}
# zancada por defecto (avance del cuerpo en un ciclo completo de piernas, en fracciones del alto del cuerpo) si el
# rig.json de la orientación no la trae en "ciclos"
ZANCADA_DEF = {"caminar": 0.62, "correr": 1.15}
NO_RECORTE = ("pupil.png", "eyes_mask.png")


# color de Lula según su ánimo: de espaldas solo hay modelo celeste y al darse vuelta cambiaba de color (25/12)
LULA_BASE = (123.0, 190.0, 239.0)
LULA_COLOR = {"angry": (239.0, 115.0, 107.0), "sad": (158.0, 165.0, 194.0), "shy": (238.0, 149.0, 194.0)}


def tenir_nube(im, color):
    """Pasa el celeste de la nube a otro color conservando luces, sombras y brillos; el arcoíris no se toca."""
    import numpy as np
    a = np.asarray(im).astype(np.float32)
    b0, b1 = (np.array(c, np.float32) / 239.0 for c in (LULA_BASE, color))
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    luz = (b - r) / (b0[2] - b0[0])
    br = r - b0[0] * luz
    luz = np.where(br < 0, r / b0[0], luz)
    br = np.maximum(br, 0)
    err = np.abs(g - (b0[1] * luz + br))
    m = (np.clip((44 - err) / 16, 0, 1) * np.clip((b - r) / 20, 0, 1) * np.clip((g - r) / 8, 0, 1)).astype(np.float32)
    import cv2  # solo el cuerpo (grande): la franja azul del arcoíris es angosta y queda afuera
    q = im.width / 900.0
    k1, k2 = (cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(v * q) | 1,) * 2) for v in (64, 9))
    m = (m * cv2.dilate(cv2.morphologyEx((m > 0.4).astype(np.uint8), cv2.MORPH_OPEN, k1), k2))[..., None]
    out = a.copy()
    out[..., :3] = a[..., :3] * (1 - m) + (luz[..., None] * b1 + br[..., None]) * m
    return Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA")


class Orient(Rig):
    """Una orientación del personaje de costado (perfil, tres4) o de espalda, mirando a la DERECHA de la pantalla
    (contrato en mundo3d.md, «Orientaciones y ciclos»; capas de 3d/perfiles.py).

    Misma cámara ortográfica, lienzo de 900 y escala que el frente: el ancla (centro de los pies, el eje del giro) es
    ("centro_x", pies). Se alinea con eso y no con el píxel del frente (Abu, guepardo y canguro corren la cámara:
    "corrimiento_px"). Capas: body (body_<ánimo>_m{m}_c{c} | body_m{m}_c{c} | body_m{m} | body.png) + head_m{m}_c{c},
    legs_parado / legs_<ciclo>_{k} (delante del cuerpo), legs_parado_entera (detrás, solo parado), shadow_<ciclo>_{k},
    arm_adelante / arm_atras (+_front), wing_adelante / wing_atras (+_front), tail (+_front). front = el Rig de frente
    (None para los invitados, que de frente son un sprite quieto)."""

    def __init__(self, folder, name, orient, front):
        self.dir = os.path.join(folder, name, orient)
        self.cfg = centrar_ojos(json.load(open(os.path.join(self.dir, "rig.json"))), name, orient)
        self.N = int(900 * WS)
        self.front = front
        self.name, self.orient = name, orient
        files = [f for f in os.listdir(self.dir) if f.endswith(".png") and f not in NO_RECORTE]
        if not any(f.startswith("body") for f in files):
            raise ValueError("orientación sin cuerpo")

        cajas = _cajas(self.dir, files)

        def bbox(fs):
            bb = None
            for f in fs:
                b = cajas[f]
                if b:
                    bb = b if bb is None else (min(bb[0], b[0]), min(bb[1], b[1]), max(bb[2], b[2]), max(bb[3], b[3]))
            return bb
        bb = bbox(files)  # todo lo que puede ocupar (cola, brazos, piernas, sombras)
        mx, my = (bb[2] - bb[0]) * 0.10, (bb[3] - bb[1]) * 0.08
        self.crop = tuple(int(v * WS) for v in (max(0, bb[0] - mx), max(0, bb[1] - my), min(900, bb[2] + mx),
                                                   min(900, bb[3] + my)))
        quieto = bbox([f for f in files if f.startswith(("body", "head")) or f == "legs_parado.png"])
        if front is not None:
            self.core_h = front.core_h * self.cfg.get("escala", 1.0)
            pies = front.box[3]  # misma cámara: los pies caen a la misma altura que de frente
        else:  # invitado: el alto del cuerpo entero parado (girar no cambia la altura)
            self.core_h = (quieto[3] - quieto[1]) * WS
            pies = quieto[3]
        self.core_w = (quieto[2] - quieto[0]) * WS
        cx = self.cfg.get("centro_x", self.cfg.get("ancla", [450, 0])[0])
        self.ancla = (cx * WS - self.crop[0], pies * WS - self.crop[1])  # pies del personaje dentro del recorte

    def ciclo(self, kind):
        """(cantidad de cuadros, zancada en fracciones del alto del cuerpo) del ciclo de piernas."""
        c = self.cfg.get("ciclos", {}).get(kind)
        n, zan = 8, None
        if isinstance(c, (int, float)):
            n = int(c)
        elif isinstance(c, dict):
            n = int(c.get("n", c.get("frames", c.get("cuadros", 8))))
            zan = c.get("zancada", c.get("paso", c.get("avance")))
        if zan is None:
            return n, ZANCADA_DEF.get(kind, 0.8)
        return n, float(zan) * WS / max(1.0, self.core_h)

    def tiene_piernas(self, kind):
        return os.path.exists(os.path.join(self.dir, f"legs_{kind}_0.png"))

    def rebote(self, kind, k):
        """Cuánto sube el cuerpo en ese cuadro del ciclo (px del recorte, positivo = arriba)."""
        r = self.cfg.get("ciclos_info", {}).get(kind, {}).get("rebote_px")
        return -float(r[int(k) % len(r)]) * WS if r else 0.0

    def sombra(self, kind, k):
        """Sombra de los pies en el piso para ese cuadro (recortada igual que el personaje) o None."""
        f = f"shadow_{kind}_{int(k)}.png" if kind != "parado" else "shadow_parado.png"
        im = self.img(f)
        if im is None:
            return None
        x0, y0, x1, y1 = self.crop
        y1 = min(im.height, y1 + int(0.08 * im.height))  # (2/1) la sombra baja más que los pies: no se corta con el recorte del cuerpo
        if np.asarray(im.getchannel("A"))[-1].max() > 12:
            return None  # los modelos altos (reyes) la traen cortada por el borde de la hoja: el motor dibuja la suya
        return im.crop((x0, y0, x1, y1))

    def compose_o(self, m, c, mood=None, kind="caminar", k=0, head=0.0, brazos=0.0, wings=0.0, gx=0.0, gy=0.0,
                  cola=0.0):
        """Cuadro del personaje: piernas del ciclo (cuadro k; kind="parado" = quieto), cuerpo, cabeza, brazos que
        se balancean (brazos = ángulo del de adelante; el de atrás va al revés), alas y cola. Solo el ojo de
        adelante lleva pupila móvil. Devuelve el recorte (los pies en self.ancla)."""
        self.enojo = mood == "enojo"
        cfg = self.cfg
        q = lambda v: round(v * 4) / 4  # noqa: E731
        gx, gy = q(gx), q(gy)
        order = list(cfg.get("order", ["body", "legs", "head"]))
        has_head = "head" in order and self._hay(f"head_m{m}_c{c}.png")
        if mood in ("grito", "iih") and not (self._hay(f"head_{mood}_m0_c0.png") or self._hay(f"body_{mood}_m0_c0.png")):
            mood = "miedo"  # de costado no hay cara de grito: la de susto
        cands = ([f"body_{mood}_m{m}_c{c}.png", f"body_{mood}_m{m}.png"] if mood else []) + [f"body_m{m}_c{c}.png", f"body_m{m}.png",
                                                                     "body_m0.png", "body.png"]
        body_f = next((f for f in cands if self._hay(f)), "body.png")
        ojos = bool(cfg.get("eyes")) and self.img("eyes_mask.png") is not None and self.img("pupil.png") is not None
        tinte = LULA_COLOR.get(mood) if body_f == "body.png" and os.path.basename(os.path.dirname(self.dir.rstrip("/"))) == "LULA" else None
        out = Image.new("RGBA", (self.N, self.N), (0, 0, 0, 0))
        for name in order:
            lay = None
            if name == "legs":
                lay = self.img("legs_parado.png" if kind == "parado" else f"legs_{kind}_{int(k)}.png")
            elif name == "legs_entera":
                if kind == "parado":
                    lay = self.img("legs_parado_entera.png")
            elif name == "body":
                if not has_head and c == 0 and ojos:
                    lay = self._cara(body_f, gx, gy, True)
                else:
                    lay = self._cara(body_f, gx, gy, False) if tinte is None else self._memo(("tinte", mood), lambda: tenir_nube(self.img(body_f), tinte))
            elif name == "head":
                if not has_head:
                    continue
                hf = f"head_m{m}_c{c}.png"
                if mood and self._hay(f"head_{mood}_m{m}_c{c}.png"):
                    hf = f"head_{mood}_m{m}_c{c}.png"  # cara con emoción (sorpresa, triste)
                hp = cfg.get("head_pivot", [450, 450])
                hd = round(head)

                lay = self._cara(hf, gx, gy, c == 0 and ojos, hd, hp)
            elif name.startswith(("arm_", "wing_")):
                grupo = "arms" if name.startswith("arm_") else "wings"
                side = name.split("_", 1)[1].replace("_front", "")
                piv = cfg.get(grupo, {}).get(side, {}).get("pivot")
                if isinstance(brazos, tuple):  # quieto: cada brazo con su gesto (adelante, atrás)
                    ab = abs(brazos[0] if side in ("adelante", "R") else brazos[1])
                    if piv and piv[0] < cfg.get("centro_x", 450) - 20:
                        ab = -ab  # el brazo del lado izquierdo de la pantalla se levanta para el otro lado
                else:
                    ab = brazos if side in ("adelante", "R") else -brazos
                ang = ab if grupo == "arms" else wings
                lay = self._rot(name + ".png", ang, piv) if piv else self.img(name + ".png")
            elif name.startswith("tail"):
                piv = cfg.get("tail", {}).get("pivot")
                lay = self._rot(name + ".png", cola, piv) if piv else self.img(name + ".png")
            else:
                lay = self.img(name + ".png")
            if lay is not None:
                out.alpha_composite(lay)
        return out.crop(self.crop)


class Invitado:
    """Invitado 3D con capas de costado (Pingüino, Guepardo, Canguro): de frente sigue siendo el sprite quieto."""

    def __init__(self, folder, name):
        self.orients = {}
        for o in ORIENTS:
            if os.path.exists(os.path.join(folder, name, o, "rig.json")):
                try:
                    self.orients[o] = Orient(folder, name, o, None)
                except Exception as ex:
                    print(f"AVISO rig: invitado {name}/{o} no se pudo cargar ({ex})", flush=True)


def load_guest_rigs(folder):
    """{nombre del invitado (NFC): Invitado} para las carpetas de invitados con perfil o tres4."""
    import unicodedata
    out = {}
    if not folder or not os.path.isdir(folder):
        return out
    for d in os.listdir(folder):
        if d in ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU") or d.startswith("_"):
            continue
        if os.path.isdir(os.path.join(folder, d)) and any(
                os.path.exists(os.path.join(folder, d, o, "rig.json")) for o in ORIENTS):
            g = Invitado(folder, d)
            if g.orients:
                out[unicodedata.normalize("NFC", d)] = g
    return out


def load_rigs(folder, sprites):
    """Un Rig por personaje con rig.json; el recorte se alinea con el sprite normal (mismo cuadro de 900 px)."""
    rigs = {}
    if not folder or not os.path.isdir(folder):
        return rigs
    for name in ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU"):
        if not os.path.exists(os.path.join(folder, name, "rig.json")):
            continue
        ref = os.path.join(folder, name, "_ref")
        box = full = None
        for f in sorted(os.listdir(ref)) if os.path.isdir(ref) else []:
            if f.endswith(".png") and "iris" not in f:
                a = Image.open(os.path.join(ref, f)).getchannel("A").point(lambda v: 255 if v > 60 else 0)
                b = a.getbbox()
                if not b:
                    continue
                un = lambda p: b if p is None else (min(p[0], b[0]), min(p[1], b[1]), max(p[2], b[2]), max(p[3], b[3]))  # noqa: E731
                full = un(full)
                # el tamaño sale solo de las poses neutras: la lluvia (triste) y las chispas (enojada) no cuentan
                if not any(k in f for k in ("sad", "angry", "shy")):
                    box = un(box)
        if box:
            rigs[name] = Rig(folder, name, box, full)
            rigs[name].orients = {}
            for o in ORIENTS:  # perfil y tres cuartos (si el agente de modelos ya las renderizó)
                if os.path.exists(os.path.join(folder, name, o, "rig.json")):
                    try:
                        rigs[name].orients[o] = Orient(folder, name, o, rigs[name])
                    except Exception as ex:  # capas incompletas: queda de frente, como siempre
                        print(f"AVISO rig: {name}/{o} no se pudo cargar ({ex}); se usa de frente", flush=True)
    return rigs
