"""Habitaciones con vida (26/12, mejora 5, pedido del usuario): cortinas, reloj, ventana, sol y vapor.

Igual que el viento: la habitación está renderizada una sola vez y con su profundidad se sabe en qué punto del mundo 3D
está cada píxel, así todo queda en su lugar y lo que está adelante lo tapa. No cuesta renders.
CASAS[tema] = qué hay en cada habitación. Un tema que no está acá no cambia nada.

1. por la ventana: las nubes pasan y los árboles se hamacan (día), titilan las estrellas (noche), nieva (Navidad);
2. las cortinas se hamacan: quietas en el barral, más abajo se mueven más;
3. el sol (o la luna) entra por la ventana y dibuja su luz en el piso y los muebles: baja y vuelve cuando pasa una
   nube, con la sombra suave de las hojas; en el rayo flotan puntitos de polvo;
4. el reloj anda: agujas y péndulo;
5. en la cocina, la olla echa vapor y el horno late."""
import math

import cv2
import numpy as np
from PIL import Image

# ventana: x0, x1, z0, z1, plano y; travesaños (x, z). sol: hacia dónde viaja la luz (dx, dz por cada unidad de y)
_V_CUARTO = dict(x0=1.55, x1=4.85, z0=3.02, z1=5.58, y=8.7, bx=3.2, bz=4.3)
_V_COCINA = dict(x0=1.35, x1=3.85, z0=0.22, z1=4.28, y=8.7, bx=2.6, bz=3.05)
_CORTINAS = dict(cajas=[(0.35, 1.6, 7.95, 8.62), (4.8, 6.05, 7.95, 8.62)], z0=2.45, z1=6.1, amp=0.085)
_CORTINITAS = dict(cajas=[(1.2, 1.9, 8.44, 8.63), (3.3, 4.0, 8.44, 8.63)], z0=3.5, z1=4.46, amp=0.05)
_CASITA = dict(c=(-4.78, 8.41, 4.95), eje="x", r=0.33, col=((92, 72, 96), (235, 85, 100)), pendulo=(8.55, 4.24, 0.62))
_PARED = dict(c=(-10.55, -2.4, 4.6), eje="y", r=0.46, col=((70, 66, 84), (235, 85, 100)))
_CUARTO = dict(ventana=_V_CUARTO, cortinas=_CORTINAS, sol=(-0.32, -0.60), polvo=True)
_COCINA = dict(ventana=_V_COCINA, cortinas=_CORTINITAS, sol=(0.22, -0.66), polvo=True, horno=(7.4, 7.35, 0.58))
_BANO = dict(ventana=dict(x0=2.95, x1=6.05, z0=2.75, z1=5.05, y=8.7, bx=4.5, bz=3.9), sol=(-0.30, -0.62), polvo=True,
             cortinas=dict(cajas=[(2.55, 3.5, 8.25, 8.6), (5.5, 6.45, 8.25, 8.6)], z0=2.7, z1=5.32, amp=0.06))
_ABU = dict(ventana=dict(x0=-1.25, x1=1.85, z0=2.35, z1=5.0, y=8.7, bx=0.3, bz=3.675), sol=(0.24, -0.58), polvo=True,
            cortinas=dict(cajas=[(-1.8, -0.75, 8.2, 8.6), (1.35, 2.4, 8.2, 8.6)], z0=2.0, z1=5.42, amp=0.07))
CASAS = {
    # vapor del agua tibia en la bañera; en lo de Abu, el fuego de la chimenea late y la lámpara también
    "bath": dict(_BANO, cielo="dia", vapor=(4.3, 6.3, 1.25)),
    "casaabu": dict(_ABU, cielo="dia", horno=(5.2, 7.7, 0.75), lamparas=[((-5.45, 6.2, 2.75), 1.3, 0.8, 2.0)], vapor=(-6.72, 1.75, 1.3),
                    reloj=dict(c=(8.6, 7.93, 3.55), eje="x", r=0.40, col=((92, 72, 96), (235, 85, 100)), pendulo=(8.03, 2.75, 1.0)), hora=16.4),
    "room": dict(_CUARTO, cielo="dia", reloj=_CASITA, hora=10.15),
    "cuarto_noche": dict(_CUARTO, cielo="noche", reloj=_CASITA, hora=20.5, luna=(4.02, 8.46, 4.98),
                         lamparas=[((5.3, 7.4, 3.1), 1.5, 1.0, 2.6), ((9.9, 0.85, 1.6), 0.85, 0.8, 0)]),
    "cuarto_navidad": dict(_CUARTO, cielo="nieve"),
    "cocina": dict(_COCINA, cielo="dia", reloj=_PARED, hora=4.1, vapor=(6.95, 7.95, 1.85)),
    "cocina_navidad": dict(_COCINA, cielo="nieve"),
}
CASAS["casaabu_luna"] = dict(CASAS["casaabu"], cielo="noche", hora=19.6)  # la misma casa con la ventana de noche (2/1: le faltaban las agujas, el péndulo y el fuego vivo)
_ESTRELLAS = [(1.75, 5.35), (2.25, 5.05), (2.8, 5.45), (2.0, 4.6), (2.65, 4.75), (3.45, 5.5), (3.55, 4.55), (4.75, 4.45),
              (1.85, 3.85), (2.45, 3.4), (2.95, 3.95), (3.6, 3.75), (4.2, 3.35), (4.65, 3.9), (1.7, 3.2), (3.95, 4.05)]
_AZAR = np.random.default_rng(12).random((40, 4)).tolist()
LUZ = {"dia": ((255, 214, 130), 0.40), "nieve": ((214, 230, 255), 0.20), "noche": ((150, 180, 255), 0.42)}


def _suave(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def _estirar(im, m, sg):
    """Extiende los colores de lo que está en la máscara m hacia afuera (solo toma colores de adentro)."""
    f = m.astype(np.float32)
    out, tiene = im.astype(np.float32), f.copy()
    for g in (sg * 0.4, sg, sg * 2.5):
        b = cv2.GaussianBlur(f, (0, 0), g)
        c = cv2.GaussianBlur(im.astype(np.float32) * (f if im.ndim == 2 else f[..., None]), (0, 0), g)
        falta = (tiene < 0.5) & (b > 0.01)
        out[falta] = (c / np.maximum(b, 1e-4)[(...,) + (None,) * (im.ndim - 2)])[falta]
        tiene[falta] = 1
    return out


def _caja(M, margen, forma):
    """Rectángulo (x0, y0, x1, y1) que contiene la máscara, con margen."""
    ys, xs = np.nonzero(M)
    if len(xs) < 30:
        return None
    return (max(0, int(xs.min()) - margen), max(0, int(ys.min()) - margen),
            min(forma[1], int(xs.max()) + margen + 1), min(forma[0], int(ys.max()) + margen + 1))


def _nubes(w=1024, h=256):
    """Franja de nubes redonditas que se repite de costado (opacidad y sombreado)."""
    rnd = np.random.default_rng(5)
    a, som = np.zeros((h, w), np.float32), np.zeros((h, w), np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    for k, (cx, cy, t) in enumerate([(120, 95, 1.0), (390, 150, 0.8), (640, 80, 1.15), (890, 140, 0.9)]):
        for j in range(8):
            ang = j / 7 * 2 - 1
            r = t * (30 + 16 * (1 - abs(ang)) + rnd.uniform(-4, 4))
            px, py = cx + ang * 74 * t, cy - (1 - ang * ang) * 20 * t + rnd.uniform(-4, 4)
            dx = np.abs(xx - px)
            dx = np.minimum(dx, w - dx)
            b = np.clip((r - np.hypot(dx, (yy - py) * 1.12)) / 5.0, 0, 1)
            a = np.maximum(a, b)
            som = np.maximum(som, b * np.clip(0.55 - (yy - py) / (2.2 * r), 0, 1))
    a *= np.clip((h - yy) / 30, 0, 1)
    return cv2.GaussianBlur(a, (0, 0), 1.6), cv2.GaussianBlur(som, (0, 0), 6)


class Hogar:
    def __init__(self, V, theme, full, W, H, ox):
        """full = fondo entero de la vista (PIL) a la escala s; las coordenadas de acá son las de ese fondo."""
        self.V, self.c, self.theme = V, CASAS[theme], theme
        self.im = np.asarray(full.convert("RGB"))
        h, w = self.im.shape[:2]
        self.h, self.w, self.s = h, w, w / V.Wv
        d = cv2.resize(V._depth_raw().astype(np.float32), (w, h), interpolation=cv2.INTER_NEAREST)
        self.d = d
        P = self._mundo(d, 1)
        self.capas = []
        self._afuera(P, d)
        self._cortinas(P, d)
        del P
        self._sol()

    def _mundo(self, d, q):
        V, s = self.V, self.s
        a = ((np.arange(d.shape[1], dtype=np.float32) * q + q / 2) / s - V.cxv) / V.fv
        b = -((np.arange(d.shape[0], dtype=np.float32) * q + q / 2) / s - V.cyv) / V.fv
        z = np.where(np.isfinite(d), d, 1e3).astype(np.float32)
        out = np.empty(d.shape + (3,), np.float32)
        for k in range(3):
            out[..., k] = V.loc[k] + z * (V.fwd[k] + a[None] * V.right[k] + b[:, None] * V.up[k])
        return out

    def pt(self, x, y, z):
        """Punto del mundo -> (px, py, profundidad) en el fondo entero."""
        V = self.V
        d = np.array((x, y, z), float) - V.loc
        zz = float(d @ V.fwd)
        if zz < 0.3:
            return -1e6, -1e6, zz
        return (V.cxv + V.fv * float(d @ V.right) / zz) * self.s, (V.cyv - V.fv * float(d @ V.up) / zz) * self.s, zz

    def _ve(self, px, py, z, tol=0.15):
        return 0 <= px < self.w and 0 <= py < self.h and float(self.d[int(py), int(px)]) > z - tol

    # ------------------------------------------------------------------ lo que se prepara una sola vez por vista
    def _afuera(self, P, d):
        """El jardín: los árboles se hamacan y las nubes pasan, siempre detrás del marco."""
        self.af = None
        if self.c["cielo"] != "dia":
            return
        fuera = ~np.isfinite(d) | (P[..., 1] > 9.3)
        fuera = cv2.morphologyEx(fuera.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        B = _caja(fuera, 6, d.shape)
        if B is None:
            return
        x0, y0, x1, y1 = B
        m = fuera[y0:y1, x0:x1]
        im = self.im[y0:y1, x0:x1]
        dentro = cv2.erode(m, np.ones((3, 3), np.uint8), iterations=2)
        plancha = _estirar(im, dentro, 5)
        p = P[y0:y1, x0:x1]
        cielo = (~np.isfinite(d[y0:y1, x0:x1])).astype(np.float32)
        cielo = cv2.GaussianBlur(_estirar(cielo, dentro, 5), (0, 0), 1.0)
        z = np.where(np.isfinite(d[y0:y1, x0:x1]), d[y0:y1, x0:x1], 40.0)
        esarbol = (p[..., 1] > 13.2) & (p[..., 1] < 34) & (p[..., 2] > 0.8) & (cielo < 0.5)
        amp = np.where(esarbol, 0.12 * np.clip((p[..., 2] - 0.8) / 3, 0, 1.3), 0) * self.V.fv * self.s / z
        flores = (p[..., 1] > 9.6) & (p[..., 1] < 12.4) & (p[..., 2] > 0.06) & (cielo < 0.5)
        amp = np.where(flores, 0.05 * self.V.fv * self.s / z, amp).astype(np.float32)
        # cada árbol con su ritmo; el movimiento se extiende suave al cielo de al lado para que el borde no se rasgue
        peso = (amp > 0.05).astype(np.float32)
        fase = np.where(peso > 0, np.clip(p[..., 0], -30, 40) * 0.35 + np.clip(p[..., 1], 0, 40) * 0.5, 0).astype(np.float32)
        r = max(6.0, 0.009 * self.w)
        g = lambda q_: cv2.GaussianBlur(q_, (0, 0), r)  # noqa: E731
        pb = g(peso)
        amp = g(amp) / np.maximum(pb, 1e-3) * _suave(pb * 2)
        fase = g(fase) / np.maximum(pb, 1e-3)
        # dónde pega cada rayo en el cielo (plano y = 46), para que las nubes estén lejos de verdad
        P2 = self._rayos(B)
        cx, cz = P2
        self.af = dict(B=B, m=cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 0.8)[..., None], im=plancha, cielo=cielo,
                       amp=amp, fase=fase, u=cx, v=cz)
        self.nub, self.nsom = _nubes()

    def _rayos(self, B):
        V, (x0, y0, x1, y1) = self.V, B
        a = ((np.arange(x0, x1) + 0.5) / self.s - V.cxv) / V.fv
        b = -((np.arange(y0, y1) + 0.5) / self.s - V.cyv) / V.fv
        a, b = np.meshgrid(a, b)
        r = [V.fwd[k] + a * V.right[k] + b * V.up[k] for k in range(3)]
        t = (46 - V.loc[1]) / np.maximum(r[1], 0.05)
        return (V.loc[0] + t * r[0]).astype(np.float32), (V.loc[2] + t * r[2]).astype(np.float32)

    def _cortinas(self, P, d):
        c = self.c["cortinas"]
        self.cor = []
        for k, (xa, xb, ya, yb) in enumerate(c["cajas"]):
            tela = (P[..., 0] > xa) & (P[..., 0] < xb) & (P[..., 1] > ya) & (P[..., 1] < yb) & \
                   (P[..., 2] > c["z0"]) & (P[..., 2] < c["z1"])
            if c is _CORTINAS:  # la argolla que ata la tela asoma un poco más hacia la ventana
                argolla = (P[..., 1] > ya) & (P[..., 1] < 8.62) & (P[..., 2] > 3.2) & (P[..., 2] < 4.0) & \
                          (((P[..., 0] > 0.1) & (P[..., 0] < 1.9)) if k == 0 else ((P[..., 0] > 4.76) & (P[..., 0] < 6.4))) & (P[..., 1] < np.where(
                              (P[..., 0] > 1.2) & (P[..., 0] < 5.2), 8.45, 8.62))
            # la repisa blanca de la ventana no se mueve: queda delante de la tela
            repisa = (tela & (P[..., 0] > 1.07) & (P[..., 0] < 5.33) & (P[..., 2] > 2.6) & (P[..., 2] < 2.835) &
                      ((P[..., 1] < 8.075) | (P[..., 2] > 2.79))) if c is _CORTINAS else tela & False  # medidas de escenarios.room
            repisa = cv2.dilate(cv2.morphologyEx(repisa.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 9), np.uint8)), np.ones((3, 3), np.uint8))
            tela &= repisa == 0
            tela = cv2.morphologyEx(tela.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
            if c is _CORTINAS:
                tela |= argolla.astype(np.uint8)
            xm = (xa + xb) / 2
            px, _, zz = self.pt(xm, (ya + yb) / 2, (c["z0"] + c["z1"]) / 2)
            ppu = self.V.fv * self.s / max(zz, 0.5)
            mg = int(c["amp"] * ppu * 1.6) + 6
            B = _caja(tela, mg, d.shape)
            if B is None:
                continue
            x0, y0, x1, y1 = B
            m, p, dd = tela[y0:y1, x0:x1], P[y0:y1, x0:x1], d[y0:y1, x0:x1]
            im = self.im[y0:y1, x0:x1]
            zc = np.where(m > 0, dd, np.nan)
            adel = ((dd < np.nanmin(zc) - 0.05) | (repisa[y0:y1, x0:x1] > 0)).astype(np.uint8)  # lámpara, planta... delante de la cortina
            gordo = cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=3)
            # la pared de atrás, solo la franja que se llega a destapar; el resto de la tela queda debajo
            fila = np.where(m.any(1))[0]
            fondo = cv2.inpaint(im, ((gordo > 0) & (adel == 0)).astype(np.uint8), 5, cv2.INPAINT_TELEA)
            tela_im = _estirar(im, cv2.erode(m, np.ones((3, 3), np.uint8), iterations=2), 3)
            zz_ = np.interp(np.arange(y1 - y0), fila, [float(np.median(p[f, m[f] > 0, 2])) for f in fila])
            baja = np.clip((c["z1"] - 0.15 - zz_) / (c["z1"] - c["z0"]), 0, 1) ** 1.35  # 0 en el barral, 1 abajo
            gx, gy = np.meshgrid(np.arange(x1 - x0, dtype=np.float32), np.arange(y1 - y0, dtype=np.float32))
            u = (gx + x0 - px) / ppu
            self.cor.append(dict(B=B, m=cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.9), fondo=fondo.astype(np.float32), tela=tela_im,
                                 adel=cv2.GaussianBlur(adel.astype(np.float32), (0, 0), 0.8)[..., None], gx=gx, gy=gy, u=u.astype(np.float32),
                                 amp=(c["amp"] * ppu * baja).astype(np.float32)[:, None], baja=baja.astype(np.float32)[:, None], k=k,
                                 era=cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=2).astype(np.float32), (0, 0), 0.8)))

    def _sol(self):
        """Luz de la ventana sobre lo que hay adentro: de cada punto se vuelve por el rayo hasta la ventana."""
        q = 4
        v = self.c["ventana"]
        sx, sz = self.c["sol"]
        d = self.d[q // 2::q, q // 2::q]
        P = self._mundo(d, q)
        dy = v["y"] - P[..., 1]
        hx, hz = P[..., 0] - sx * dy, P[..., 2] - sz * dy
        pen = 0.05 + 0.028 * np.clip(dy, 0, 20)  # más lejos de la ventana, borde más suave
        fr = lambda x, a, b: _suave((x - a) / pen * 0.5 + 0.5) * _suave((b - x) / pen * 0.5 + 0.5)  # noqa: E731
        m = fr(hx, v["x0"], v["x1"]) * fr(hz, v["z0"], v["z1"])
        for (h_, c_) in ((hx, v["bx"]), (hz, v["bz"])):
            m *= 1 - 0.8 * np.exp(-((h_ - c_) / (0.05 + pen * 0.6)) ** 2)
        m *= (dy > 0.9) * np.isfinite(d)
        for o in (self.V.cfg.get("obstaculos") or []):  # los muebles hacen sombra
            r = o.get("rect") or [o["c"][0] - o["r"], o["c"][1] - o["r"], o["c"][0] + o["r"], o["c"][1] + o["r"]]
            alto = o.get("alto") or 0
            if not alto:
                continue
            t0, t1 = np.maximum(0.12, r[1] - P[..., 1]), np.maximum(0, r[3] - P[..., 1])
            x_a, x_b, z_a = P[..., 0] - sx * t0, P[..., 0] - sx * t1, P[..., 2] - sz * t0
            sombra = (t1 > t0) & (np.maximum(x_a, x_b) > r[0]) & (np.minimum(x_a, x_b) < r[2]) & (z_a < alto - 0.02)
            m *= 1 - 0.9 * sombra
        # lo que mira de frente al sol se ilumina más: el piso y la parte de arriba de los muebles
        m *= np.exp(-dy / 26)
        self.luz = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.0)
        self.q = q
        self.hx, self.hz = hx.astype(np.float32), hz.astype(np.float32)
        rnd = np.random.default_rng(3)
        ho = cv2.GaussianBlur(np.tile(rnd.random((256, 256)).astype(np.float32), (3, 3)), (0, 0), 9)[256:512, 256:512]
        self.hojas = _suave((ho - ho.mean()) / ho.std() * 0.55 + 0.5).astype(np.float32)
        ys, xs = np.nonzero(self.luz > 0.03)
        self.tibia = None  # charco de luz tibia de las lámparas en el piso (dentro del mismo mapa)
        for (lx, ly, lz), _, _, rp in self.c.get("lamparas", []):
            if rp:
                dd = np.hypot(P[..., 0] - lx, P[..., 1] - ly) / rp
                self.tibia = cv2.GaussianBlur((np.clip(1 - dd, 0, 1) ** 1.5 * (P[..., 2] < 0.4) * np.isfinite(d)).astype(np.float32), (0, 0), 1.0)
                ys, xs = np.nonzero((self.luz > 0.03) | (self.tibia > 0.01))
        self.Bl = None if len(xs) < 40 else (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)

    # ------------------------------------------------------------------ cada cuadro
    @staticmethod
    def nube(tt):
        """Cuánto sol entra (0,55 a 1): una nube grande tapa el sol cada tanto, despacito."""
        k = 0.5 + 0.5 * math.sin(tt * 0.29 + 0.9) * math.cos(tt * 0.113)
        return 0.55 + 0.45 * float(_suave(k * 1.5))

    def fondo(self, rec, org, tt):
        """rec = recorte del fondo entero (numpy, se modifica) que empieza en org = (x, y). Mueve todo lo de la pared."""
        self.A, self.org = rec, org
        self._d_afuera(tt)
        self._d_cortinas(tt)
        self._d_sol(tt)
        self._d_reloj(tt)
        return rec

    def _zona(self, B):
        """Parte de la caja B que cae en el recorte: (porción de B, porción del recorte) o None."""
        ox, oy = self.org
        h, w = self.A.shape[:2]
        x0, y0, x1, y1 = max(B[0], ox), max(B[1], oy), min(B[2], ox + w), min(B[3], oy + h)
        if x1 - x0 < 2 or y1 - y0 < 2:
            return None
        return (slice(y0 - B[1], y1 - B[1]), slice(x0 - B[0], x1 - B[0])), (slice(y0 - oy, y1 - oy), slice(x0 - ox, x1 - ox))

    def _d_afuera(self, tt):
        a = self.af
        z = a and self._zona(a["B"])
        if not z:
            return
        b, r = z
        amp, fase = a["amp"][b], a["fase"][b]
        dx = amp * (np.sin(1.1 * tt + fase) * (0.75 + 0.25 * math.sin(0.31 * tt)) + 0.3 * np.sin(2.7 * tt + 1.7 * fase))
        h, w = amp.shape
        gx, gy = np.meshgrid(np.arange(b[1].start, b[1].stop, dtype=np.float32), np.arange(b[0].start, b[0].stop, dtype=np.float32))
        gx = gx - dx.astype(np.float32)
        im = cv2.remap(a["im"], gx, gy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        ci = cv2.remap(a["cielo"], gx, gy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        # nubes: franjas de 13 unidades de alto (cada franja corrida, para que no se repitan una sobre otra)
        nh, nw = self.nub.shape
        fr_ = (12.0 - a["v"][b]) / 13.0
        piso_ = np.floor(fr_)
        mu = np.mod(((a["u"][b] - 0.45 * tt) / 40.0 + 0.37 * piso_) * nw, nw).astype(np.float32)
        mv = ((fr_ - piso_) * nh).astype(np.float32)
        n = cv2.remap(self.nub, mu, mv, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP) * (a["v"][b] > 1) * ci * 0.94
        s = cv2.remap(self.nsom, mu, mv, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
        col = np.dstack([226 + 29 * s, 238 + 17 * s, np.full_like(s, 255)])
        im = im + (col - im) * n[..., None]
        m = a["m"][b]
        self.A[r] = np.clip(self.A[r] * (1 - m) + im * m, 0, 255).astype(np.uint8)

    def _d_cortinas(self, tt):
        for c in self.cor:
            z = self._zona(c["B"])
            if not z:
                continue
            b, r = z
            k = c["k"]
            raf = 0.62 + 0.38 * math.sin(0.41 * tt + 0.6)  # la brisa afloja y vuelve
            filas = c["baja"][b[0]]
            u = c["u"][b]
            # la onda baja por la tela: arriba casi nada, abajo más tarde y más
            dx = c["amp"][b[0]] * (raf * np.sin(1.35 * tt - 1.5 * filas + 0.7 * k) * (0.75 + 0.25 * np.cos(4 * u)) + 0.35 * raf +
                                   0.28 * np.sin(2.6 * tt - 3.2 * filas + 5.5 * u + k))
            gx = (c["gx"][b] - dx).astype(np.float32)
            gy = c["gy"][b]
            m = cv2.remap(c["m"], gx, gy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)[..., None]
            t = cv2.remap(c["tela"], gx, gy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
            t *= (1 + 0.06 * c["baja"][b[0]] * np.sin(2.6 * tt - 3.2 * filas + 5.5 * u + k + 1.2))[..., None]  # pliegues
            era = c["era"][b][..., None]
            act = self.A[r].astype(np.float32)
            base = act * (1 - era) + c["fondo"][b] * era
            ad = c["adel"][b]
            self.A[r] = np.clip((base * (1 - m) + t * m) * (1 - ad) + act * ad, 0, 255).astype(np.uint8)

    def _d_sol(self, tt):
        if self.Bl is None:
            return
        q, (x0, y0, x1, y1) = self.q, self.Bl
        z = self._zona((x0 * q, y0 * q, x1 * q, y1 * q))
        if not z:
            return
        col, f = LUZ[self.c["cielo"]]
        m = self.luz[y0:y1, x0:x1]
        if self.c["cielo"] == "dia":  # las hojas del árbol de afuera hacen una sombra que se mueve
            sw = 0.10 * math.sin(1.1 * tt) + 0.05 * math.sin(2.7 * tt)
            ho = cv2.remap(self.hojas, np.mod((self.hx[y0:y1, x0:x1] + sw) * 62, 256).astype(np.float32),
                           np.mod((self.hz[y0:y1, x0:x1] + 0.4 * sw) * 62, 256).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
            m = m * (0.68 + 0.32 * ho) * self.nube(tt)
        else:
            m = m * (0.9 + 0.1 * math.sin(0.5 * tt))
        b, r = z
        w, h = b[1].stop - b[1].start, b[0].stop - b[0].start
        M = np.float32([[1 / q, 0, b[1].start / q], [0, 1 / q, b[0].start / q]])
        m = cv2.warpAffine(m, M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP) * f
        k = [v_ / 255 for v_ in col]  # aclara hacia el color del sol sin quemar los blancos
        tib = None
        if self.tibia is not None:
            tib = cv2.warpAffine(self.tibia[y0:y1, x0:x1], M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP) * (0.42 + 0.03 * math.sin(tt * 1.3))
        gan = cv2.merge([cv2.addWeighted(m, -0.07 * v_, m, 0, 1.0) for v_ in k])
        suma = cv2.merge([m * (158.1 * v_) + (0 if tib is None else tib * t_) for v_, t_ in zip(k, (255, 176, 96))])
        self.A[r] = cv2.add(cv2.multiply(np.ascontiguousarray(self.A[r]), gan, dtype=cv2.CV_32F), suma, dtype=cv2.CV_8U)

    def _poli(self, pts, col, prof):
        """Polígono de puntos del mundo, con borde suave; se dibuja si nada lo tapa."""
        if self.c["cielo"] == "noche":
            col = (col[0] * 0.62, col[1] * 0.6, min(255, col[2] * 0.72 + 30))
        p = [self.pt(*a) for a in pts]
        cx, cy = sum(a[0] for a in p) / len(p), sum(a[1] for a in p) / len(p)
        if min(a[2] for a in p) < 0.3 or not self._ve(cx, cy, prof):
            return
        q = np.array([[(a[0] - self.org[0]) * 16, (a[1] - self.org[1]) * 16] for a in p])
        if np.abs(q).max() > 16 * 20000:
            return
        cv2.fillPoly(self.A, [np.round(q).astype(np.int32)], tuple(int(v) for v in col), cv2.LINE_AA, 4)

    def _d_reloj(self, tt):
        R = self.c.get("reloj")
        if not R:
            return
        (x, y, z), r = R["c"], R["r"]
        prof = self.pt(x, y, z)[2]
        if prof < 0.3:
            return

        def en(a, b):  # a = hacia la derecha del reloj, b = hacia arriba
            return (x + a, y, z + b) if R["eje"] == "x" else (x, y + a, z + b)

        def aguja(ang, largo, ancho, col, cola=0.18):
            s_, c_ = math.sin(ang), math.cos(ang)
            f = [(-ancho, -cola * largo), (ancho, -cola * largo), (ancho * 0.9, largo * 0.8), (0, largo), (-ancho * 0.9, largo * 0.8)]
            self._poli([en(a * c_ + b * s_, -a * s_ + b * c_) for a, b in f], col, prof)
        if "pendulo" in R:
            yp, zp, L = R["pendulo"]
            a = 0.30 * math.sin(math.tau * tt / 1.6)
            s_, c_ = math.sin(a), math.cos(a)
            pr = self.pt(x, yp, zp)[2]
            pp = lambda u, v: (x + u * c_ + v * s_, yp, zp + u * s_ - v * c_)  # noqa: E731
            self._poli([pp(-0.022, 0), pp(0.022, 0), pp(0.022, L), pp(-0.022, L)], (200, 150, 60), pr)
            for rr, dd, col in [(0.15, 0, (214, 150, 40)), (0.132, 0.008, (255, 205, 75)), (0.075, 0.04, (255, 230, 140)), (0.03, 0.065, (255, 252, 225))]:
                cx_, cz_ = x + L * s_ - dd, zp - L * c_ + dd
                self._poli([(cx_ + rr * math.cos(t), yp, cz_ + rr * math.sin(t)) for t in np.linspace(0, math.tau, 28, endpoint=False)], col, pr)
        hora = self.c.get("hora", 10.15) + tt / 3600
        k = math.floor(tt) + float(_suave((tt % 1.0) / 0.14)) - 1  # el segundero salta de a uno, como los de verdad
        g = R["col"]
        aguja(hora / 12 * math.tau, 0.62 * r, 0.036, g[0])
        aguja((hora % 1) * math.tau, r, 0.026, g[0])
        aguja(k / 60 * math.tau, 1.02 * r, 0.010, g[1])
        for rr, col in ((0.05, g[1]), (0.02, (255, 245, 225))):
            self._poli([en(rr * math.cos(t), rr * math.sin(t)) for t in np.linspace(0, math.tau, 20, endpoint=False)], col, prof)

    # ------------------------------------------------------------------ brillos y cosas que flotan (sobre el cuadro final)
    def brillos(self, bola, k, tt):
        """bola(px, py, r, color, opacidad) dibuja en el cuadro; k(px, py) pasa del fondo entero al cuadro -> x, y, escala."""
        c, v = self.c, self.c["ventana"]

        def en(x, y, z, r, col, a, tol=0.15):
            px, py, zz = self.pt(x, y, z)
            if zz > 0.4 and a > 2 and self._ve(px, py, zz, tol):
                X, Y, e = k(px, py)
                bola(X, Y, r * self.V.fv * self.s / zz * e, col, a)
        if c["cielo"] == "noche" and c.get("luna"):
            x, y, z = c["luna"]
            for r, a in ((1.25, 70), (0.75, 95)):  # resplandor de la luna
                en(x, y, z, r, (170, 192, 255), a * (0.92 + 0.08 * math.sin(tt * 0.7)), tol=0.3)
            en(x, y, z, 0.47, (255, 248, 214), 70, tol=0.3)
            for n, (x, z) in enumerate(_ESTRELLAS):
                a = 0.5 + 0.5 * math.sin(tt * (1.1 + (n * 0.37) % 1.3) + n * 2.4)
                en(x, 8.44, z, 0.15, (225, 232, 255), 150 * a ** 2, tol=0.04)
                en(x, 8.44, z, 0.05, (255, 253, 235), 230 * a ** 2, tol=0.04)
            q = (tt % 19.0) / 0.9  # cada tanto, una estrella fugaz
            if q < 1:
                for j in range(9):
                    f = q - j * 0.035
                    if 0 < f < 1:
                        en(1.8 + 1.5 * f, 8.44, 5.45 - 0.75 * f, 0.055 - 0.004 * j, (255, 252, 230), 230 * (1 - j / 9) * math.sin(math.pi * q), tol=0.04)
        if c["cielo"] == "nieve":
            for n, (a1, a2, a3, a4) in enumerate(_AZAR[:34]):
                y = 8.44 if "cuarto" in self.theme else 9.6 + 6 * a1
                f = (tt * (0.10 + 0.05 * a2) + a3) % 1.0
                x = v["x0"] + (v["x1"] - v["x0"]) * (0.03 + 0.94 * a4) + 0.07 * math.sin(tt * 0.9 + n * 1.7)
                z = v["z1"] - 0.05 - (v["z1"] - v["z0"] - 0.1) * f
                en(x, y, z, 0.05 + 0.03 * ((n * 0.71) % 1.0), (255, 255, 255), 235 * min(1, 8 * f, 8 * (1 - f)), tol=0.04)
        if c.get("polvo") and c["cielo"] != "nieve":
            sol = self.nube(tt) if c["cielo"] == "dia" else 0.7
            sx, sz = c["sol"]
            for n, (a1, a2, a3, _) in enumerate(_AZAR[:20]):  # flotan adentro del rayo de luz
                t = 1.0 + 5.2 * a1
                x = v["x0"] + (v["x1"] - v["x0"]) * ((a2 + 0.03 * math.sin(tt * 0.23 + n)) % 1.0) + sx * t
                z = v["z0"] + (v["z1"] - v["z0"]) * ((a3 + 0.012 * tt) % 1.0) + sz * t + 0.08 * math.sin(tt * 0.5 + n * 2.1)
                if z > 0.15:
                    a = 0.5 + 0.5 * math.sin(tt * 0.8 + n * 1.9)
                    en(x, v["y"] - t, z, 0.03, (255, 244, 205) if c["cielo"] == "dia" else (205, 220, 255), 125 * a * sol)
        if "vapor" in c:
            x, y, z = c["vapor"]
            for n in range(6):
                f = (tt / 3.4 + n / 6) % 1.0
                en(x + 0.13 * math.sin(4.2 * f + tt * 0.8 + n) * (0.4 + f), y, z + 1.15 * f, 0.13 + 0.24 * f, (255, 255, 255),
                   105 * min(1, 5 * f) * (1 - f) ** 1.2, tol=0.5)
        for (x, y, z), r, f, _ in c.get("lamparas", []):
            l_ = f * (0.93 + 0.05 * math.sin(tt * 1.3) + 0.02 * math.sin(tt * 3.1))
            en(x, y, z, r, (255, 176, 92), 48 * l_, tol=0.9)
            en(x, y, z, 0.55 * r, (255, 214, 140), 30 * l_, tol=0.9)
        if "horno" in c:
            en(*c["horno"], 1.0, (255, 170, 80), 42 * (0.65 + 0.35 * math.sin(tt * 2.1) * math.sin(tt * 0.9 + 1)), tol=0.4)
