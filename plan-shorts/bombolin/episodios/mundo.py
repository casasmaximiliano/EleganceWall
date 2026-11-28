"""Mundo 3D (contrato en mundo3d.md): los escenarios se ven como habitaciones con varias cámaras.

Cada escenario está renderizado UNA vez por vista (color + profundidad + JSON con la cámara). Acá:
- Vista: la cámara de Blender de esa vista (proyección de puntos del mundo a píxeles de la salida, de la salida al
  piso), el color y la profundidad escalados a la resolución de salida (en caché, se calculan una sola vez).
- Escena: lo que pasa en una escena con dict(mode="mundo"): dónde está cada personaje en cada instante (lugar
  inicial, caminatas que esquivan salir del piso caminable, reparto automático sin taparse) y qué vista se ve
  en cada frase. Todo se precalcula al armar el Painter: cada cuadro es función pura del tiempo (el render se
  reparte en procesos).

Coordenadas: mundo de Blender (z arriba, piso en piso_z). Ángulos en radianes. Independiente de la resolución:
las vistas se escalan a la salida «cubriendo» el cuadro (en vertical se recorta a lo ancho).
"""
import json
import math
import os

import numpy as np
from PIL import Image

# carpeta de vistas: BOMBOLIN_VISTAS o $SCRATCH/vistas
VISTAS_DIR = os.environ.get("BOMBOLIN_VISTAS") or (os.path.join(os.environ["SCRATCH"], "vistas")
                                                    if os.environ.get("SCRATCH") else None)
CHARS = ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU")
# alto en el mundo si el JSON no lo trae (mismas proporciones que BASE_H en episode.py)
ALTO_DEF = {"PIPO": 1.5, "TOTO": 1.35, "LULA": 0.95, "ZUMBI": 0.8, "ABU": 1.5}
VUELO_DEF = {"LULA": 0.9, "ZUMBI": 0.8}
EPS_OCL = 0.30   # lo que está apenas delante de los pies (alfombra, zócalo) no tapa: margen en unidades del mundo
SUAVE_OCL = 0.12  # borde suave de la oclusión (unidades del mundo)


def _rot_euler(rx, ry, rz):
    """Matriz de rotación de Blender para euler XYZ (R = Rz · Ry · Rx)."""
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Rz @ Ry @ Rx


def temas_disponibles(theme):
    """Vistas que existen para un tema (diccionario nombre → ruta del JSON)."""
    out = {}
    if not VISTAS_DIR or not os.path.isdir(VISTAS_DIR):
        return out
    for f in os.listdir(VISTAS_DIR):
        if f.startswith(theme + "_") and f.endswith(".json"):
            name = f[len(theme) + 1:-5]
            if os.path.exists(os.path.join(VISTAS_DIR, f"{theme}_{name}.png")):
                out[name] = os.path.join(VISTAS_DIR, f)
    return out


_VISTAS = {}


def vista(theme, name):
    k = (theme, name)
    if k not in _VISTAS:
        p = os.path.join(VISTAS_DIR, f"{theme}_{name}.json")
        _VISTAS[k] = Vista(p) if os.path.exists(p) else None
    return _VISTAS[k]


class Vista:
    def __init__(self, path):
        self.cfg = cfg = json.load(open(path))
        self.base = path[:-5]
        self.Wv, self.Hv = cfg["res"]
        cam = cfg["camara"]
        self.loc = np.array(cam["loc"], float)
        self.R = _rot_euler(*cam["rot_euler"])
        self.right, self.up, self.fwd = self.R[:, 0], self.R[:, 1], -self.R[:, 2]
        mx = max(self.Wv, self.Hv)  # sensor «auto»: el lado más largo
        self.fv = cam["lens_mm"] / cam.get("sensor_w_mm", 36.0) * mx
        sh = cam.get("shift", [0, 0])
        self.cxv, self.cyv = self.Wv / 2 + sh[0] * mx, self.Hv / 2 - sh[1] * mx
        self.near, self.far = cfg.get("near", 0.1), cfg.get("far", 80.0)
        self.piso = cfg.get("piso_z", 0.0)
        self.lugares = {k: tuple(v) for k, v in cfg.get("lugares", {}).items()}
        self.caminable = [tuple(p) for p in cfg.get("caminable", [])]  # parte del piso que se ve entera en esta vista
        self.caminable_mundo = [tuple(p) for p in cfg.get("caminable_mundo") or cfg.get("caminable", [])]
        self.alto = dict(ALTO_DEF, **cfg.get("alto_personajes", {}))
        self.vuelo = dict(VUELO_DEF, **cfg.get("vuelo", {}))
        self._cache = {}

    # --- mapeo vista → salida (cubrir el cuadro; ox = corrimiento horizontal en píxeles de la vista)
    def mapping(self, W, H, ox=0.0):
        s = max(W / self.Wv, H / self.Hv)
        x0 = (W - self.Wv * s) / 2 - ox * s
        lim = max(0.0, (self.Wv * s - W) / 2)
        x0 = min(max(x0, (W - self.Wv * s) / 2 - lim), (W - self.Wv * s) / 2 + lim)
        return s, x0, (H - self.Hv * s) / 2

    def project(self, P, W, H, ox=0.0):
        """Punto(s) del mundo → (u, v, profundidad) en píxeles de la salida. P: (..., 3)."""
        s, x0, y0 = self.mapping(W, H, ox)
        d = np.asarray(P, float) - self.loc
        z = d @ self.fwd
        z = np.maximum(z, 1e-3)
        u = (self.cxv + self.fv * (d @ self.right) / z) * s + x0
        v = (self.cyv - self.fv * (d @ self.up) / z) * s + y0
        return u, v, z

    def ppu(self, depth, W, H):
        """Píxeles de la salida por unidad del mundo a esa profundidad."""
        return self.fv * self.mapping(W, H)[0] / depth

    def to_floor(self, u, v, W, H, ox=0.0, z=None):
        """Píxel de la salida → punto del piso (x, y) o None si el rayo no toca el piso."""
        s, x0, y0 = self.mapping(W, H, ox)
        xv, yv = (u - x0) / s, (v - y0) / s
        ray = self.fwd + self.right * (xv - self.cxv) / self.fv - self.up * (yv - self.cyv) / self.fv
        zz = self.piso if z is None else z
        if abs(ray[2]) < 1e-6:
            return None
        t = (zz - self.loc[2]) / ray[2]
        if t <= 0:
            return None
        p = self.loc + ray * t
        return float(p[0]), float(p[1])

    # --- imágenes escaladas (en caché por resolución y recorte)
    def color(self, W, H, ox=0.0):
        k = ("c", W, H, round(ox))
        if k not in self._cache:
            s, x0, y0 = self.mapping(W, H, ox)
            im = Image.open(self.base + ".png").convert("RGBA")
            sw, shh = max(1, round(self.Wv * s)), max(1, round(self.Hv * s))
            if (sw, shh) != im.size:
                im = im.resize((sw, shh), Image.LANCZOS)
            out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            out.paste(im, (round(x0), round(y0)))
            self._cache[k] = out
        return self._cache[k]

    def depth(self, W, H, ox=0.0):
        """Profundidad (z de vista, float32 H×W) a la resolución de salida; cielo = inf."""
        k = ("z", W, H, round(ox))
        if k not in self._cache:
            s, x0, y0 = self.mapping(W, H, ox)
            pz = self.base + "_z.png"
            if os.path.exists(pz):
                raw = np.asarray(Image.open(pz)).astype(np.float32)
                if raw.ndim == 3:
                    raw = raw[..., 0]
                dmax = 65535.0 if raw.max() > 255 else 255.0
                d = self.near + raw / dmax * (self.far - self.near)
                d[raw >= dmax - 0.5] = np.inf
            else:  # sin profundidad: solo el piso (y lo demás «al infinito»)
                d = self._floor_depth()
            dd = Image.fromarray(d.astype(np.float32), "F")
            sw, shh = max(1, round(self.Wv * s)), max(1, round(self.Hv * s))
            if (sw, shh) != dd.size:
                dd = dd.resize((sw, shh), Image.NEAREST)
            out = np.full((H, W), np.inf, np.float32)
            a = np.asarray(dd)
            X0, Y0 = round(x0), round(y0)
            xs0, ys0 = max(0, -X0), max(0, -Y0)
            xd0, yd0 = max(0, X0), max(0, Y0)
            w = min(W - xd0, a.shape[1] - xs0)
            h = min(H - yd0, a.shape[0] - ys0)
            out[yd0:yd0 + h, xd0:xd0 + w] = a[ys0:ys0 + h, xs0:xs0 + w]
            self._cache[k] = out
        return self._cache[k]

    def _floor_depth(self):
        yy, xx = np.mgrid[0:self.Hv, 0:self.Wv].astype(np.float32)
        rx = (xx - self.cxv) / self.fv
        ry = -(yy - self.cyv) / self.fv
        rz = self.fwd[2] + self.right[2] * rx + self.up[2] * ry  # componente z del rayo (con z de vista = 1)
        t = (self.piso - self.loc[2]) / np.where(np.abs(rz) < 1e-6, -1e-6, rz)
        return np.where(t > 0, t, np.inf).astype(np.float32)


# ------------------------------------------------------------------ piso caminable
def _inside(p, poly):
    if not poly:
        return True
    x, y = p
    ins = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            ins = not ins
    return ins


def _closest_inside(p, poly, margin=0.35):
    """El punto del piso caminable más cercano a p, corrido un poco hacia adentro del borde (por la normal del
    borde más cercano, así nunca queda justo sobre el borde)."""
    if not poly or _inside(p, poly):
        return (float(p[0]), float(p[1]))
    P = np.array(p, float)
    cands = []
    n = len(poly)
    for i in range(n):
        a, b = np.array(poly[i], float), np.array(poly[(i + 1) % n], float)
        ab = b - a
        L = max(1e-9, float(np.hypot(*ab)))
        t = max(0.0, min(1.0, float((P - a) @ ab / (L * L))))
        q = a + ab * t
        cands.append((float(np.hypot(*(q - P))), q, np.array([-ab[1], ab[0]]) / L))
    cands.sort(key=lambda c: c[0])
    for _, q, nrm in cands[:4]:
        for sgn in (1, -1):
            for k in (1.0, 0.5, 2.0):
                r = q + sgn * nrm * margin * k
                if _inside(r, poly):
                    return float(r[0]), float(r[1])
    q = cands[0][1]
    return float(q[0]), float(q[1])


def _seg_ok(a, b, poly):
    if not poly:
        return True
    n = max(2, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 0.1))
    return all(_inside((a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n), poly) for k in range(n + 1))


def camino(a, b, poly, margin=0.35):
    """Camino dentro del polígono caminable de a a b (recto si se puede; si no, por los vértices: grafo de
    visibilidad con los vértices corridos hacia adentro)."""
    b = _closest_inside(b, poly, margin)
    a = _closest_inside(a, poly, margin)
    if _seg_ok(a, b, poly):
        return [a, b]
    n = len(poly)
    nodes = [a, b]
    for i in range(n):
        p0, p1, p2 = (np.array(poly[(i - 1) % n], float), np.array(poly[i], float), np.array(poly[(i + 1) % n], float))
        e1 = (p1 - p0) / max(1e-9, np.hypot(*(p1 - p0)))
        e2 = (p2 - p1) / max(1e-9, np.hypot(*(p2 - p1)))
        bis = (e2 - e1)
        if np.hypot(*bis) < 1e-6:
            bis = np.array([-e1[1], e1[0]])
        bis = bis / np.hypot(*bis)
        for sgn in (1, -1):
            q = p1 + sgn * bis * margin * 1.5
            if _inside(q, poly):
                nodes.append((float(q[0]), float(q[1])))
                break
    import heapq
    dist = {0: 0.0}
    prev = {}
    pq = [(0.0, 0)]
    while pq:
        d, i = heapq.heappop(pq)
        if i == 1:
            break
        if d > dist.get(i, 1e18):
            continue
        for j in range(len(nodes)):
            if j == i or not _seg_ok(nodes[i], nodes[j], poly):
                continue
            nd = d + math.hypot(nodes[j][0] - nodes[i][0], nodes[j][1] - nodes[i][1])
            if nd < dist.get(j, 1e18):
                dist[j], prev[j] = nd, i
                heapq.heappush(pq, (nd, j))
    if 1 not in prev:
        return [a, b]
    path, k = [nodes[1]], 1
    while k != 0:
        k = prev[k]
        path.append(nodes[k])
    return path[::-1]


# ------------------------------------------------------------------ escena
class Escena:
    """Plan de una escena en el mundo 3D: vistas por frase y recorrido de cada personaje (función del tiempo)."""

    def __init__(self, theme, cfg, items, ev_times, t0, W, H, alto_px=None):
        self.theme = theme
        self.W, self.H = W, H
        names = temas_disponibles(theme)
        self.vistas = {n: vista(theme, n) for n in names}
        self.ok = "general" in self.vistas
        if not self.ok:
            return
        g = self.vistas["general"]
        self.g = g
        self.lugares = {}
        for v in self.vistas.values():
            for k, p in v.lugares.items():
                self.lugares.setdefault(k, p)
        self.poly = g.caminable_mundo
        self.alto, self.vuelo = g.alto, g.vuelo
        # --- vistas por frase: (t desde, vista, transición)
        cams = sorted([c for c in cfg.get("cam", [])], key=lambda c: c.get("frm", 0))
        self.cams = [(t0, "general", "corte")]
        for c in cams:
            fr = c.get("frm", 0)
            t = t0 if fr <= 0 else (ev_times[fr] if fr < len(ev_times) else None)
            if t is None or c["vista"] not in self.vistas:
                continue
            if t <= t0 + 1e-6:
                self.cams[0] = (t0, c["vista"], "corte")
            else:
                self.cams.append((t, c["vista"], c.get("trans", "circulo")))
        # --- recorte horizontal en vertical: centrado en los personajes (lo calcula start())
        self.ox = {}
        # --- lugares iniciales y caminatas
        pos = {}
        for p in cfg.get("pos", []):
            pos[p["who"]] = self._pt(p.get("at"), p.get("libre", False))
        auto = [w for w in items if w not in pos]
        self._auto_layout(items, pos, auto)
        self.tracks = {}
        walks = sorted(cfg.get("walk", []), key=lambda w: w.get("frm", 0))
        finales = {w: pos[w] for w in items}
        for who in items:
            segs, cur = [], pos[who]
            for wk in walks:
                if wk["who"] != who:
                    continue
                fr = wk.get("frm", 0)
                t = (ev_times[fr] if fr < len(ev_times) else None) if fr > 0 else t0 + 0.6
                if t is None:
                    continue
                t += wk.get("delay", 0.0)
                if segs:  # no empieza una caminata antes de terminar la anterior
                    t = max(t, segs[-1]["t1"] + 0.1)
                libre = wk.get("libre", False)
                tgt = self._pt(wk.get("to"), libre)
                # si otro ya está (o va a estar) en ese lugar, se para al lado
                for o, q in finales.items():
                    if o != who and not libre and math.hypot(q[0] - tgt[0], q[1] - tgt[1]) < 0.9 * self._ancho(who, o):
                        tgt = self._al_lado(tgt, q, who, o)
                if libre:  # fuera del piso caminable (asomarse detrás de un mueble): camina por adentro y sale al final
                    path = camino(cur, _closest_inside(tgt, self.poly), self.poly) + [tgt]
                else:
                    path = camino(cur, tgt, self.poly)
                L = [0.0]
                for a, b in zip(path, path[1:]):
                    L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
                vel = wk.get("vel", 1.6 * self.alto.get(who.split(":")[0], 1.3))  # en alturas por segundo
                dur = wk.get("dur") or max(0.9, L[-1] / max(0.2, vel))
                segs.append(dict(t0=t, t1=t + dur, path=np.array(path), L=np.array(L)))
                cur = path[-1]
                finales[who] = cur
            self.tracks[who] = dict(p0=pos[who], segs=segs)

    def _ancho(self, a, b):
        return 0.5 * (self.alto.get(a, 1.3) + self.alto.get(b, 1.3)) * 0.9

    def _al_lado(self, tgt, q, who, o):
        d = self._ancho(who, o)
        for dx in (-d, d, -2 * d, 2 * d):
            c = (q[0] + dx, q[1])
            if _inside(c, self.poly):
                return c
        return tgt

    def _pt(self, at, libre=False):
        """Lugar con nombre o (x, y) → punto del piso (dentro del caminable salvo libre=True)."""
        if at is None:
            return (0.0, 0.0)
        if isinstance(at, str):
            if at not in self.lugares:
                print(f"AVISO mundo: lugar «{at}» no existe en {self.theme} ({', '.join(self.lugares)})", flush=True)
                at = self.lugares.get("centro", (0.0, 0.0))
            else:
                at = self.lugares[at]
        p = (float(at[0]), float(at[1]))
        return p if libre else self._closest(p)

    def _closest(self, p):
        return _closest_inside(p, self.poly)

    def _auto_layout(self, items, pos, auto):
        """Reparte a los que no tienen lugar: en fila sobre el piso visible de la vista inicial, en los huecos
        que dejan los que sí tienen lugar (nunca uno delante de la cara de otro)."""
        if not auto:
            return
        W, H = self.W, self.H
        v0 = self.vistas[self.cams[0][1]]
        land = W > H
        row_y = 0.95 * H if land else 0.80 * H
        ocup = []  # (u, medio ancho) de los ya ubicados
        for w, p in pos.items():
            u, _, z = v0.project((p[0], p[1], v0.piso), W, H)
            ocup.append((float(u), 0.38 * self.alto.get(w.split(":")[0], 1.2) * v0.ppu(float(z), W, H)))
        k = len(items)
        x0, x1 = (0.12 * W, 0.88 * W) if land else (0.08 * W, 0.92 * W)
        base = {w: x0 + (x1 - x0) * (items.index(w) + 0.5) / k for w in auto}
        for w in auto:
            fl = v0.to_floor(base[w], row_y, W, H)
            if fl is None:
                fl = (0.0, 0.0)
            z = v0.project((fl[0], fl[1], v0.piso), W, H)[2]
            hw = 0.38 * self.alto.get(w.split(":")[0], 1.2) * v0.ppu(float(z), W, H)
            best, bs = base[w], -1e9
            for u in np.linspace(x0, x1, 61):
                gap = min([abs(u - ou) - (hw + oh) for ou, oh in ocup] or [W])
                sc = min(gap, 0.05 * W) - 0.15 * abs(u - base[w])
                if sc > bs:
                    bs, best = sc, u
            fl = v0.to_floor(best, row_y, W, H) or (0.0, 0.0)
            pos[w] = self._closest(fl)
            ocup.append((best, hw))

    # --- consultas por cuadro (funciones puras del tiempo)
    def vista_at(self, tt):
        """(nombre de la vista, segundos desde el cambio, transición)."""
        cur = self.cams[0]
        for c in self.cams:
            if c[0] <= tt:
                cur = c
        return cur[1], tt - cur[0], cur[2]

    def track(self, who, tt):
        """(x, y, velocidad 0..1, dirección (dx, dy) en el mundo, distancia recorrida). Quieto, la dirección es la
        de la última caminata (para que siga mirando hacia donde fue); (0, 0) si nunca caminó."""
        tr = self.tracks.get(who)
        if tr is None:
            return 0.0, 0.0, 0.0, (0.0, 0.0), 0.0
        p, walked, last = tr["p0"], 0.0, (0.0, 0.0)
        for s in tr["segs"]:
            if tt < s["t0"]:
                break
            path, L = s["path"], s["L"]
            if tt >= s["t1"]:
                p = tuple(path[-1])
                walked += L[-1]
                dv = path[-1] - path[-2]
                last = tuple(dv / max(1e-9, np.hypot(*dv)))
                continue
            k = (tt - s["t0"]) / (s["t1"] - s["t0"])
            # arranca y frena suave (pero camina casi todo el tiempo a velocidad pareja)
            e = _ease(k)
            dist = e * L[-1]
            j = min(len(L) - 2, int(np.searchsorted(L, dist, side="right") - 1))
            seg = max(1e-9, L[j + 1] - L[j])
            q = path[j] + (path[j + 1] - path[j]) * (dist - L[j]) / seg
            dirv = (path[j + 1] - path[j]) / seg
            vel = min(1.0, (_ease(min(1, k + 0.01)) - _ease(max(0, k - 0.01))) / 0.02 / 1.25)
            return float(q[0]), float(q[1]), max(0.0, min(1.0, vel * 1.2)), (float(dirv[0]), float(dirv[1])), walked + dist
        return float(p[0]), float(p[1]), 0.0, (float(last[0]), float(last[1])), walked

    def offset_x(self, name, W, H):
        """Corrimiento horizontal del recorte cuando la salida es más angosta que la vista (vertical)."""
        k = (name, W, H)
        if k not in self.ox:
            v = self.vistas[name]
            ox = 0.0
            if W / H < v.Wv / v.Hv - 1e-3:
                us = [v.project((p["p0"][0], p["p0"][1], v.piso), v.Wv, v.Hv)[0] for p in self.tracks.values()]
                if us:
                    ox = float(np.mean(us)) - v.Wv / 2
            self.ox[k] = ox
        return self.ox[k]


def _ease(k):
    """Avance con arranque y frenada suaves (rampas de 18 % al principio y al final)."""
    a = 0.18
    k = max(0.0, min(1.0, k))
    vmax = 1 / (1 - a)
    if k < a:
        return 0.5 * vmax * k * k / a
    if k > 1 - a:
        r = 1 - k
        return 1 - 0.5 * vmax * r * r / a
    return 0.5 * vmax * a + vmax * (k - a)


def oclusion(alpha, D, x, y, depth):
    """Multiplica el alfa (array uint8/float h×w de un recorte pegado en x, y) por la visibilidad: se tapa donde el
    escenario está más cerca de la cámara que el personaje (profundidad por píxel D)."""
    h, w = alpha.shape
    H, W = D.shape
    X0, Y0, X1, Y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if X1 <= X0 or Y1 <= Y0:
        return alpha
    d = D[Y0:Y1, X0:X1]
    m = np.clip((d - (depth - EPS_OCL)) / SUAVE_OCL, 0.0, 1.0)
    out = alpha.astype(np.float32).copy()
    out[Y0 - y:Y1 - y, X0 - x:X1 - x] *= m
    return out
