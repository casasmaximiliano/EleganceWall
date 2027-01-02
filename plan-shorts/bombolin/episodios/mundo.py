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
from collections import OrderedDict
import math
import os

import numpy as np
from PIL import Image

import solidos as SO

# carpeta de vistas: BOMBOLIN_VISTAS o $SCRATCH/vistas
ANGULOS = os.environ.get("BOMBOLIN_ANGULOS", "1") != "0"   # primeros planos desde el costado (2/1/2027)
A_PEDIDO = {"arriba", "cima", "escalera"}   # tomas especiales de la plaza: la cámara automática nunca las elige sola
VISTAS_DIR = os.environ.get("BOMBOLIN_VISTAS") or (os.path.join(os.environ["SCRATCH"], "vistas")
                                                    if os.environ.get("SCRATCH") else None)
CHARS = ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU")
# alto en el mundo si el JSON no lo trae (mismas proporciones que BASE_H en episode.py)
ALTO_DEF = {"PIPO": 1.5, "TOTO": 1.35, "LULA": 0.95, "ZUMBI": 0.8, "ABU": 1.5}
VUELO_DEF = {"LULA": 0.9, "ZUMBI": 0.8}
# cara de cada personaje en fracciones de su alto (desde arriba): (arriba, abajo), medio ancho, corrimiento en x
# (Abu Tortu tiene la cabeza a la izquierda) y la franja de los ojos (para las escondidas)
FACE = {"PIPO": ((0.02, 0.50), 0.30, 0.0, (0.12, 0.27)), "TOTO": ((0.05, 0.72), 0.42, 0.0, (0.28, 0.45)),
        "LULA": ((0.05, 0.80), 0.50, 0.0, (0.32, 0.50)), "ZUMBI": ((0.15, 0.68), 0.35, 0.0, (0.38, 0.52)),
        "ABU": ((0.0, 0.40), 0.24, -0.39, (0.10, 0.24))}
FACE_G = ((0.0, 0.5), 0.30, 0.0, (0.1, 0.3))
# franja de la boca (fracciones del alto desde arriba): para hablar se le tiene que ver la boca
MOUTH = {"PIPO": (0.33, 0.46), "TOTO": (0.52, 0.68), "LULA": (0.58, 0.76), "ZUMBI": (0.50, 0.64), "ABU": (0.24, 0.36)}
MOUTH_G = (0.30, 0.50)
MOUTH.update({"Rosaura dormida": (0.6, 0.86), "Rosaura": (0.24, 0.42), "Rorro": (0.4, 0.6), "Nino": (0.38, 0.56), "Lolo": (0.38, 0.6), "Añito": (0.52, 0.68), "Añito orejeras": (0.52, 0.68)})
MOUTH.update({"Melchor": (0.48, 0.60), "Gaspar": (0.48, 0.60), "Baltasar": (0.45, 0.56), "Camilo": (0.31, 0.42), "Camilo corona": (0.36, 0.48), "Camilo echado": (0.37, 0.49)})
CORTE_SECO = False  # shorts (redes/corto.py): sin transiciones; el plano vale desde el primer cuadro de la escena
MARGEN_BORDE = 0.05  # cada cara queda adentro con este margen o completamente afuera
META = {1: 0.30, 2: 0.45, 3: 0.25}  # alto del que habla (fracción de H) que busca cada plano: medio, primer plano, seguimiento
NOMBRE_PLANO = {0: "general", 1: "plano medio", 2: "primer plano", 3: "seguimiento"}
CHICO = 0.20         # el que habla por debajo de este alto (fracción de H) en un plano medio/primer plano: AVISO
# invitados gigantes (Rosaura, día 28): nadie los empuja, y tienen su propia cara y su propio ancho
FIJOS = {"Rosaura", "Rosaura dormida"}
FACE.update({"Rosaura dormida": ((0.22, 0.86), 0.42, -0.72, (0.25, 0.5)), "Rosaura": ((0.0, 0.44), 0.26, -0.34, (0.02, 0.18)),
             "Melchor": ((0.20, 0.60), 0.22, -0.03, (0.31, 0.44)), "Gaspar": ((0.20, 0.60), 0.22, -0.03, (0.31, 0.44)), "Baltasar": ((0.20, 0.60), 0.22, -0.03, (0.31, 0.44)), "Camilo": ((0.02, 0.43), 0.22, -0.27, (0.07, 0.24)),
             "Camilo corona": ((0.12, 0.49), 0.21, -0.22, (0.15, 0.30)), "Camilo echado": ((0.0, 0.50), 0.26, -0.39, (0.08, 0.24)),
             "Rorro": ((0.12, 0.62), 0.34, 0.0, (0.2, 0.4)), "Nino": ((0.05, 0.56), 0.36, -0.1, (0.24, 0.42)), "Lolo": ((0.0, 0.6), 0.34, 0.0, (0.02, 0.24)), "Añito": ((0.22, 0.78), 0.4, 0.0, (0.38, 0.52)), "Añito orejeras": ((0.22, 0.78), 0.4, 0.0, (0.38, 0.52))})
ASPECT = {"PIPO": 0.8, "TOTO": 1.0, "LULA": 1.9, "ZUMBI": 1.0, "ABU": 1.44, "Rosaura dormida": 2.14, "Rosaura": 1.09, "Rorro": 0.6, "Melchor": 0.63, "Gaspar": 0.69, "Baltasar": 0.65, "Camilo": 0.91, "Camilo corona": 0.83, "Camilo echado": 1.24, "Nino": 0.9, "Nino dormido": 0.9, "Añito": 0.8, "Añito dormido": 0.8, "Añito orejeras": 0.86, "Lolo": 0.72, "Lolo dormido": 0.72, "Lolo escondido": 0.85}  # ancho / alto del cuerpo entero
NOMBRES = {"bombolín": "PIPO", "bombolin": "PIPO", "toto": "TOTO", "lula": "LULA", "zumbi": "ZUMBI",
           "abu": "ABU", "tortu": "ABU"}
ALTO_INVITADO = lambda key: 1.0  # noqa: E731  (episode.py lo reemplaza por el tamaño de cada invitado)
ASPECTO_OBJETO = lambda sp: 1.0  # noqa: E731  (ancho/alto de cada objeto 3D; episode.py lo reemplaza)
OBJ_MIN = 0.08  # un objeto que hay que mostrar tiene que medir al menos esto (fracción de H) para leerse
VIS_MIN = 0.60     # parte de la cara del que habla que tiene que verse (si no, se reencuadra o se cambia de vista)
MARGEN = 0.08      # margen de seguridad en los bordes del cuadro
Z_MAX = 1.55       # zoom máximo planeado (con el vaivén queda < 1,6; hasta 1,33 el render de 2560 se ve nítido)
RITMO = os.environ.get("BOMBOLIN_RITMO", "1") != "0"  # cortes automáticos (1/1/2027); los videos ya publicados no los tienen
RITMO_INI, RITMO_MAX, RITMO_Z = 3.2, 5.0, 2.3  # segundos por plano en los primeros 3 min y después; zoom máximo
RADIO = 0.40       # radio de cada personaje en el piso = RADIO × ancho/alto × alto (separación mínima entre ellos)
EPS_OCL = 0.30   # lo que está apenas delante de los pies (alfombra, zócalo) no tapa: margen en unidades del mundo
SUAVE_OCL = 0.12  # borde suave de la oclusión (unidades del mundo)


def _rot_euler(rx, ry, rz):
    """Matriz de rotación de Blender para euler XYZ (R = Rz · Ry · Rx)."""
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Rz @ Ry @ Rx


def face_box(who, u, v, ppu, alto, vuelo, ojos=False, boca=False):
    """Caja de la cara (o de los ojos, o de la boca) en píxeles de la salida, con los pies en (u, v)."""
    key = who[2:] if who.startswith("G:") else who
    (f0, f1), hw, xo, (e0, e1) = FACE.get(key, FACE_G)
    if ojos:
        f0, f1 = e0, e1
    elif boca:
        f0, f1 = MOUTH.get(key, MOUTH_G)
        hw *= 0.6
    hh = alto * ppu
    top = v - (vuelo + alto) * ppu
    cx = u + xo * hh
    return cx - hw * hh, top + f0 * hh, cx + hw * hh, top + f1 * hh


def visible_frac(box, z, D, win, n=10):
    """Qué parte de la caja se ve: dentro de la ventana (x0, y0, x1, y1) y sin muebles delante (profundidad D)."""
    x0, y0, x1, y1 = box
    H, W = D.shape
    xs = np.linspace(x0, x1, n)
    ys = np.linspace(y0, y1, n)
    X, Y = np.meshgrid(xs, ys)
    ins = (X >= win[0]) & (X <= win[2]) & (Y >= win[1]) & (Y <= win[3])
    Xi = np.clip(X.astype(int), 0, W - 1)
    Yi = np.clip(Y.astype(int), 0, H - 1)
    ok = ins & (D[Yi, Xi] >= z - EPS_OCL)
    return float(ok.mean())


PASO_CORR = 0.05  # s entre muestras de la corrección de lugar (se promedia en ±0,2 s)


def separar(out, W):
    """Nunca uno tapando la cara de otro: entre las caras a la misma altura queda al menos 15 % del ancho de la más
    chica, y el cuerpo del de adelante o de los que vuelan (con el arcoíris de Lula) no cruza la cara de nadie. Se
    corre de costado el que vuela (o el de adelante); si eso lo sacaría del cuadro, se corre el otro.
    out: {quién: dict(px, by, z, ppu, alto, vuelo, vis)} (se modifica px)."""
    def boxes(k):
        o = out[k]
        hh = o["alto"] * o["ppu"]
        fb = face_box(k, o["px"], o["by"], o["ppu"], o["alto"], o["vuelo"])
        hw = 0.55 * ASPECT.get(k[2:] if k.startswith("G:") else k, 0.9) * hh
        top = o["by"] - (o["vuelo"] + o["alto"]) * o["ppu"]
        return fb, (o["px"] - hw, top, o["px"] + hw, top + hh)
    vis = [k for k in out if out[k]["vis"]]
    for _ in range(6):
        moved = False
        for i, a in enumerate(vis):
            for b in vis[i + 1:]:
                if out[a].get("junto") and out[a].get("junto") == out[b].get("junto"):
                    continue  # viajan juntos a propósito (en el carrito, uno encima del otro)
                fa, ba = boxes(a)
                fb, bb = boxes(b)
                fly_a, fly_b = out[a]["vuelo"] > 0, out[b]["vuelo"] > 0
                if fly_a != fly_b:
                    mv, st = (a, b) if fly_a else (b, a)
                else:
                    mv, st = (a, b) if out[a]["z"] < out[b]["z"] else (b, a)
                if out[mv].get("fijo") and not out[st].get("fijo"):
                    mv, st = st, mv
                fm, bm = (fa, ba) if mv == a else (fb, bb)
                fs, bs = (fb, bb) if mv == a else (fa, ba)
                need = 0.0
                if fm[1] < fs[3] and fs[1] < fm[3]:
                    sep = 0.15 * min(fm[2] - fm[0], fs[2] - fs[0])
                    need = max(need, sep - max(fs[0] - fm[2], fm[0] - fs[2]))
                if out[mv]["z"] < out[st]["z"] - 0.3 or out[mv]["vuelo"] > 0:
                    if bm[1] < fs[3] and fs[1] < bm[3]:
                        sep = 0.15 * (fs[2] - fs[0])
                        need = max(need, sep - max(fs[0] - bm[2], bm[0] - fs[2]))
                if need > 0.5:
                    sgn = 1 if out[mv]["px"] >= out[st]["px"] else -1
                    nb = (fm[0] + sgn * need, fm[2] + sgn * need)
                    if (nb[0] < 0.06 * W or nb[1] > 0.94 * W) and not out[st].get("fijo"):  # se saldría del cuadro: se corre el otro
                        out[st]["px"] -= sgn * need
                    else:
                        out[mv]["px"] += sgn * need
                    moved = True
        if not moved:
            break
    separar_cuerpos(out, W)


def separar_cuerpos(out, W):
    """Los que están en el piso no se pisan los cuerpos más de un 20 % del más angosto (si no, uno parece metido
    dentro del otro: Koki en la panza de Bombolín, Bombolín tapando entero a Toto). Se acomoda la fila entera: de
    izquierda a derecha, cada uno queda a la distancia justa de los anteriores con los que comparte altura, y
    después todo el grupo se corre para quedar centrado donde estaba (nadie queda trabado entre dos)."""
    ks = [k for k in out if out[k]["vis"] and out[k]["vuelo"] <= 0 and not out[k].get("fijo")
          and 0.0 <= out[k]["px"] <= W]  # quien está fuera del cuadro no arrastra al resto (26/12)
    if len(ks) < 2:
        return
    info = {}
    for k in ks:
        o = out[k]
        hh = o["alto"] * o["ppu"]
        hw = 0.45 * ASPECT.get(k[2:] if k.startswith("G:") else k, 0.9) * hh
        info[k] = (hw, o["by"] - hh, o["by"])
    orden = sorted(ks, key=lambda k: out[k]["px"])
    p0 = {k: out[k]["px"] for k in ks}
    p = {}
    for i, k in enumerate(orden):
        hw, t, b = info[k]
        x = p0[k]
        for j in orden[:i]:
            hwj, tj, bj = info[j]
            vh = min(b, bj) - max(t, tj)
            if vh <= 0.3 * min(b - t, bj - tj):
                continue
            d = hw + hwj - 0.2 * 2 * min(hw, hwj)
            x = max(x, p[j] + d)
        p[k] = x
    corr = sum(p[k] - p0[k] for k in ks) / len(ks)
    # sin salirse del cuadro; quien está entrando o saliendo no arrastra a los que están quietos (2/1)
    q = {k: 1.0 - min(1.0, out[k].get("anda", 0.0)) for k in ks}
    lo = max(q[k] * (0.04 * W - (p[k] - info[k][0] - corr)) for k in ks)
    hi = max(q[k] * (p[k] + info[k][0] - corr - 0.96 * W) for k in ks)
    if lo > 0:
        corr -= lo
    elif hi > 0:
        corr += hi
    for k in ks:
        out[k]["px"] = p[k] - corr


def postes(out, D, W):
    """Un poste fino (mástil, poste del arco, bandera) que sube justo por detrás de la cabeza parece salir de ella:
    si hay uno a menos de medio ancho de cabeza del borde de la cara, se corre al personaje en pantalla.
    out como en separar (se modifica px). D = profundidad de la vista en la salida."""
    H_, W_ = D.shape
    for k, o in out.items():
        if not o["vis"] or o["z"] < 0.6 or o.get("fijo") or o.get("junto"):  # en un juego, acostado o encima de otro no se corre
            continue
        hh = o["alto"] * o["ppu"]
        top = o["by"] - (o["vuelo"] + o["alto"]) * o["ppu"]
        # se mide desde donde está parado en el mundo, no desde los empujones del momento (2/1): si no, cuando alguien
        # entraba corriendo, el que estaba quieto saltaba de un lado del poste al otro
        fb = face_box(k, o.get("px0", o["px"]), o["by"], o["ppu"], o["alto"], o["vuelo"])
        fw = fb[2] - fb[0]
        if fw < 6:
            continue
        xs = np.linspace(fb[0] - 0.8 * fw, fb[2] + 0.8 * fw, 40)
        ys = np.linspace(top - 0.55 * hh, top + 0.05 * hh, 14)
        xi = np.clip(xs.astype(int), 0, W_ - 1)
        yi = np.clip(ys.astype(int), 0, H_ - 1)
        if ys[-1] < 0:
            continue
        d = D[np.ix_(yi, xi)]
        occ = ((d > o["z"] - 0.3) & (d < o["z"] + 8.0)).mean(0)
        col = occ > 0.75
        j = 0
        cx_h = (fb[0] + fb[2]) / 2
        shift = 0.0
        while j < len(col):
            if not col[j]:
                j += 1
                continue
            j0 = j
            while j < len(col) and col[j]:
                j += 1
            ancho = xs[min(j, len(xs) - 1)] - xs[j0]
            lados = [occ[j0 - 1] if j0 > 0 else 0.0, occ[j] if j < len(col) else 0.0]
            if ancho < 0.35 * fw and max(lados) < 0.45:  # una columna angosta y sola: un poste
                xp = (xs[j0] + xs[min(j, len(xs) - 1)]) / 2
                dx = cx_h - xp
                if abs(dx) < fw:
                    sg = 1 if dx >= 0 else -1
                    if abs(dx) < 0.5 * fw:  # casi en el medio del poste: al lado donde tiene más lugar
                        x0 = o.get("px0", o["px"])
                        otros = [q.get("px0", q["px"]) - x0 for c, q in out.items() if c != k and q["vis"] and not q.get("anda")
                                 and q["vuelo"] <= 0]
                        der = min([v for v in otros if v >= 0] or [W]); izq = min([-v for v in otros if v < 0] or [W])
                        sg = 1 if der >= izq else -1
                    shift = sg * fw - dx
        if shift:
            o["px"] += max(-1.2 * fw, min(1.2 * fw, shift))


def temas_disponibles(theme):
    """Vistas que existen para un tema (diccionario nombre → ruta del JSON)."""
    out = {}
    if not VISTAS_DIR or not os.path.isdir(VISTAS_DIR):
        return out
    for f in os.listdir(VISTAS_DIR):
        if f.startswith(theme + "_") and f.endswith(".json"):
            name = f[len(theme) + 1:-5]
            # «cocina_navidad_der» es del tema cocina_navidad, no una vista de «cocina»
            if "_" in name and any(os.path.exists(os.path.join(VISTAS_DIR, f"{theme}_{name[:i]}_general.json"))
                                   for i, ch in enumerate(name) if ch == "_"):
                continue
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


class _CacheVista(dict):
    """Lo ya calculado de una vista (imagen, profundidad, máscaras), con un tope para todas juntas (28/12): antes no se soltaba nunca y en un
    especial de 48 escenas cada proceso pasaba los 3,5 GB. Se vacían las vistas que hace más que no se usan; si vuelven, se recalculan."""
    TOPE = float(os.environ.get("BOMBOLIN_VISTAS_MB") or 700) * 1e6
    orden, peso = OrderedDict(), {}

    def __hash__(self):
        return id(self)

    def __eq__(self, o):
        return self is o

    def _toca(self):
        _CacheVista.orden[id(self)] = self
        _CacheVista.orden.move_to_end(id(self))

    def clear(self):
        dict.clear(self)
        _CacheVista.peso.pop(id(self), None)

    def __getitem__(self, k):
        self._toca()
        return dict.__getitem__(self, k)

    def __setitem__(self, k, v):
        dict.__setitem__(self, k, v)
        self._toca()
        w = getattr(v, "nbytes", None)
        if w is None:
            w = v.width * v.height * len(v.getbands()) if hasattr(v, "getbands") else 0
        pe = _CacheVista.peso
        pe[id(self)] = pe.get(id(self), 0) + w
        while sum(pe.values()) > self.TOPE and len(_CacheVista.orden) > 2:  # la de ahora y la anterior (transición) quedan siempre
            i, o = _CacheVista.orden.popitem(last=False)
            dict.clear(o)
            pe.pop(i, None)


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
        self._cache = _CacheVista()
        self.ox0 = 0.0  # corrimiento de la ventana en uso (lo pone la Escena en cada instante; en una tira, sigue)
        self.tira = self.Wv / self.Hv > 2.5  # tira ancha (pista «seguimiento», 10240 px): la ventana se mueve
        self.relieve = cfg.get("relieve") or []

    def empujando(self, who, tt):
        """¿Está empujando un objeto (o recién lo dejó)? Entonces no se lo corre en pantalla: las manos se despegarían."""
        ult = None
        for sg in (self.tracks.get(who) or {}).get("segs", []):
            if tt >= sg["t0"]:
                ult = sg
        return bool(ult and (ult.get("wk") or {}).get("_empuja"))

    def terreno(self, x, y):
        """Altura del piso en (x, y) por el relieve del JSON (lomas en campana); 0 si es plano."""
        z = 0.0
        for r in self.relieve:
            if r.get("tipo", "gauss") == "gauss":
                c, sg = r["c"], max(1e-3, r.get("sigma", 1.0))
                z += r.get("alto", 0.0) * math.exp(-((x - c[0]) ** 2 + (y - c[1]) ** 2) / (2 * sg * sg))
        return z

    # --- mapeo vista → salida (cubrir el cuadro; ox = corrimiento horizontal en píxeles de la vista)
    def mapping(self, W, H, ox=None):
        if ox is None:
            ox = self.ox0
        s = max(W / self.Wv, H / self.Hv)
        x0 = (W - self.Wv * s) / 2 - ox * s
        lim = max(0.0, (self.Wv * s - W) / 2)
        x0 = min(max(x0, (W - self.Wv * s) / 2 - lim), (W - self.Wv * s) / 2 + lim)
        return s, x0, (H - self.Hv * s) / 2

    def project(self, P, W, H, ox=None):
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

    def to_floor(self, u, v, W, H, ox=None, z=None):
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
    def angosta(self, W, H):
        """¿La salida es más angosta que la vista (tira, o vertical)? Entonces se escala una vez y se recorta."""
        return self.tira or W / H < self.Wv / self.Hv - 1e-3

    def _tira_x0(self, W, H, ox):
        s, x0, _ = self.mapping(W, H, ox)
        return int(round(x0))

    def color(self, W, H, ox=None):
        if ox is None:
            ox = self.ox0
        if self.angosta(W, H):  # la vista entera escalada una sola vez; cada cuadro recorta su ventana
            kf = ("cf", W, H)
            if kf not in self._cache:
                s = max(W / self.Wv, H / self.Hv)
                im = Image.open(self.base + ".png").convert("RGBA")
                self._cache[kf] = im.resize((max(1, round(self.Wv * s)), max(1, round(self.Hv * s))), Image.LANCZOS)
            x0 = self._tira_x0(W, H, ox)
            return self._cache[kf].crop((-x0, 0, -x0 + W, H))
        return self._color_ventana(W, H, ox)

    def color_tira(self, W, H):
        """La tira entera escalada a la altura de la salida (para armar el fondo una sola vez)."""
        self.color(W, H, 0.0)
        return self._cache[("cf", W, H)]

    def alto_real(self):
        """Alto del dibujo del fondo: el color puede venir en alta (herramienta vistas.py --alta) aunque la cámara y la
        profundidad se midan siempre a la resolución del json."""
        if not hasattr(self, "_alto_real"):
            with Image.open(self.base + ".png") as im:
                self._alto_real = im.height
        return self._alto_real

    def _color_ventana(self, W, H, ox):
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

    def depth(self, W, H, ox=None):
        """Profundidad (z de vista, float32 H×W) a la resolución de salida; cielo = inf."""
        if ox is None:
            ox = self.ox0
        if self.angosta(W, H):
            kf = ("zf", W, H)
            if kf not in self._cache:
                s = max(W / self.Wv, H / self.Hv)
                Wt = max(1, round(self.Wv * s))
                full = self._depth_raw()
                dd = Image.fromarray(full.astype(np.float32), "F").resize((Wt, H), Image.NEAREST)
                self._cache[kf] = np.asarray(dd)
            x0 = self._tira_x0(W, H, ox)
            a = self._cache[kf]
            return a[:H, -x0:-x0 + W]
        k = ("z", W, H, round(ox))
        if k not in self._cache:
            s, x0, y0 = self.mapping(W, H, ox)
            d = self._depth_raw()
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

    def _depth_raw(self):
        pz = self.base + "_z.png"
        if os.path.exists(pz):
            raw = np.asarray(Image.open(pz)).astype(np.float32)
            if raw.ndim == 3:
                raw = raw[..., 0]
            dmax = 65535.0 if raw.max() > 255 else 255.0
            d = self.near + raw / dmax * (self.far - self.near)
            d[raw >= dmax - 0.5] = np.inf
            return d
        return self._floor_depth()  # sin profundidad: solo el piso (y lo demás «al infinito»)

    def floor_depth(self, W, H):
        """Profundidad que tendría el piso solo, a la resolución de salida (para distinguir muebles del piso)."""
        k = ("f", W, H, round(self.ox0) if self.tira else 0)
        if k not in self._cache:
            if self.tira and len(self._cache) > 40:
                for kk_ in [q for q in self._cache if q[0] == "f"]:
                    del self._cache[kk_]
            s, x0, y0 = self.mapping(W, H)
            yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
            xv, yv = (xx - x0) / s, (yy - y0) / s
            rx = (xv - self.cxv) / self.fv
            ry = -(yv - self.cyv) / self.fv
            rz = self.fwd[2] + self.right[2] * rx + self.up[2] * ry
            t = (self.piso - self.loc[2]) / np.where(np.abs(rz) < 1e-6, -1e-6, rz)
            self._cache[k] = np.where(t > 0, t, np.inf).astype(np.float32)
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


# muebles que se pueden pisar (no se esquivan al caminar)
PISABLES = ("escalon", "entrada")
RADIO_CUERPO = 0.4  # distancia mínima del centro del personaje al borde de un mueble


def muebles(cfg, poly):
    """Obstáculos de la vista que están dentro del piso caminable (mesita, puf, árbol…): las caminatas los rodean."""
    out = []
    for o in cfg.get("obstaculos", []) or []:
        nom = str(o.get("nombre", "")).lower()
        if any(k in nom for k in PISABLES):
            continue
        if "c" in o:
            c = tuple(o["c"])
        else:
            x0, y0, x1, y1 = o["rect"]
            c = ((x0 + x1) / 2, (y0 + y1) / 2)
        if _inside(c, poly):
            out.append(o)
    return out


def _en_mueble(p, o, m=RADIO_CUERPO):
    if "c" in o:
        return math.hypot(p[0] - o["c"][0], p[1] - o["c"][1]) < o["r"] + m
    x0, y0, x1, y1 = o["rect"]
    return x0 - m < p[0] < x1 + m and y0 - m < p[1] < y1 + m


def _seg_libre(a, b, obst):
    if not obst:
        return True
    ax, ay, bx, by = a[0], a[1], b[0], b[1]
    dx, dy = bx - ax, by - ay
    L2 = dx * dx + dy * dy or 1e-9
    for o in obst:
        if _en_mueble(a, o) or _en_mueble(b, o):  # sale de (o llega a) un lugar junto/detrás del mueble
            continue
        if "c" in o:
            cx, cy = o["c"]
            t = max(0.0, min(1.0, ((cx - ax) * dx + (cy - ay) * dy) / L2))
            if math.hypot(ax + dx * t - cx, ay + dy * t - cy) < o["r"] + RADIO_CUERPO:
                return False
        else:  # rectángulo agrandado: recorte de Liang-Barsky
            x0, y0, x1, y1 = o["rect"]
            m = RADIO_CUERPO
            t0, t1 = 0.0, 1.0
            fuera = False
            for p_, q_ in ((-dx, ax - (x0 - m)), (dx, (x1 + m) - ax), (-dy, ay - (y0 - m)), (dy, (y1 + m) - ay)):
                if abs(p_) < 1e-12:
                    if q_ < 0:
                        fuera = True
                        break
                    continue
                r = q_ / p_
                if p_ < 0:
                    t0 = max(t0, r)
                else:
                    t1 = min(t1, r)
                if t0 > t1:
                    fuera = True
                    break
            if not fuera:
                return False
    return True


def _nodos_mueble(o, poly, m=RADIO_CUERPO * 1.35):
    pts = []
    if "c" in o:
        R = o["r"] + m
        for k in range(10):
            a = 2 * math.pi * k / 10
            pts.append((o["c"][0] + R * math.cos(a), o["c"][1] + R * math.sin(a)))
    else:
        x0, y0, x1, y1 = o["rect"]
        for x in (x0 - m, (x0 + x1) / 2, x1 + m):
            for y in (y0 - m, (y0 + y1) / 2, y1 + m):
                if not (x0 - m < x < x1 + m and y0 - m < y < y1 + m) or (x in (x0 - m, x1 + m) or y in (y0 - m, y1 + m)):
                    pts.append((x, y))
    return [p for p in pts if _inside(p, poly)]


def camino(a, b, poly, margin=0.35, obst=None):
    """Camino dentro del polígono caminable de a a b (recto si se puede; si no, por los vértices: grafo de
    visibilidad con los vértices corridos hacia adentro). obst: muebles del medio (mesita, puf…) que se rodean."""
    b = _closest_inside(b, poly, margin)
    a = _closest_inside(a, poly, margin)
    ok = lambda p, q: _seg_ok(p, q, poly) and _seg_libre(p, q, obst)
    if ok(a, b):
        return [a, b]
    n = len(poly)
    nodes = [a, b]
    for o in obst or []:
        nodes += [q for q in _nodos_mueble(o, poly) if not any(_en_mueble(q, o2) for o2 in obst)]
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
    if obst:  # ningún punto de paso intermedio dentro de un mueble
        nodes = nodes[:2] + [q for q in nodes[2:] if not any(_en_mueble(q, o) for o in obst)]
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
            if j == i or not ok(nodes[i], nodes[j]):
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

    def __init__(self, theme, cfg, items, evs, t0, W, H, label=""):
        """evs: frases de la escena (dicts con t, dur, sp, text). label: para los avisos (escena)."""
        self.theme, self.label, self.avisos = theme, label or theme, []
        self._habla = [(e["t"], e["t"] + max(0.3, e.get("dur", 1.0)) + 0.4, e["sp"]) for e in evs]
        ev_times = [e["t"] for e in evs]
        self.W, self.H = W, H
        names = temas_disponibles(theme)
        if cfg.get("solo_vistas"):  # p. ej. un momento con física renderizado con una sola cámara (vivos.MOMENTO)
            names = [n for n in names if n in cfg["solo_vistas"]] or names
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
        # lugares que no están a la altura del piso (dentro de la bañera): altura de los pies
        self.lugares_z = {}
        for v in self.vistas.values():
            for k, zz in v.cfg.get("lugares_z", {}).items():
                self.lugares_z.setdefault(k, float(zz))
        self.poly = g.caminable_mundo
        self.alto, self.vuelo = g.alto, g.vuelo
        self.muebles = muebles(g.cfg, self.poly)
        self.sol = SO.Solidos(g.cfg, self.poly, self._objetos_solidos(cfg.get("stage", [])))
        self._exento = {}  # quién puede estar «adentro» de algo a propósito (escondido, en la cama): [[t0, t1]]
        self.relieve = next((v for v in self.vistas.values() if v.relieve), None)
        self.alto, self.vuelo = g.alto, g.vuelo
        # --- vistas por frase: (t desde, vista, transición)
        self.items = items
        self.carrera = None
        if cfg.get("race3d", {}).get("vuelo"):  # en la carrera los que vuelan van más bajo (no detrás del cerco)
            for v in self.vistas.values():
                v.vuelo = dict(v.vuelo, **cfg["race3d"]["vuelo"])
            self.vuelo = dict(self.vuelo, **cfg["race3d"]["vuelo"])
        if cfg.get("race3d"):
            self._armar_carrera(cfg["race3d"], items, cfg, evs, t0)
        cams = sorted([c for c in cfg.get("cam", [])], key=lambda c: c.get("frm", 0))
        if self.carrera and not cams:
            cams = self._cams_carrera(evs, t0)
        self.cam_items = cams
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
        # objetos que hay que mostrar (mostrar=True): punto del piso, alto y desde qué frase
        self.mostrar = []
        for it in cfg.get("mostrar", []):
            fx, fy = self._pt(it["at"], True)
            self.mostrar.append(dict(x=fx, y=fy, alto=it.get("alto", 0.6), frm=it.get("frm_mostrar", it.get("frm", 0)),
                                     asp=ASPECTO_OBJETO(it.get("sp")), pasar=it.get("solido") is False, nombre=it.get("sp") or it.get("em", "?")))
        # --- lugares iniciales y caminatas
        pos = {}
        self.hidden = {}  # quién está escondido (a propósito) y desde/hasta cuándo: [(t0, t1)]
        elev0 = {}
        for p in cfg.get("pos", []):
            ez = self._zof(p.get("at"))
            pos[p["who"]] = self._pt(p.get("at"), p.get("libre", False) or p.get("escondido", False) or ez > 0)
            elev0[p["who"]] = ez
            if p.get("libre") or p.get("escondido") or ez > 0 or self._lugar_en_mueble(p.get("at")):
                self._exento.setdefault(p["who"], []).append([t0 - 9, 1e9])
            if p.get("escondido"):
                self.hidden.setdefault(p["who"], []).append([t0, 1e9])
        pos = {w: self._firme(self._sin_objetos(p, w), w, t0) for w, p in pos.items()}
        if self.carrera:  # los corredores arrancan en su carril
            for w in self.carrera["quien"]:
                pos[w] = self._en_carril(w, 0.0)
        auto = [w for w in items if w not in pos]
        self._auto_layout(items, pos, auto)
        for w in auto:
            pos[w] = self._firme(pos[w], w, t0)
        self.tracks = {}
        # acciones (acciones.py): «esconderse» hacia un lugar = ir caminando a esconderse ahí;
        # «mirar_camara» = primer plano de ese personaje en esas frases (ver _plan)
        acc = cfg.get("accion", [])
        extra = [dict(mode="walk", who=a["who"], to=a["hacia"], frm=a.get("frm", 0), escondido=True)
                 for a in acc if a.get("que") == "esconderse" and a.get("hacia") in self.lugares]
        self.acc_cam = [a for a in acc if a.get("que") == "mirar_camara"]
        # en vertical la ventana sigue al que habla o al que hace una acción (ver _ox_vert)
        def _t_frase(i, fin=False):
            if not ev_times:
                return t0
            i = max(0, min(len(evs) - 1, int(i)))
            return (evs[i]["t"] + max(0.3, evs[i].get("dur", 1.0))) if fin else evs[i]["t"]
        self._actua = []
        for a in acc:
            if a.get("que") in ("mirar_camara", "esconderse") or not a.get("who"):
                continue
            h = a.get("hasta") if isinstance(a.get("hasta"), int) else a.get("frm", 0)
            self._actua.append((_t_frase(a.get("frm", 0)), _t_frase(h, True), a["who"]))
        import juegos as JG  # la plaza: ir hasta el juego y después el turno (el lugar y la altura los da el juego)
        self.plaza = JG.Plaza() if theme in JG.DESPLIEGUE else None
        self.theme_juego = theme
        for j in (cfg.get("juego", []) if self.plaza else []):
            en, _ = JG.acceso(j["nombre"])
            if j.get("ya") or j.get("trepa"):  # la escena empieza con él arriba: no camina hasta la escalera
                extra.append(dict(mode="walk", who=j["who"], to=en, frm=j["frm"], _juego=j))
                continue
            extra.append(dict(mode="walk", who=j["who"], to=en, frm=j["frm"], delay=j.get("delay", 0.0), libre=True))
            extra.append(dict(mode="walk", who=j["who"], to=en, frm=j["frm"], _juego=j))
        walks = sorted(cfg.get("walk", []) + extra, key=lambda w: w.get("frm", 0))
        finales = {w: pos[w] for w in items}
        for who in items:
            segs, cur, ecur = [], pos[who], elev0.get(who, 0.0)
            for wk in walks:
                if wk["who"] != who or (self.carrera and who in self.carrera["quien"]):
                    continue
                fr = wk.get("frm", 0)
                t = (ev_times[fr] if fr < len(ev_times) else None) if fr > 0 else t0 + 0.6
                if t is None:
                    continue
                t += wk.get("delay", 0.0)
                if segs:  # no empieza una caminata antes de terminar la anterior (ni antes de enderezarse: espera_prev)
                    t = max(t, segs[-1]["t1"] + 0.1 + wk.get("espera_prev", 0.0))
                if wk.get("_juego"):
                    j, (_, sale) = wk["_juego"], JG.acceso(wk["_juego"]["nombre"])
                    if j.get("vuelve"):
                        sale = JG.acceso(j["nombre"])[0]
                    if j.get("ya"):
                        t = t0 - JG.SUBE - JG.ASOMA - 0.1
                    elif j.get("trepa"):
                        t = t0 - 0.35
                    sube = j.get("sube") or JG.SUBE
                    fin = _t_frase(j["hasta"], True)
                    tira = max(t + sube + JG.ASOMA, _t_frase(j["para"]) if j.get("para") is not None else 0.0)
                    if j.get("queda"):
                        tira = fin = _t_frase(10 ** 6, True) + 60.0
                    t1 = JG.dura(j["nombre"], t, fin, tira, j.get("vuelve"), sube)
                    turno = dict(nombre=j["nombre"], who=who, t0=t, t1=t1, fin=t1 - JG.HOP, tira=tira, fuerza=j.get("fuerza", 1.0), lugar=j.get("lugar"), vuelve=j.get("vuelve"), sube=sube)
                    self.plaza.turnos.append(turno)
                    self.plaza.turnos.sort(key=lambda v: v["t0"])
                    pth = np.array([cur, sale], float)
                    segs.append(dict(t0=t, t1=t1, path=pth, L=np.array([0.0, float(np.hypot(*(pth[1] - pth[0])))]), e0=ecur, e1=0.0,
                                     salto=None, correr=False, wk=wk, vuela=False, juego=turno))
                    self._exento.setdefault(who, []).append([t - 0.6, t1 + 0.6])
                    ecur, cur = 0.0, tuple(sale)
                    finales[who] = cur
                    continue
                ez = self._zof(wk.get("to"))
                vuela = wk.get("alto") is not None  # vuelo: sube (o baja) despacio en el aire durante la caminata
                if vuela:
                    ez = float(wk["alto"])
                    if wk.get("ya") and not segs:  # la escena empieza con él ya arriba (no sube desde el piso)
                        ecur = elev0[who] = ez
                libre = wk.get("libre", False) or wk.get("escondido", False) or ez > 0 or ez < -0.05  # (adentro del arroyo)
                for iv in self.hidden.get(who, []):  # sale de su escondite al empezar a caminar
                    iv[1] = min(iv[1], t)
                tgt = self._pt(wk.get("to"), libre)
                # si otro ya está (o va a estar) en ese lugar, se para al lado
                for o, q in finales.items():
                    if o != who and not libre and math.hypot(q[0] - tgt[0], q[1] - tgt[1]) < 0.9 * self._ancho(who, o):
                        tgt = self._al_lado(tgt, q, who, o)
                if not wk.get("dentro"):  # dentro=True: se mete en un objeto (en la caja de juguetes)
                    tgt = self._sin_objetos(tgt, who)
                adentro = libre or self._lugar_en_mueble(wk.get("to")) or (wk.get("dentro") and not wk.get("_vivo"))
                r_, vu_ = self.radio(who), self._vuela(who)
                if not adentro:
                    tgt = self.sol.fuera(tgt, r_, vu_)
                medio = self.sol.fuera(tgt, r_, vu_) if adentro else tgt
                path = self.sol.camino(cur, medio, r_, vu_)
                if path is None:
                    self.avisos.append(f"AVISO mundo {self.label}: {who} no tiene por dónde caminar hasta {wk.get('to')} "
                                       f"sin atravesar algo")
                    path = camino(cur, medio, self.poly, obst=self.muebles)
                if adentro:  # asomarse detrás de un mueble, meterse en la cama: camina por afuera y entra al final
                    path = list(path) + [tgt]
                if len(path) < 2:
                    path = [path[0], path[0]]
                for iv in self._exento.get(who, []):  # al salir del escondite vuelve a chocar con todo (0,8 s después)
                    iv[1] = min(iv[1], t + 0.8)
                L = [0.0]
                for a, b in zip(path, path[1:]):
                    L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
                vel = wk.get("vel", (3.2 if wk.get("correr") else 1.6) * self.alto.get(who.split(":")[0], 1.3))
                dur = wk.get("dur") or max(0.9, L[-1] / max(0.2, vel))
                salto = None
                if vuela:
                    dur = max(dur, 1.2)
                elif ez > ecur and len(L) >= 3:
                    # se mete de un salto: camina hasta el borde y el último tramo (por encima del borde hasta su
                    # lugar adentro) lo hace en el aire, en un arco corto
                    hop = max(0.35, min(0.5, 0.2 * (L[-1] - L[-2])))
                    tw = max(0.6, L[-2] / max(0.2, vel))
                    dur = tw + hop + 0.05
                    salto = (tw, hop)
                elif ez != ecur:
                    dur += 0.35
                if wk.get("cae"):  # sale volando y cae (del puente al agua): derecho y todo por el aire
                    path, dur = [cur, tgt], wk.get("dur", 0.95)
                    L = [0.0, math.hypot(tgt[0] - cur[0], tgt[1] - cur[1])]
                    salto = (0.0, dur)
                segs.append(dict(t0=t, t1=t + dur, path=np.array(path), L=np.array(L), e0=ecur, e1=ez, salto=salto,
                                 correr=bool(wk.get("correr")), wk=wk, vuela=vuela))
                ecur = ez
                if adentro:
                    self._exento.setdefault(who, []).append([t, 1e9])
                if wk.get("escondido"):  # desde que sale a esconderse
                    self.hidden.setdefault(who, []).append([t, 1e9])
                cur = path[-1]
                finales[who] = cur
            self.tracks[who] = dict(p0=pos[who], segs=segs, e0=elev0.get(who, 0.0))
        self._evt = [(e["t"], e["t"] + max(0.3, e.get("dur", 1.0))) for e in evs]
        self._angulos()
        self._plan(evs, t0)
        self._ritmo(evs)

    def _angulo_ok(self, w, vn, n, t):
        """El primer plano n de w desde la vista vn sirve en t: cara entera y a la vista, nadie cortado por el borde ni por los pies."""
        W, H = self.W, self.H
        x0, y0, z0 = self._encuadre(n, 1.0, dict(vista=vn), t, W, H, None)
        win = self.ventana(z0, x0, y0)
        u, _, zz = self.vistas[vn].project((*self.track(w, t)[:2], self.vistas[vn].piso), W, H)
        if zz < 0.6 or abs(u - (win[0] + win[2]) / 2) > 0.32 * W / z0 or not self.bordes_ok(vn, t, win) or \
                self.face_vis(w, vn, t, win, boca=True) < 0.9:
            return False
        for o in self.tracks:
            ou, ov, oz, op, oa, _ = self._place(o, self.vistas[vn], t)
            if oz > 0.6 and win[0] < ou < win[2] and win[3] - 0.01 * H < ov < win[3] + 0.3 * oa * op and not self._vuela(o):
                return False
        return True

    def _angulos(self):
        """Primeros planos desde el costado (2/1/2027): si el plano cercano pedía la vista de frente y desde la cámara de la
        derecha o de la izquierda la cara se ve igual de bien, se filma desde ahí. Así cambia el fondo en cada corte, como en una
        conversación de cine (al que está a la izquierda, desde la derecha). Medido: el 80 % de los planos era de frente."""
        W, H = self.W, self.H
        self.angulos = []
        if not ANGULOS or W < H or self.carrera is not None or "general" not in self.vistas:
            return
        cer = [c for c in self.cam_items if c.get("sigue")]
        nuevos = []
        for c in cer:
            a = c.get("frm", 0)
            b = min(c.get("hasta", a), len(self._evt) - 1)
            w = c["sigue"]
            if a == 0 or a >= len(self._evt) or c["vista"] != "general" or c.get("corte") or c.get("angulo") is False or w not in self.tracks:
                continue
            if any(q is not c and (q.get("sigue") or q.get("punto")) and q.get("frm", 0) <= b and q.get("hasta", q.get("frm", 0)) >= a for q in self.cam_items):
                continue  # dos planos cercanos en la misma frase: se deja como estaba
            ta, tb = self._evt[a][0], self._evt[b][1]
            ts = [ta + 0.05, (2 * ta + tb) / 3, (ta + 2 * tb) / 3, tb]
            if any(self._escondido(w, t) for t in ts) or any(self.track(w, t)[2] > 0.4 or self.elev(w, t) > 0.5 for t in ts):
                continue
            otros = [self.track(o, ts[1])[0] for o in self.tracks if o != w]
            x = self.track(w, ts[1])[0]
            lado = "izq" if x < (sum(otros) / len(otros) if otros else 0.0) else "der"
            orden = [lado, "der" if lado == "izq" else "izq"] + sorted(v for v in self.vistas if v not in A_PEDIDO | {"general", "der", "izq"})
            for vn in [v for v in orden if v in self.vistas]:
                zb = c.get("zoom", 1.6) * self._alto_px(w, "general", ts[1]) / max(1.0, self._alto_px(w, vn, ts[1]))
                n, ok = None, False
                for fz, dx in ((1, 0), (0.88, 0), (1.14, 0), (1, 0.13), (1, -0.13), (0.88, 0.13), (0.88, -0.13), (1.14, 0.15), (1.14, -0.15)):
                    if 1.12 <= zb * fz <= 2.3:
                        n = dict(c, vista=vn, zoom=zb * fz, dx=dx, trans="corte")
                        ok = all(self._angulo_ok(w, vn, n, t) for t in ts)
                        if ok:
                            break
                if ok:
                    c.update(n)
                    self.angulos.append((a, w, vn))
                    sig = [q for q in self.cam_items + nuevos if q.get("frm", 0) == b + 1]
                    for q in sig:
                        q.setdefault("trans", "corte")
                    if not sig and b + 1 < len(self._evt):
                        nuevos.append(dict(mode="cam", vista="general", frm=b + 1, fija=True, abierto=True, trans="corte"))
                    break
        self.cam_items = sorted(self.cam_items + nuevos, key=lambda q: q.get("frm", 0))

    def _objetos_solidos(self, stage):
        """Los objetos de la historia apoyados en el piso (G, CAJA, trineo...) también son sólidos: nadie los pisa."""
        out = []
        for it in stage or []:
            m = it.get("mode")
            if m not in ("ground", "caja") or it.get("solido") is False or it.get("sobre") or it.get("world"):
                continue
            at = it.get("at") if m == "ground" else it.get("en")
            alto = it.get("alto") or 0.0
            if at is None or alto < 0.3 and not it.get("solido"):
                continue
            x, y = self._pt(at, True)
            asp = ASPECTO_OBJETO(it.get("sp")) if m == "ground" else 1.3
            out.append(dict(c=[x, y], r=it.get("radio", 0.40 * min(2.2, asp) * alto), alto=alto,
                            nombre=str(it.get("sp") or it.get("id") or "objeto")))
        return out

    def _vuela(self, who):
        return self.vuelo.get(who[2:] if who.startswith("G:") else who, 0.0)

    def _lugar_en_mueble(self, at):
        """¿Es un lugar con nombre que queda a propósito dentro de un mueble (debajo de la mesa, en la cama)?"""
        if not isinstance(at, str) or at not in self.lugares:
            return False
        return any(SO.hueco(self.lugares[at], o)[0] < 0 for o in self.sol.obs)

    def exento(self, who, tt):
        return any(a <= tt < b for a, b in self._exento.get(who, ()))

    def _firme(self, p, who, tt):
        """El lugar p, corrido lo justo para que el cuerpo entero no se meta en una pared, un mueble o un objeto."""
        if self.exento(who, tt):
            return p
        return self.sol.fuera(p, self.radio(who), self._vuela(who))

    def limitar(self, out, px0, V, tt):
        """Las correcciones en pantalla (separar caras, postes) también respetan paredes y muebles: si el lugar al
        que lo corren está ocupado, se lo corre solo hasta donde entra."""
        donde = {}  # dónde queda cada uno en el piso con su corrección
        for w, o in out.items():
            if o["vis"]:
                x, y = self.track(w, tt)[:2]
                k = (o["px"] - px0[w]) / o["ppu"]
                donde[w] = [x, y, k]
        for w, o in out.items():
            dx = o["px"] - px0[w]
            if abs(dx) < 1 or not o["vis"] or self.exento(w, tt) or self._elev_base(w, tt) > 0.05:
                continue
            x, y, _ = donde[w]
            r, vu = 0.9 * self.radio(w), self._vuela(w)
            otros = []
            for q, (xq, yq, kq) in donde.items():
                if q != w and (self._vuela(q) > 0) == (vu > 0) and not self.exento(q, tt):
                    p_ = (xq + V.right[0] * kq, yq + V.right[1] * kq)
                    R_ = 0.78 * (self.radio(q) + self.radio(w))
                    otros.append((p_, min(R_, math.hypot(p_[0] - x, p_[1] - y))))
            mete0 = self.sol.choque((x, y), r, vu)[0]

            def ok(f):
                k = dx * f / o["ppu"]
                c = (x + V.right[0] * k, y + V.right[1] * k)
                return self.sol.choque(c, r, vu)[0] <= mete0 + 0.02 and all(
                    math.hypot(c[0] - p_[0], c[1] - p_[1]) >= R_ - 0.02 for p_, R_ in otros)
            if ok(1.0):
                continue
            lo, hi = 0.0, 1.0
            for _ in range(8):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if ok(m) else (lo, m)
            o["px"] = px0[w] + dx * lo
            donde[w][2] = dx * lo / o["ppu"]

    def _sin_objetos(self, p, who):
        """Nadie se para encima (ni delante) de un objeto que hay que mostrar: si el lugar cae sobre uno, se corre
        al costado que quede más lejos de todos los objetos y cerca del lugar pedido."""
        a = self.alto.get(who, 1.3)
        if not any(math.hypot(p[0] - o["x"], p[1] - o["y"]) < 0.45 * a + 0.4 for o in self.mostrar if not o["pasar"]):
            return p
        best, bs = p, -1e9
        for ang in range(0, 360, 30):
            for d in (0.6 * a + 0.5, 0.9 * a + 0.7):
                c = (p[0] + d * math.cos(math.radians(ang)), p[1] + d * math.sin(math.radians(ang)))
                if not _inside(c, self.poly):
                    continue
                lejos = min(math.hypot(c[0] - o["x"], c[1] - o["y"]) for o in self.mostrar)
                sc = min(lejos, 2.0) - 0.3 * d - 1.5 * self._tapa_objetos(c, a, who) - 3.0 * self._fuera_de_cuadro(c, who)
                if sc > bs:
                    bs, best = sc, c
        return best

    def _fuera_de_cuadro(self, c, who):
        """Cuántas de las vistas que pide la escena dejarían afuera la cara de alguien parado en c."""
        W, H = self.W, self.H
        pedidas = {cm["vista"] for cm in self.cam_items if cm["vista"] in self.vistas} or {"general"}
        n = 0
        for vn in pedidas:
            V = self.vistas[vn]
            u, v, z = V.project((c[0], c[1], V.piso), W, H)
            if z < 0.6:
                n += 1
                continue
            b = face_box(who, u, v, V.ppu(z, W, H), self.alto.get(who, 1.3), self.vuelo.get(who, 0.0))
            if b[0] < 0.06 * W or b[2] > 0.94 * W or b[1] < 0.04 * H or b[3] > 0.96 * H:
                n += 1
        return n

    def _tapa_objetos(self, c, a, who=None):
        """En cuántas vistas un personaje parado en c (alto a) quedaría delante de algún objeto a mostrar."""
        W, H = self.W, self.H
        n = 0
        pedidas = {cm["vista"] for cm in self.cam_items if cm["vista"] in self.vistas} or {"general"}
        for V in [self.vistas[vn] for vn in pedidas | {"general"}]:
            u, v, z = V.project((c[0], c[1], V.piso), W, H)
            if z < 0.6:
                continue
            hh = a * V.ppu(z, W, H)
            for o in self.mostrar:
                ou, ov, oz = V.project((o["x"], o["y"], V.piso), W, H)
                if oz < z + 0.2:
                    continue
                oh = o["alto"] * V.ppu(oz, W, H)
                if abs(ou - u) < (0.5 * ASPECT.get(who[2:] if who.startswith("G:") else who, 0.9) + 0.12) * hh + 0.5 * oh * o["asp"] and ov - oh < v \
                        and ov > v - hh:
                    n += 1
                    break
        return n

    def _ancho(self, a, b):
        return 1.02 * (self.radio(a) + self.radio(b))

    def _al_lado(self, tgt, q, who, o):
        d = self._ancho(who, o)
        r, vu = self.radio(who), self._vuela(who)
        # primero al costado, del lado del que viene; si ahí hay un mueble, en diagonal o más lejos
        cand = [(q[0] + dx, q[1] + dy) for dx, dy in ((-d, 0), (d, 0), (-d, -0.6 * d), (d, -0.6 * d), (-2 * d, 0),
                                                      (2 * d, 0), (-0.7 * d, -0.9 * d), (0.7 * d, -0.9 * d))]
        for c in cand:
            if _inside(c, self.poly) and self.sol.choque(c, r, vu)[0] < 0.02:
                return c
        return tgt

    def _zof(self, at):
        if not isinstance(at, str):
            return 0.0
        z = self.lugares_z.get(at, 0.0)
        if self.relieve is not None and at in self.lugares and abs(z - self.terreno(*self.lugares[at])) < 0.25:
            return 0.0  # está sobre la loma: la altura la da el relieve, se sube caminando (sin saltito)
        return z

    def juega(self, who, tt):
        """La pose del juego de la plaza en el que está who ahora: (x, y, z, giro, sentado, fase, nombre) o None."""
        for sg in (self.tracks.get(who) or {}).get("segs", []) if self.plaza else []:
            if sg.get("juego") and sg["t0"] <= tt < sg["t1"]:
                return (*self.plaza.pose(sg["juego"], tt), sg["juego"]["nombre"])
        return None

    def empujando(self, who, tt):
        """¿Está empujando un objeto (o recién lo dejó)? Entonces no se lo corre en pantalla: las manos se despegarían."""
        ult = None
        for sg in (self.tracks.get(who) or {}).get("segs", []):
            if tt >= sg["t0"]:
                ult = sg
        return bool(ult and (ult.get("wk") or {}).get("_empuja"))

    def terreno(self, x, y):
        """Altura del piso por el relieve del JSON (la loma de la nieve); 0 si el escenario es plano."""
        return self.relieve.terreno(x, y) if self.relieve is not None else 0.0

    def elev(self, who, tt):
        """Altura de los pies: la del relieve donde está parado más la de los lugares altos (bañera, hielo)."""
        e = self._elev_base(who, tt)
        P = getattr(self, "P", None)
        if P is not None and getattr(P, "_todo_stage", None):
            import puente
            sg = next((g for g in (self.tracks.get(who) or {}).get("segs", []) if g["t0"] <= tt < g["t1"]), None)
            if e > 0.05 and not (sg and sg["wk"] and (sg["wk"].get("cae") or sg["wk"].get("alto"))):
                h = puente.alto(P, *self.track(who, tt)[:2], tt)
                if h is not None:
                    return h
        if self.relieve is not None:
            x, y = self.track(who, tt)[:2]
            e += self.terreno(x, y)
        return e

    def _elev_base(self, who, tt):
        """Altura de los pies sobre el piso (dentro de la bañera): al llegar a un lugar más alto sube con un saltito
        al final de la caminata; al salir, salta al principio."""
        tr = self.tracks.get(who)
        if tr is None:
            return 0.0
        e = tr.get("e0", 0.0)
        for sg in tr["segs"]:
            if tt < sg["t0"]:
                break
            e0, e1 = sg.get("e0", 0.0), sg.get("e1", 0.0)
            if tt >= sg["t1"]:
                e = e1
                continue
            if sg.get("juego"):
                return max(0.051, self.plaza.pose(sg["juego"], tt)[2])  # más de 0,05: nadie lo empuja mientras juega
            if e0 == e1:
                return e0
            d = sg["t1"] - sg["t0"]
            L = sg["L"]
            if sg.get("vuela"):  # vuelo: sube o baja suave a lo largo de toda la caminata
                f = min(1.0, max(0.0, (tt - sg["t0"]) / max(0.1, d)))
                return e0 + (e1 - e0) * f * f * (3 - 2 * f)
            if sg.get("salto"):  # el arco corto del salto (sube y baja rápido)
                tw, hop = sg["salto"]
                f = (tt - sg["t0"] - tw) / hop
            else:
                f = (tt - sg["t0"]) / 0.4
            if f <= 0:
                return e0
            if f >= 1:
                return e1
            k = f * f * (3 - 2 * f)
            if (sg.get("wk") or {}).get("cae"):  # tiro con su peso: sube y cae cada vez más rápido
                return e0 + (e1 - e0) * f * f + sg["wk"].get("sube", 1.0) * 4 * f * (1 - f)
            return e0 + (e1 - e0) * k + (0.35 + 0.3 * abs(e1 - e0)) * 4 * f * (1 - f)
        return e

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
    # --- plan de cámara por frase: vista, plano y a quién encuadrar (el que habla siempre se ve)
    def _escondido(self, who, t):
        return any(a <= t < b for a, b in self.hidden.get(who, []))

    def places(self, V, t):
        """Dónde cae cada uno en la vista V en el instante t, con la misma separación de caras que el dibujo."""
        k = (id(V), round(t, 4))
        if not hasattr(self, "_pc"):
            self._pc = {}
        self._usar(V, t)
        if k not in self._pc:
            W, H = self.W, self.H
            out = {}
            for who in self.tracks:
                x, y, anda = self.track(who, t)[:3]
                u, v, z = V.project((x, y, V.piso + self.elev(who, t)), W, H)
                key = who[2:] if who.startswith("G:") else who
                alto = self.alto.get(key, self.alto.get("TOTO", 1.3) * ALTO_INVITADO(key))
                vu = self.vuelo.get(key, 0.0)
                ppu = float(V.ppu(z, W, H))
                hpx = 1.3 * (alto + vu) * ppu
                vis = bool(z > 0.6 and hpx < 2.5 * H and -0.6 * W < u < 1.6 * W and v - hpx < H)
                out[who] = dict(px=float(u), by=float(v), z=float(z), ppu=ppu, alto=alto, vuelo=vu, vis=vis, anda=float(anda),
                                junto=self.junto(who, t), fijo=who[2:] in FIJOS or self._elev_base(who, t) > 0.05)  # acostado en la cama: no se corre
            px0 = {w: o["px"] for w, o in out.items()}
            for w, o in out.items():
                o["px0"] = o["px"]
            postes(out, V.depth(W, H), W)  # primero los postes y después las separaciones (2/1): al revés, el corrido
            separar(out, W)                # por un poste tapaba entero al de al lado
            self.limitar(out, px0, V, t)
            if len(self._pc) > 4000:
                self._pc.clear()
            self._pc[k] = out
        return self._pc[k]

    def junto(self, who, tt):
        """Nombre del grupo con el que viaja (walk con junto="carro"): entre ellos no se corren de lugar en la pantalla."""
        n = None
        for sg in self.tracks.get(who, {}).get("segs", []):
            if sg["t0"] <= tt:
                n = (sg.get("wk") or {}).get("junto")
        return n

    def sigue(self, V):
        """¿La ventana de esta vista sigue a los personajes? En la tira de seguimiento siempre; en vertical, en las
        carreras (en las demás escenas, el recorte fijo de siempre)."""
        return V.tira or V.angosta(self.W, self.H)

    def _usar(self, V, t):
        """Si la ventana sigue a los corredores, deja puesto el corrimiento de ese instante."""
        if self.sigue(V):
            V.ox0 = self.ox_at(V, t)

    def ox_at(self, V, t):
        """Corrimiento de la ventana (px de la vista desde el centro): en una tira, centrada en los que corren (o en
        todos), promediando el último medio segundo y adelantada hacia donde van. En las demás vistas, el de siempre."""
        if not self.sigue(V):
            return 0.0
        k = (id(V), round(t, 3))
        if not hasattr(self, "_oxc"):
            self._oxc = {}
        if k not in self._oxc and not V.tira and self.carrera is None:
            # vertical (no carrera): si entran todos, el grupo; si no, el que habla o actúa, con un paneo corto
            # (promedio de ±0,2 s alrededor del instante: la cámara llega justo cuando empieza a hablar)
            if len(self._oxc) > 20000:
                self._oxc.clear()
            self._oxc[k] = float(np.mean([self._ox_vert(V, t + d) for d in (-0.2, -0.1, 0.0, 0.1, 0.2)]))
        if k not in self._oxc:
            quien = (self.carrera["quien"] if self.carrera else list(self.tracks))
            us, dirs = [], []
            for dt_ in (0.0, 0.15, 0.3, 0.45, 0.6):
                pts = [self._track_raw(w, t - dt_) for w in quien]
                for x, y, spd, (dx, dy), _ in pts:
                    us.append(float(V.project((x, y, V.piso), V.Wv, V.Hv, ox=0.0)[0]))
                    dirs.append(dx * spd)
            sp = next((w for a, b, w in self._habla if a - 0.05 <= t < b and w in self.tracks), None)
            if sp is not None and not V.tira:
                # vertical: la ventana se centra sobre todo en el que habla (que nunca quede afuera)
                us_sp = [float(V.project((x, y, V.piso), V.Wv, V.Hv, ox=0.0)[0]) for x, y, *_ in
                         (self._track_raw(sp, t - dt_) for dt_ in (0.0, 0.15, 0.3, 0.45, 0.6))]
                us = us_sp * (3 * max(1, len(us)) // max(1, len(us_sp))) + us  # el que habla pesa el 75 %
            ventana = self.W * V.Hv / self.H  # ancho de la ventana en px de la vista
            lead = 0.12 * ventana * max(-1.0, min(1.0, float(np.mean(dirs)) * 2)) if dirs else 0.0
            if len(self._oxc) > 20000:
                self._oxc.clear()
            self._oxc[k] = (float(np.mean(us)) - V.Wv / 2 + lead) if us else 0.0
        return self._oxc[k]

    def _ox_vert(self, V, t):
        """Centro de la ventana vertical en el instante t (px de la vista desde el centro)."""
        k = (id(V), round(t, 2), "v")
        if not hasattr(self, "_oxv"):
            self._oxv = {}
        if k in self._oxv:
            return self._oxv[k]
        ventana = self.W * V.Hv / self.H
        us = {}
        for w in self.tracks:
            if self._escondido(w, t):
                continue
            x, y = self._track_raw(w, t)[:2]
            us[w] = float(V.project((x, y, V.piso), V.Wv, V.Hv, ox=0.0)[0])
        if not us:
            ox = 0.0
        else:
            ancho = 0.30 * ventana  # lo que ocupa un personaje (medio cuerpo a cada lado)
            if max(us.values()) - min(us.values()) + ancho <= 0.92 * ventana:
                c = (max(us.values()) + min(us.values())) / 2  # entran todos
            else:
                foco = next((w for a, b, w in reversed(self._actua) if a <= t < b and w in us), None)
                if foco is None:  # el que habla, o el último que habló
                    foco = next((w for a, b, w in reversed(self._habla) if a - 0.05 <= t and w in us), None)
                if foco is None:
                    foco = next((w for a, b, w in self._habla if w in us), None)
                if foco is None:
                    c = float(np.mean(list(us.values())))
                else:
                    # el foco y los que entran junto a él (centrado en el foco si no entra nadie más)
                    uf = us[foco]
                    cerca = [u for u in us.values() if abs(u - uf) + ancho <= 0.92 * ventana]
                    lo, hi = min(cerca), max(cerca)
                    if hi - lo + ancho > 0.92 * ventana:
                        lo = hi = uf
                    c = (lo + hi) / 2
                    lim = 0.5 * (0.92 * ventana - ancho)  # el foco nunca lejos del centro
                    c = min(uf + lim, max(uf - lim, c))
            ox = c - V.Wv / 2
        tope = max(0.0, (V.Wv - ventana) / 2)
        ox = max(-tope, min(tope, ox))
        if len(self._oxv) > 20000:
            self._oxv.clear()
        self._oxv[k] = ox
        return ox

    def _place(self, who, V, t):
        o = self.places(V, t)[who]
        return o["px"], o["by"], o["z"], o["ppu"], o["alto"], o["vuelo"]

    def face_vis(self, who, vn, t, win=None, boca=False):
        """Parte visible de la cara (o de los ojos si está escondido) en la vista vn, dentro de la ventana. Con
        boca=True (el que habla) también tiene que verse la boca: devuelve el mínimo de las dos."""
        V = self.vistas[vn]
        W, H = self.W, self.H
        u, v, z, ppu, alto, vuelo = self._place(who, V, t)
        if z < 0.6:
            return 0.0
        esc = self._escondido(who, t)
        if win is None:
            win = (0, 0, W, H)
        mx, my = MARGEN * (win[2] - win[0]), MARGEN * (win[3] - win[1])
        win = (win[0] + mx, win[1] + my, win[2] - mx, win[3] - my)
        D = V.depth(W, H)
        f = visible_frac(face_box(who, u, v, ppu, alto, vuelo, ojos=esc), z, D, win)
        if boca and not esc:
            f = min(f, visible_frac(face_box(who, u, v, ppu, alto, vuelo, boca=True), z, D, win))
        return f

    def fino(self, who, vn, t):
        """¿Un objeto fino (palo de lámpara, pata) cruza la cara? Columnas de la cara tapadas casi enteras, pero
        pocas: una franja vertical angosta (lo ancho, como el colchón, tapa por filas y no cuenta)."""
        V = self.vistas[vn]
        u, v, z, ppu, alto, vuelo = self._place(who, V, t)
        if z < 0.6:
            return False
        x0, y0, x1, y1 = face_box(who, u, v, ppu, alto, vuelo)
        D = V.depth(self.W, self.H)
        H_, W_ = D.shape
        xs = np.clip(np.linspace(x0, x1, 24).astype(int), 0, W_ - 1)
        ys = np.clip(np.linspace(y0, y1, 12).astype(int), 0, H_ - 1)
        occ = (D[np.ix_(ys, xs)] < z - EPS_OCL).mean(0)
        cols = occ > 0.6
        n = int(cols.sum())
        return 0 < n <= 0.3 * len(xs) and not cols[0] and not cols[-1]

    def corta_frente(self, vn, win, zsp):
        """¿El borde de abajo corta un objeto que está delante del que habla (un puf, una mesa)?"""
        V = self.vistas[vn]
        D, F = V.depth(self.W, self.H), V.floor_depth(self.W, self.H)
        H_, W_ = D.shape
        y = int(min(H_ - 1, max(0, win[3] - 2)))
        xs = np.clip(np.linspace(win[0], win[2], 64).astype(int), 0, W_ - 1)
        obj = (D[y, xs] < zsp - 0.4) & (D[y, xs] < F[y, xs] - 0.15)  # algo delante, que no es el piso
        return float(obj.mean()) > 0.02

    def bordes_ok(self, vn, t, win):
        """Ninguna cara queda cortada por el borde: cada una adentro con margen o completamente afuera."""
        V = self.vistas[vn]
        mx, my = MARGEN_BORDE * (win[2] - win[0]), MARGEN_BORDE * (win[3] - win[1])
        for w in self.tracks:
            if w[2:] == "Rosaura dormida":
                continue  # el gigante dormido puede verse en parte cuando el plano es de otro
            u, v, z, ppu, alto, vuelo = self._place(w, V, t)
            if z < 0.6:
                continue
            b = face_box(w, u, v, ppu, alto, vuelo)
            fuera = b[2] <= win[0] or b[0] >= win[2] or b[3] <= win[1] or b[1] >= win[3]
            dentro = b[0] >= win[0] + mx and b[2] <= win[2] - mx and b[1] >= win[1] + my and b[3] <= win[3] - my
            if not (fuera or dentro):
                return False
        return True

    def ventana(self, z, cx, cy):
        W, H = self.W, self.H
        cw, ch = W / z, H / z
        x0 = min(max(cx - cw / 2, 0), W - cw)
        y0 = min(max(cy - ch / 2, 0), H - ch)
        return x0, y0, x0 + cw, y0 + ch

    def encuadre(self, kind, z, sbox, lbox, body):
        """Centro del recorte: cara del que habla en el tercio de arriba (y el que escucha también adentro); nunca
        corta por los tobillos (si los pies quedan apenas afuera, baja hasta mostrarlos; si no, corta por la cintura).
        sbox / lbox = cajas de las caras; body = (arriba, abajo) del cuerpo del que habla."""
        W, H = self.W, self.H
        boxes = [sbox] + ([lbox] if lbox else [])
        cx = (min(b[0] for b in boxes) + max(b[2] for b in boxes)) / 2
        fcy = (sbox[1] + sbox[3]) / 2
        ch = H / z
        cy = fcy + (0.5 - (0.30 if kind == 1 else 0.36)) * ch
        top_b, bot_b = body
        bottom = cy + ch / 2
        hh = bot_b - top_b
        if bot_b > bottom and bot_b - bottom < 0.30 * hh:  # quedarían cortados los tobillos
            cy2 = bot_b + 0.08 * ch - ch / 2  # con aire abajo (que no quede cortado lo que pisa)
            if sbox[1] - (cy2 - ch / 2) > 0.06 * ch:
                cy = cy2
            else:  # no entra todo: corte por la cintura
                cy = top_b + 0.55 * hh - ch / 2
        return cx, cy

    def _plan(self, evs, t0):
        W, H = self.W, self.H
        self.plan = []
        prev_v, prev_sp = self.cams[0][1], None
        seen, cyc, prev_kind, prev_small, prev_lis = set(), 0, None, False, None
        for k, e in enumerate(evs):
            ta, tb = e["t"], e["t"] + max(0.3, e.get("dur", 1.0))
            ts = [ta + 0.15, (ta + tb) / 2, tb]
            sp = e["sp"] if e["sp"] in self.tracks else None
            # vista pedida (y si es un plano de uno solo a propósito)
            req, solo, trans, grupo, fija = self.cams[0][1], False, "corte", False, False
            for c in self.cam_items:
                if c.get("frm", 0) <= k and c["vista"] in self.vistas:
                    req, solo, trans = c["vista"], c.get("solo", False), c.get("trans", "circulo")
                    fija = c.get("fija", False)  # esa vista sí o sí (por ejemplo, para que se vea un objeto)
                    grupo = c.get("grupo", False)  # frase de todos: encuadrar al grupo también en horizontal
            # el que escucha: el nombrado en la frase o el que habló antes
            txt = e.get("text", "").lower()
            def escondido(w):
                return any(self._escondido(w, t) for t in ts)
            # (el que está escondido a propósito no cuenta: que no se vea es lo que cuenta la historia)
            lis = next((w for n_, w in NOMBRES.items() if n_ in txt and w in self.tracks and w != sp
                        and not escondido(w)), None)
            if lis is None:  # el que se mueve durante la frase (y no habla) también tiene que verse
                lis = next((w for w in self.tracks if w != sp and not escondido(w) and
                            any(self.track(w, t)[2] > 0.3 for t in ts)), None)
            if lis is None and prev_sp and prev_sp != sp and prev_sp in self.tracks and not escondido(prev_sp):
                lis = prev_sp
            if lis is None and prev_lis and prev_lis != sp and prev_lis in self.tracks and not escondido(prev_lis):
                lis = prev_lis
            mira = next((a["who"] for a in getattr(self, "acc_cam", []) if a.get("frm", 0) <= k <=
                         (a["hasta"] if isinstance(a.get("hasta"), int) else a.get("frm", 0)) and a["who"] in self.tracks),
                        None)
            if mira:  # le habla al chico: primer plano de él solo
                sp, solo = mira, True
            if solo:
                lis = None
            cand = []
            for vn in [req] if fija else [req, prev_v, "general"] + [v for v in sorted(self.vistas) if v not in A_PEDIDO]:
                if vn in self.vistas and vn not in cand:
                    cand.append(vn)
            best, bsc, chosen, sin_bordes = None, -1.0, None, None
            for vn in cand:
                if sp:
                    vs = min(self.face_vis(sp, vn, t, boca=True) for t in ts)
                else:  # hablan todos (o nadie en particular): que se vea al menos la mitad
                    vis_ = [min(self.face_vis(w, vn, t) for t in ts) >= VIS_MIN for w in self.tracks
                            if not any(self._escondido(w, t) for t in ts)]
                    fr_ = sum(vis_) / max(1, len(vis_))
                    vs = 1.0 if fr_ >= 0.5 else fr_
                vl = min(self.face_vis(lis, vn, t) for t in ts) if lis else 1.0
                sc = min(vs, vl)
                if sc > bsc:
                    best, bsc = vn, sc
                if vs >= VIS_MIN and (vl >= VIS_MIN or W < H):  # (en vertical alcanza con el que habla)
                    # mejor una vista donde ninguna cara quede cortada por el borde ni cruzada por algo fino
                    limpio = not any(self.fino(w, vn, t) for w in (sp, lis) if w for t in ts)
                    tm_ = (ta + tb) / 2
                    okb = self._encuadrar(0, vn, sp, None, ts, tm_)["bordes"]
                    chico = False
                    if W < H:  # vertical: mejor menos personajes que caras cortadas, y nunca todos chiquitos
                        if sp:
                            okb = okb or self._encuadrar(1, vn, sp, None, ts, tm_)["bordes"]
                            chico = self._alto_px(sp, vn, tm_) < 0.14 * H
                        else:
                            g_ = self._grupo(vn, ts, tm_)
                            pl_ = self.places(self.vistas[vn], tm_)
                            alt_ = [o["alto"] * o["ppu"] for o in pl_.values() if o["vis"]]
                            chico = not g_ or not alt_ or float(np.median(alt_)) * g_["z"] < 0.12 * H
                            okb = okb or bool(g_)
                    if limpio and okb and not chico:
                        chosen = vn
                        break
                    if sin_bordes is None or (limpio and sin_bordes[1] is False):
                        sin_bordes = (vn, limpio)
            if chosen is None and sin_bordes is not None:
                chosen = sin_bordes[0]
                if not sin_bordes[1]:
                    msg = (f"AVISO mundo: escena {self.label}, frase {k}: un objeto fino cruza la cara de "
                           f"{sp} o {lis} en {chosen} (correr el lugar)")
                    self.avisos.append(msg)
                    print(msg, flush=True)
            if chosen is None:
                # sin vista donde se vean los dos: primero que se vea el que habla
                for vn in cand:
                    if sp is None or min(self.face_vis(sp, vn, t, boca=True) for t in ts) >= VIS_MIN:
                        chosen = vn
                        break
                msg = (f"AVISO mundo: escena {self.label}, frase {k} ({e['sp']}): " +
                       (f"no se ve bien en ninguna vista (mejor {best}, {bsc:.0%})" if chosen is None else
                        f"no entran el que habla y {lis} en ninguna vista (queda {chosen})"))
                if chosen is None:
                    chosen = best
                self.avisos.append(msg)
                print(msg, flush=True)
            # plano: el ciclo general → medio → primer plano vuelve a empezar después de cada corte; el general de
            # presentación va solo la primera vez que se usa la vista en la escena
            tm = (ta + tb) / 2
            if k == 0 or chosen != prev_v:
                cyc = 0 if chosen not in seen else 1
                seen.add(chosen)
            kind = (0, 1, 2)[cyc % 3]
            cyc += 1
            anda_sp = sp is not None and any(self.track(sp, t)[2] > 0.05 for t in ts)
            anda_lis = lis is not None and any(self.track(lis, t)[2] > 0.05 for t in ts)
            if mira and not anda_sp:
                kind = 2
            elif sp is None or e["sp"] == "ALL":
                kind = 0
            elif anda_sp:
                kind = 3  # camina el que habla: plano de seguimiento (que mida al menos 25 % del alto)
            elif anda_lis and kind:
                kind = 0  # el que escucha va caminando: plano abierto, para que se vean los dos
            if kind == 0 and prev_kind == 0 and prev_small and sp and self._alto_px(sp, chosen, tm) < CHICO * H:
                kind = 1  # nunca dos generales seguidos con el que habla chiquito
            if sp and min(self.face_vis(sp, chosen, t, boca=True) for t in ts) < VIS_MIN:
                kind = 0  # no se le ve la boca: sin zoom (ya avisado)
            abierto = any(c.get("abierto") and c.get("frm", 0) == k for c in self.cam_items)
            if abierto:
                kind = 0  # frase con plano general pedido: tiene que verse todo (el ojo que se abre, el beso…)
            corte = False
            if kind:
                # el que habla queda muy chico aun con el zoom máximo: si otra vista lo muestra más cerca (y se ven
                # él y el que escucha), corte directo a esa vista
                need = {1: 0.34, 2: 0.80 / 0.55, 3: 0.25}[kind] * H

                def zneed(vn):
                    return need / max(1.0, self._alto_px(sp, vn, tm))
                if zneed(chosen) > Z_MAX * 1.1 and not fija:
                    alt = [vn for vn in self.vistas if vn != chosen and vn not in A_PEDIDO and zneed(vn) < zneed(chosen) * 0.8 and
                           min(self.face_vis(sp, vn, t, boca=True) for t in ts) >= VIS_MIN and
                           (kind != 1 or not lis or min(self.face_vis(lis, vn, t) for t in ts) >= VIS_MIN)]
                    if alt:
                        chosen, corte = min(alt, key=zneed), True
                        seen.add(chosen)
            objs = [o for o in self.mostrar if o["frm"] <= k <= o["frm"] + 1]
            conj = None
            if objs:
                # «que se vea lo que se dice»: el que habla y los objetos que nombra, enteros y legibles
                orden = [chosen] + [vn for vn in cand if vn != chosen] + [vn for vn in self.vistas if vn not in cand and vn not in A_PEDIDO]
                for vn in orden:
                    conj = self._conjunto(vn, sp, objs, ts)
                    if conj:
                        if vn != chosen:
                            chosen, corte = vn, True
                        break
                if conj is None:
                    msg = (f"AVISO mundo: escena {self.label}, frase {k}: no hay vista donde se vean "
                           f"{', '.join(o['nombre'] for o in objs)} junto con {e['sp']} (enteros y de al menos "
                           f"{OBJ_MIN:.0%} del alto)")
                    self.avisos.append(msg)
                    print(msg, flush=True)
            tercio = False
            if conj is None and kind == 2 and self._alto_px(sp, chosen, tm) * Z_MAX < META[2] * H:
                # el primer plano no llega a su meta: plano medio de dos, con el que habla en un tercio y el que
                # está más cerca corrido al borde o afuera (así no parece que habla el otro)
                kind, tercio = 1, True
            sh = conj or self._encuadrar(kind, chosen, sp, lis, ts, tm, tercio=tercio)
            if abierto:
                sh = dict(sh, kind=0, z=1.0, cx=W / 2, cy=H * 0.5, dx=0.0, dy=0.0, bordes=True)
            if not sh["bordes"] and W >= H:
                # una cara cortada por el borde: otra vista u otro tamaño de plano donde queden todas enteras (o afuera),
                # lo más parecido posible a lo pedido y sin que el que habla quede chiquito
                mejor = None
                for i_, vn in enumerate([chosen] + [v_ for v_ in cand if v_ != chosen]):
                    if sp and min(self.face_vis(sp, vn, t, boca=True) for t in ts) < VIS_MIN:
                        continue
                    for kd in ([kind] + [q for q in (1, 2, 0) if q != kind] if sp and kind != 3 else [kind, 0]):
                        for l_ in ((lis, None) if lis else (None,)):
                            if conj is not None:
                                s2 = self._conjunto(vn, sp, objs, ts)
                            else:
                                s2 = self._encuadrar(kd, vn, sp, l_, ts, tm)
                            if not s2 or not s2["bordes"]:
                                continue
                            nota = min(s2["alto"] / H, 0.6) - 0.03 * i_ - 0.05 * (kd != kind) - 0.02 * (l_ is not lis)
                            if mejor is None or nota > mejor[0]:
                                mejor = (nota, vn, s2)
                if mejor:
                    if mejor[1] != chosen:
                        chosen, corte = mejor[1], True
                    sh = mejor[2]
            pedido = 2 if tercio else sh["kind"]
            if pedido and sh["alto"] < META[pedido] * H:
                msg = (f"AVISO mundo: escena {self.label}, frase {k} ({e['sp']}): el {NOMBRE_PLANO[pedido]} no llega "
                       f"a su meta en {chosen} ({sh['alto'] / H:.0%} del alto, meta {META[pedido]:.0%}; zoom "
                       f"{sh['z']:.2f}" + ("; queda plano medio con el que habla en un tercio)" if tercio else ")"))
                self.avisos.append(msg)
                print(msg, flush=True)
            if not sh["kind"] and sp and prev_kind == 0 and prev_small and sh["alto"] < CHICO * H:
                msg = (f"AVISO mundo: escena {self.label}, frase {k} ({e['sp']}): queda chico en plano general "
                       f"dos frases seguidas ({sh['alto'] / H:.0%} del alto)")
                self.avisos.append(msg)
                print(msg, flush=True)
            if not sh["bordes"]:
                msg = f"AVISO mundo: escena {self.label}, frase {k}: una cara queda cortada por el borde en {chosen}"
                self.avisos.append(msg)
                print(msg, flush=True)
            if sp is None and (W < H or (grupo and chosen == req)) and not conj and sh["kind"] == 0 and \
                    not any(c.get("todo") and c.get("frm", 0) == k for c in self.cam_items):  # todo=True: no se acerca
                g_ = self._grupo(chosen, ts, tm)
                if g_:
                    sh = dict(sh, **g_)
            self.plan.append(dict(t=ta, vista=chosen, trans="corte" if corte else (trans if chosen == req else "circulo"),
                                  sp=sp, abierto=abierto, tercio=tercio and sh["kind"] == 1,
                                  **{k_: sh[k_] for k_ in ("kind", "z", "lis", "dx", "dy", "cx", "cy")}))
            prev_v, prev_sp = chosen, (e["sp"] if e["sp"] != "ALL" else prev_sp)
            prev_kind = sh["kind"]
            prev_lis = lis
            prev_small = sp is not None and self._alto_px(sp, chosen, tm) * sh["z"] < CHICO * H

    def _grupo(self, vn, ts, tm):
        """Vertical, frase de todos: plano que encuadra al grupo lo más cerca posible sin ninguna cara cortada; si
        no entran todos, se van dejando afuera los de las puntas."""
        W, H = self.W, self.H
        V = self.vistas[vn]
        self._usar(V, tm)
        pl = self.places(V, tm)
        cara = {w: face_box(w, o["px"], o["by"], o["ppu"], o["alto"], o["vuelo"]) for w, o in pl.items()
                if o["vis"] and self.face_vis(w, vn, tm) >= VIS_MIN}
        quien = sorted(cara, key=lambda w: (cara[w][0] + cara[w][2]) / 2)
        if any(c.get("cuerpo") for c in getattr(self, "cam_items", [])) and quien:
            # cuerpo entero (bailes, 18/12): de los pies a la cabeza, con aire arriba y abajo para los saltos
            # (el que salta sube ~0,5 de su alto) y para la letra karaoke de abajo
            tops, bots, xs = [], [], []
            for w in quien:
                o = pl[w]
                hh = o["alto"] * o["ppu"]
                tops.append(o["by"] - (o["vuelo"] + o["alto"]) * o["ppu"] - 0.55 * hh)
                bots.append(o["by"] + 0.08 * hh)
                xs += [cara[w][0] - 0.25 * hh, cara[w][2] + 0.25 * hh]
                # el cuerpo entero a lo ancho (Abu es 1,44 veces más ancha que alta: con la cara sola quedaba cortada)
                aw = 0.55 * ASPECT.get(w.split(":")[0], 1.0) * hh
                xs += [o["px"] - aw, o["px"] + aw]
            y0, y1, x0, x1 = min(tops), max(bots), min(xs), max(xs)
            z = max(1.0, min(Z_MAX, 0.85 * W / max(1.0, x1 - x0), 0.66 * H / max(1.0, y1 - y0)))
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + 0.06 * H / z
            return dict(z=z, cx=cx, cy=cy, alto=0.0)
        while quien:
            bs = [cara[w] for w in quien]
            x0, y0 = min(b[0] for b in bs), min(b[1] for b in bs)
            x1, y1 = max(b[2] for b in bs), max(b[3] for b in bs)
            z = min(Z_MAX, 0.8 * W / max(1.0, x1 - x0), 0.5 * H / max(1.0, y1 - y0))
            if z >= 1.04:
                cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + 0.12 * H / z
                if all(self.bordes_ok(vn, t, self.ventana(z, cx, cy)) for t in ts):
                    return dict(z=z, cx=cx, cy=cy, alto=0.0)
            if len(quien) == 1:
                break
            # afuera el de la punta más lejos del centro del grupo
            mid = (x0 + x1) / 2
            quien.remove(max((quien[0], quien[-1]), key=lambda w: abs((cara[w][0] + cara[w][2]) / 2 - mid)))
        return None

    def _sigue(self, who, vn, t, z, dx=0.0):
        """Centro del plano de seguimiento en el instante t (la cara en el tercio de arriba)."""
        u, v, zz, ppu, alto, vuelo = self._place(who, self.vistas[vn], t)
        sb = face_box(who, u, v, ppu, alto, vuelo)
        cx, cy = self.encuadre(3, z, sb, None, (v - (vuelo + alto) * ppu, v - vuelo * ppu))
        return cx + dx, cy

    def obj_box(self, o, vn):
        V = self.vistas[vn]
        u, v, z = V.project((o["x"], o["y"], V.piso), self.W, self.H)
        h = o["alto"] * V.ppu(z, self.W, self.H)
        w = h * o["asp"]
        return (float(u - w / 2), float(v - h), float(u + w / 2), float(v)), float(z)

    def _conjunto(self, vn, sp, objs, ts):
        """Plano que muestra al que habla junto con los objetos que se nombran: una ventana fija que cubre su cara
        (en toda la frase) y los objetos enteros, lo más cerca posible. None si no se puede en esta vista."""
        W, H = self.W, self.H
        V = self.vistas[vn]
        self._usar(V, ts[len(ts) // 2])
        D = V.depth(W, H)
        cajas = []
        dbg = os.environ.get("MUNDO_DBG")
        for o in objs:
            b, z = self.obj_box(o, vn)
            if z < 0.6 or visible_frac(b, z, D, (0, 0, W, H)) < VIS_MIN:
                if dbg:
                    print("   conj", vn, "objeto tapado/afuera", o["nombre"])
                return None  # el objeto queda afuera de la vista o tapado
            cajas.append((b, z))
        if sp and any(self.track(sp, t)[2] > 0.05 for t in ts[:1]):
            ts = ts[1:]  # viene caminando: alcanza con que se lo vea desde la mitad de la frase
        # que ningún personaje tape el objeto (el que está más cerca de la cámara y encima de su caja)
        for o in objs:
            b, zo = self.obj_box(o, vn)
            for t in ts:
                tapado = np.zeros((8, 8), bool)
                X, Y = np.meshgrid(np.linspace(b[0], b[2], 8), np.linspace(b[1], b[3], 8))
                for w, q in self.places(V, t).items():
                    if not q["vis"] or q["z"] > zo - 0.2:
                        continue
                    hh = q["alto"] * q["ppu"]
                    hw = 0.5 * ASPECT.get(w[2:] if w.startswith("G:") else w, 0.9) * hh
                    top = q["by"] - (q["vuelo"] + q["alto"]) * q["ppu"]
                    tapado |= (X >= q["px"] - hw) & (X <= q["px"] + hw) & (Y >= top) & (Y <= top + hh)
                if tapado.mean() > 0.15:  # el objeto tiene que verse casi entero
                    if dbg:
                        print("   conj", vn, "un personaje tapa", o["nombre"])
                    return None
        if sp:
            for t in ts:
                u, v, zz, ppu, alto, vuelo = self._place(sp, V, t)
                cajas.append((face_box(sp, u, v, ppu, alto, vuelo), zz))
        x0 = min(b[0] for b, _ in cajas)
        y0 = min(b[1] for b, _ in cajas)
        x1 = max(b[2] for b, _ in cajas)
        y1 = max(b[3] for b, _ in cajas)
        ZC = 1.58  # este plano puede llegar un poco más cerca (con el vaivén queda en ×1,6)
        zfit = min(W / max(1.0, (x1 - x0) * 1.30), H / max(1.0, (y1 - y0) * 1.45), ZC)
        # legible: el lado más largo del objeto (un auto es más ancho que alto)
        omin = min(max(b[3] - b[1], b[2] - b[0]) for b, _ in cajas[:len(objs)])
        for z in sorted({max(1.04, zfit), max(1.04, zfit * 0.9), 1.10, 1.04}, reverse=True):
            if z > zfit + 1e-6 and z > 1.04:
                continue
            if omin * z < OBJ_MIN * H:
                if dbg:
                    print("   conj", vn, round(z, 2), "objeto chico", round(omin * z / H, 3), "zfit", round(zfit, 2))
                continue
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 - 0.04 * H / z
            for dx in (0.0, 0.04, -0.04, 0.08, -0.08):
                win = self.ventana(z, cx + dx * W / z, cy)
                mx, my = 0.03 * (win[2] - win[0]), 0.03 * (win[3] - win[1])
                if not all(b[0] >= win[0] + mx and b[2] <= win[2] - mx and b[1] >= win[1] + my and b[3] <= win[3] - my
                           for b, _ in cajas[:len(objs)]):
                    continue
                if sp and any(self.face_vis(sp, vn, t, win, boca=True) < VIS_MIN for t in ts):
                    if dbg:
                        print("   conj", vn, z, "no se ve la boca", [round(self.face_vis(sp, vn, t, win, boca=True), 2) for t in ts])
                    continue
                if not all(self.bordes_ok(vn, t, win) for t in ts):
                    if dbg:
                        print("   conj", vn, z, "bordes")
                    continue
                return dict(kind=0, z=z, lis=None, dx=0.0, dy=0.0, cx=cx + dx * W / z, cy=cy,
                            alto=(self._alto_px(sp, vn, ts[1]) * z) if sp else 0.0, bordes=True, objs=omin * z / H)
        return None

    def _alto_px(self, who, vn, t):
        u, v, z, ppu, alto, vuelo = self._place(who, self.vistas[vn], t)
        return alto * ppu if z > 0.6 else 0.0

    def _encuadrar(self, kind, vn, sp, lis, ts, tm, tercio=False):
        """Elige zoom y recorte para el plano: el que habla (y el que escucha si entra) con la cara y la boca a la
        vista, y ninguna cara cortada por el borde. Si no alcanza, abre el plano; al final, el general."""
        W, H = self.W, self.H
        V = self.vistas[vn]
        self._usar(V, tm)
        res = dict(kind=0, z=1.04, lis=None, dx=0.0, dy=0.0, cx=W / 2, cy=0.55 * H, alto=0.0, bordes=True)
        if sp:
            res["alto"] = self._alto_px(sp, vn, tm) * 1.04

        def wins(z, cx, cy):  # el recorte con y sin el vaivén / golpe de zoom (se comprueban los dos)
            return [self.ventana(z, cx, cy), self.ventana(z * 1.035 * 1.03, cx, cy)]

        def ok_win(z, cx, cy, quienes, tts=None):
            for win in wins(z, cx, cy):
                for t in (tts or ts):
                    if not self.bordes_ok(vn, t, win):
                        return False
                    for w, boca in quienes:
                        if self.face_vis(w, vn, t, win, boca=boca) < VIS_MIN:
                            return False
            return True
        quien_s = [(sp, True)] if sp else []
        if kind and sp:
            u, v, zz, ppu, alto, vuelo = self._place(sp, V, tm)
            hh = alto * ppu
            sbox = face_box(sp, u, v, ppu, alto, vuelo)
            body = (v - (vuelo + alto) * ppu, v - vuelo * ppu)
            opciones = []
            if kind == 3:  # seguimiento: el zoom alcanza para el momento en que se ve más chico
                hmin = min(self._alto_px(sp, vn, t) for t in ts)
                opciones.append((3, max(1.04, min(Z_MAX, 0.25 * H / max(1.0, hmin))), None, None))
            elif kind == 1 and tercio:  # él solo en un tercio; la ventana se corre para dejar afuera al más cercano
                otros = [(o["z"], o["px"]) for w, o in self.places(V, tm).items() if w != sp and o["vis"]]
                lado = 1
                if otros:
                    lado = 1 if min(otros)[1] < u else -1  # el otro a la izquierda: ventana a la derecha (él, tercio izq.)
                opciones.append((1, max(1.04, min(Z_MAX, 0.34 * H / hh)), None, None, lado))
            elif kind == 1:
                z = 0.34 * H / hh
                if lis:
                    lu, lv, lz, lp, la, lvu = self._place(lis, V, tm)
                    lbox = face_box(lis, lu, lv, lp, la, lvu)
                    span_x = max(sbox[2], lbox[2]) - min(sbox[0], lbox[0])
                    span_y = max(sbox[3], lbox[3]) - min(sbox[1], lbox[1])
                    zfit = min(0.80 * W / max(1, span_x), 0.70 * H / max(1, span_y))
                    if zfit >= 1.04:
                        opciones.append((1, max(1.04, min(z, zfit, Z_MAX)), lbox, lis))
                opciones.append((1, max(1.04, min(Z_MAX, z)), None, None))  # si no entran los dos: él solo
            else:
                opciones.append((2, max(1.04, min(Z_MAX, 0.80 * H / (0.55 * hh))), None, None))
            for op in opciones:
                kd, z0, lbox, li = op[:4]
                lado = op[4] if len(op) > 4 else 0
                z = z0
                cintura = False
                while True:
                    cx, cy = self.encuadre(kd, z, sbox, lbox, body)
                    q = quien_s + ([(li, False)] if li else [])
                    # en el primer plano los demás pueden quedar afuera del todo: se corre más la ventana antes de
                    # abrir el plano
                    dxs = (0.0, 0.05, -0.05, 0.10, -0.10, 0.16, -0.16) + (
                        (0.22, -0.22, 0.30, -0.30, 0.38, -0.38) if kd in (2, 3) else ())
                    if lado:  # el que habla en un tercio; el otro corrido al borde o afuera
                        dxs = tuple(lado * d for d in (1 / 6, 0.22, 0.28, 0.34))
                    if kd == 3:
                        ok_f = lambda z_, dx_: all(  # noqa: E731  (la ventana sigue al que habla en cada instante)
                            ok_win(z_, *self._sigue(sp, vn, t, z_, dx_ * W / z_), q, [t]) for t in ts)
                    else:
                        ok_f = lambda z_, dx_: ok_win(z_, cx + dx_ * W / z_, cy, q)  # noqa: E731
                    if kd == 1 and not cintura and self.corta_frente(vn, self.ventana(z, cx, cy), zz):
                        # abajo quedaría cortado un mueble de adelante: corte por la cintura (el mueble sale de
                        # cuadro); hace falta acercar un poco para que la ventana pueda subir (una sola vez)
                        cintura = True
                        top_b, bot_b = body
                        for zw in (z, 1.3, 1.45, Z_MAX):
                            zw = max(z, min(Z_MAX, zw))
                            cyw = top_b + 0.55 * (bot_b - top_b) - H / zw / 2
                            if not self.corta_frente(vn, self.ventana(zw, cx, cyw), zz):
                                z = zw
                                cx, cy = self.encuadre(kd, z, sbox, lbox, body)[0], cyw
                                break
                    dy = cy - self.encuadre(kd, z, sbox, lbox, body)[1]
                    for dx in dxs:
                        if ok_f(z, dx):
                            res.update(kind=kd, z=z, lis=li, dx=dx * W / z, cx=cx + dx * W / z, cy=cy,
                                       alto=hh * z, dy=dy)
                            return res
                    if z <= 1.06:
                        break
                    z = max(1.04, z - 0.1)
        # plano general: se mueve la ventana (y se acerca un poco) hasta que ninguna cara quede cortada
        for z in (1.04, 1.10, 1.15):
            for dx in (0.0, 0.02, -0.02, 0.04, -0.04, 0.06, -0.06, 0.08, -0.08):
                for cyf in (0.55, 0.50, 0.60):
                    if ok_win(z, W / 2 + dx * W, cyf * H, quien_s):
                        res.update(z=z, cx=W / 2 + dx * W, cy=cyf * H)
                        if sp:
                            res["alto"] = self._alto_px(sp, vn, tm) * z
                        return res
        res["bordes"] = False
        return res

    def plan_at(self, tt):
        cur = None
        for p in self.plan:
            if p["t"] - 0.05 <= tt:
                cur = p
        if cur is None and self.plan and (getattr(self, "desde_inicio", False) or CORTE_SECO):
            cur = self.plan[0]
        return cur

    def seguimiento(self, tt, W, H, ox=None):
        """Cámara que acompaña (26/12): CAM(vista, frase, fija=True, abierto=True, sigue="TOTO", zoom=1.7). Devuelve (cx, cy, z) o None.
        Va con ese personaje suavizada (promedio de 1,2 s, un poco adelantada hacia donde va) y entra y sale del plano
        abierto en 0,8 s, sin cortes. hasta=frase para que siga varias frases.
        PLANO CORTO (27/12): corte=True entra de golpe, como un cambio de plano, y sale igual al terminar la frase;
        desde=0..1 y fin=0..1: qué parte de la frase dura; cara=0..1: qué altura del cuerpo queda en el centro (0,55; la
        cara de Bombolín, 0,72); punto=(x, y, alto) en vez de sigue: para mostrar un objeto."""
        p = self.plan_at(tt)
        its = [c for c in self.cam_items if c.get("sigue") or c.get("punto")]
        if not p or not hasattr(self, "_evt"):
            return None
        au = next((c for c in getattr(self, "auto", []) if c["ta"] <= tt < c["tb"]), None)
        if not its and not au:
            return None
        mejor, cubre, antes = None, {}, None
        for c in its:  # qué plano cercano tiene cada frase: entre dos seguidos no se vuelve al plano lejano (2/1)
            for q in range(c.get("frm", 0), min(c.get("hasta", c.get("frm", 0)), len(self._evt) - 1) + 1):
                cubre.setdefault(q, c)
        for c in its:
            a, b = c.get("frm", 0), c.get("hasta", c.get("frm", 0))
            if a >= len(self._evt) or not c.get("punto") and c["sigue"] not in self.tracks or c.get("vista") != p["vista"]:
                continue
            ta, tb = self._evt[a][0] - 0.05, self._evt[min(b, len(self._evt) - 1)][1] + 0.4
            if c.get("corte"):
                sg_ = self._evt[min(b + 1, len(self._evt) - 1)][0] - 0.05 if b + 1 < len(self._evt) else tb + 0.6
                ta, tb = ta + (sg_ - ta) * c.get("desde", 0.0), ta + (sg_ - ta) * c.get("fin", 1.0)
                if c.get("frm", 0) == 0 and not c.get("desde"):
                    ta = min(ta, tt)  # desde el primer cuadro de la escena (si no, se veía un cuadro del plano general)
                if ta <= tt < tb:  # acercamiento lento mientras dura (que el plano nunca quede clavado)
                    mejor = (c, 1.0 + 0.10 * min(1.0, (tt - ta) / 2.5))
                continue
            # desde el primer cuadro de la escena y hasta el último: si no, se veía un instante el plano lejano en cada corte (1/1)
            ta, tb = -1e9 if a == 0 else ta, 1e9 if b >= len(self._evt) - 1 else tb
            if b + 1 in cubre:
                tb = max(tb, self._evt[b + 1][0] - 0.05)
            pv = cubre.get(a - 1)
            if pv is not None and pv.get("vista") != c.get("vista") and tt > self._evt[a - 1][0]:
                ta = min(ta, tt)  # cambió el escenario o el ángulo: entra ya encuadrado
            if ta <= tt <= tb:
                k = min(1.0, (tt - ta) / 0.8) if a > 0 and (pv is None or pv.get("vista") == c.get("vista")) else 1.0
                mejor = (c, k * k * (3 - 2 * k))
                antes = pv if k < 1.0 and pv is not None else None
        if au:  # corte automático (ritmo, 1/1)
            mejor, antes = (au, 1.0 + 0.06 * min(1.0, (tt - au["ta"]) / 2.5)), None
        if mejor is None:
            return None
        c, k = mejor
        if antes is not None:  # de un plano cercano al otro, directo
            (x0, y0, z0), (x1, y1, z1) = self._encuadre(antes, 1.0, p, tt, W, H, ox), self._encuadre(c, 1.0, p, tt, W, H, ox)
            return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, z0 + (z1 - z0) * k
        return self._encuadre(c, k, p, tt, W, H, ox)

    def _encuadre(self, c, k, p, tt, W, H, ox):
        V, pts = self.vistas[p["vista"]], []
        for i in range(-6, 9):
            if c.get("punto"):
                x, y, al = c["punto"]
                u, v, _ = V.project((x, y, V.piso + al), W, H, ox)
                pts.append((u, v, 1.0 - abs(i - 1) / 9))
                continue
            x, y = self.track(c["sigue"], tt + 0.1 * i)[:2]
            u, v, z = V.project((x, y, V.piso + self.elev(c["sigue"], tt + 0.1 * i)), W, H, ox)
            ppu = V.ppu(z, W, H)
            key = c["sigue"][2:] if c["sigue"].startswith("G:") else c["sigue"]
            pts.append((u, v - (self.vuelo.get(key, 0.0) + c.get("cara", 0.55) * self.alto.get(key, 1.3)) * ppu, 1.0 - abs(i - 1) / 9))
        w = sum(q[2] for q in pts)
        z = 1 + (c.get("zoom", 1.6) - 1) * k
        k = min(1.0, k)
        cx = W / 2 + (sum(q[0] * q[2] for q in pts) / w - W / 2) * k
        cy = H / 2 + (sum(q[1] * q[2] for q in pts) / w - H / 2) * k
        cx += c.get("dx", 0.0) * W / z
        mx, my = W / 2 / z, H / 2 / z
        return float(min(W - mx, max(mx, cx))), float(min(H - my, max(my, cy))), float(z)

    def _ritmo(self, evs):
        """Ritmo automático (1/1/2027): ningún plano queda más de RITMO_MAX s (RITMO_INI en los primeros 3 minutos). Parte
        los planos largos con acercamientos al que habla y a la reacción del que escucha, y vuelve al plano de antes.
        Por qué: en el Tobogán un plano fijo de 19 s coincidió con la mayor caída (101 % a 44 % entre 0:07 y 0:44).
        Solo usa encuadres sin caras cortadas ni tapadas; si no hay ninguno, deja el plano como estaba."""
        if any(c.get("punto") for c in self.cam_items):  # escenas cantadas con la cámara ya armada plano por plano (2/1)
            return
        self.auto = []
        W, H = self.W, self.H
        if not RITMO or W < H or not self.tracks or self.carrera is not None or not self._evt:
            return
        clave = self.clave_plano
        t, fin, tramos = self._evt[0][0], self._evt[-1][1] + 0.3, []
        while t < fin:
            k = clave(t)
            if tramos and tramos[-1][0] == k:
                tramos[-1][2] = t + 0.1
            else:
                tramos.append([k, t, t + 0.1])
            t += 0.1
        turno = 0
        for k, a, b in tramos:
            lim = RITMO_INI if a < 180 else RITMO_MAX
            if b - a <= lim + 0.4 or k is None:
                continue
            n = math.ceil((b - a) / lim)
            n += 1 - n % 2 if n < 3 else 0  # 2 tramos quedarían abierto-cerca: mejor abierto-cerca-abierto
            cortes = [a + (b - a) * i / n for i in range(n + 1)]
            for i in range(1, n):  # el corte cae en el comienzo de una frase cercana
                q = min((e[0] - 0.05 for e in self._evt), key=lambda x: abs(x - cortes[i]))
                if abs(q - cortes[i]) < 0.35 * (b - a) / n:
                    cortes[i] = q
            for i in range(1, n, 2):
                ta, tb = cortes[i], cortes[i + 1]
                # quién habla mientras dura el acercamiento (1/1, noche): antes uno de cada tres iba al que escucha y se oía
                # una voz sin ver la boca. Ahora, al que habla; al que escucha, solo si casi no se habla o hablan todos.
                habla = {}
                for e, (e0, e1) in zip(evs, self._evt):
                    c_ = min(tb, e1) - max(ta, e0)
                    if c_ > 0:
                        habla[e["sp"]] = habla.get(e["sp"], 0.0) + c_
                solos = [w for w in sorted(habla, key=habla.get, reverse=True) if w in self.tracks]
                if solos:
                    orden = solos[:1] if habla[solos[0]] > 0.25 * (tb - ta) else []
                    if len(solos) > 1 and habla[solos[1]] > 0.3 * (tb - ta):
                        orden = []  # hablan dos en este rato: se queda el plano donde están los dos
                else:
                    orden = list(self.tracks)
                    orden = orden[turno % len(orden):] + orden[:turno % len(orden)]
                turno += 1
                s0 = self.seguimiento(ta + 0.1, W, H)
                z0 = s0[2] if s0 else (self.plan_at(ta + 0.1) or {}).get("z", 1.0)
                for w in orden:
                    it = self._acerca(w, ta, tb, z0)
                    if it:
                        self.auto.append(it)
                        break

    def clave_plano(self, t):
        """Lo que de verdad se ve en t: dos frases seguidas en la misma ventana son el mismo plano, aunque hable otro."""
        p = self.plan_at(t)
        if not p:
            return None
        for c in self.cam_items:
            if (c.get("sigue") or c.get("punto")) and c.get("vista") == p["vista"] and c.get("frm", 0) < len(self._evt) and self._seg_id(c, t):
                return (p["vista"], c.get("sigue") or c["punto"], c.get("zoom", 1.6))
        if p["kind"]:
            return (p["vista"], p["kind"], p["sp"], p["lis"])
        return (p["vista"], round(p["z"], 1), round(p["cx"] / self.W, 1))

    def _seg_id(self, c, t):
        a, b = c.get("frm", 0), min(c.get("hasta", c.get("frm", 0)), len(self._evt) - 1)
        ta, tb = self._evt[a][0] - 0.05, self._evt[b][1] + 0.4
        if c.get("corte"):
            sg = self._evt[b + 1][0] - 0.05 if b + 1 < len(self._evt) else tb + 0.6
            ta, tb = ta + (sg - ta) * c.get("desde", 0.0), ta + (sg - ta) * c.get("fin", 1.0)
        else:
            ta, tb = -1e9 if a == 0 else ta, 1e9 if b >= len(self._evt) - 1 else tb
        return ta <= t <= tb

    def _acerca(self, w, ta, tb, z0):
        """Acercamiento a w entre ta y tb con la cara entera, sin cortar otras caras; None si no se puede."""
        W, H, ts = self.W, self.H, (ta + 0.05, (ta + tb) / 2, tb - 0.05)
        p = self.plan_at(ts[1])
        if any(self._escondido(w, t) or self.track(w, t)[2] > 0.3 for t in ts) or any(self.plan_at(t) is not p and
                                                                            self.plan_at(t)["vista"] != p["vista"] for t in ts):
            return None
        alto = self._alto_px(w, p["vista"], ts[1])
        for meta, cara, dx in [(m, c, 0.0) for m, c in ((0.66, 0.55), (0.55, 0.55), (0.66, 0.66), (0.80, 0.62), (0.45, 0.5), (0.95, 0.68))] + \
                [(m, c, d) for d in (0.14, -0.14, 0.24, -0.24) for m, c in ((0.66, 0.55), (0.66, 0.66), (0.85, 0.64), (0.5, 0.5))]:
            z = min(RITMO_Z, meta * H / max(1.0, alto))
            if z < 1.28 * z0:
                continue
            it = dict(sigue=w, zoom=z, cara=cara, dx=dx, ta=ta, tb=tb, vista=p["vista"], auto=True)
            viejo, self.auto = self.auto, [it]
            ok = True
            for t in ts:
                s = self.seguimiento(t, W, H)
                win = self.ventana(s[2], s[0], s[1]) if s else None
                if not win or not self.bordes_ok(p["vista"], t, win) or self.face_vis(w, p["vista"], t, win, boca=True) < 0.8:
                    ok = False
                    break
            self.auto = viejo
            if ok:
                return it
        return None

    def vista_at(self, tt):
        """(nombre de la vista, segundos desde el cambio, transición), según el plan por frase."""
        vn, since, tr = (self.plan[0]["vista"] if self.plan else self.cams[0][1]), tt, "corte"
        last = None
        for p in self.plan:
            if p["t"] - 0.05 > tt:
                break
            if last is not None and p["vista"] != last:
                since, tr = tt - (p["t"] - 0.05), p["trans"]
            last = vn = p["vista"]
        return vn, since, tr

    # ------------------------------------------------------------------ separación entre personajes
    def radio(self, who):
        key = who[2:] if who.startswith("G:") else who
        alto = self.alto.get(key, self.alto.get("TOTO", 1.3) * ALTO_INVITADO(key))
        return RADIO * ASPECT.get(key, 0.9) * alto

    def track(self, who, tt):
        """El lugar de cada uno sin pisarse (_track_firme), con el empujón de las correcciones suavizado en el
        tiempo: decidido cuadro a cuadro podía cambiar de lado de golpe y el personaje saltaba un solo cuadro."""
        r = self._track_raw(who, tt)
        if who not in self.tracks or (self.carrera and who in self.carrera["quien"]):
            return self._track_firme(who, tt)
        if not hasattr(self, "_corr"):
            self._corr = {}

        def corr(i):
            if (who, i) not in self._corr:
                t = i * PASO_CORR
                a, b = self._track_firme(who, t), self._track_raw(who, t)
                self._corr[who, i] = (a[0] - b[0], a[1] - b[1])
            return self._corr[who, i]
        u, sx, sy, sw = tt / PASO_CORR, 0.0, 0.0, 0.0
        for i in range(int(math.floor(u)) - 3, int(math.floor(u)) + 5):
            w = max(0.0, 1.0 - abs(i - u) / 4.0)
            c = corr(i)
            sx, sy, sw = sx + w * c[0], sy + w * c[1], sw + w
        return (r[0] + sx / sw, r[1] + sy / sw, *r[2:])

    def _track_firme(self, who, tt):
        """Como _track_raw, pero nadie se pisa con nadie: si dos quedan más cerca que la suma de sus radios, se
        separan (el que camina rodea al que está quieto, corriéndose de costado; el quieto apenas se hace a un
        lado). Los escondidos a propósito y los corredores entre sí (cada uno en su carril) no cuentan."""
        if not hasattr(self, "_tc"):
            self._tc = {}
        k = round(tt, 4)
        if k not in self._tc:
            raw = {w: list(self._track_raw(w, tt)) for w in self.tracks}
            P = {w: np.array(r[:2], float) for w, r in raw.items()}
            act = [w for w in raw if not self._escondido(w, tt) and self._elev_base(w, tt) < 0.05]
            run = set(self.carrera["quien"]) if self.carrera else set()
            for _ in range(3):
                for i, a in enumerate(act):
                    for b in act[i + 1:]:
                        if a in run and b in run:
                            continue
                        R_ = self.radio(a) + self.radio(b)
                        dv = P[a] - P[b]
                        d = float(np.hypot(*dv))
                        if d >= R_:
                            continue
                        if d < 1e-6:  # en el mismo punto: el de la derecha de la lista se corre a la derecha
                            n, d = np.array([-1.0, 0.0]), 0.0
                        else:
                            n = dv / d
                        falta = R_ - d
                        wa, wb = raw[a][2], raw[b][2]
                        ka = 0.5 if abs(wa - wb) < 0.05 else (0.8 if wa > wb else 0.2)
                        if a[2:] in FIJOS or b[2:] in FIJOS:  # al gigante no lo mueve nadie
                            ka = 0.0 if a[2:] in FIJOS else 1.0
                        for w, sg, kw in ((a, 1, ka), (b, -1, 1 - ka)):
                            mv = sg * n * falta * kw
                            if raw[w][2] > 0.05:  # el que camina además se abre de costado (lo rodea)
                                dr = np.array(raw[w][3], float)
                                perp = np.array([-dr[1], dr[0]])
                                if perp @ (sg * n) < 0:
                                    perp = -perp
                                mv = mv + perp * falta * kw * 0.7
                            q = P[w] + mv
                            if not self.poly or _inside(tuple(q), self.poly):
                                P[w] = q
                            else:  # contra el borde del piso: el otro se corre todo lo que falta
                                o = b if w == a else a
                                if o[2:] in FIJOS:
                                    continue
                                q2 = P[o] - mv
                                if not self.poly or _inside(tuple(q2), self.poly):
                                    P[o] = q2
                for w in act:  # y nadie termina metido en una pared, un mueble o un objeto
                    if w not in run and not self.exento(w, tt) and w[2:] not in FIJOS:
                        P[w] = np.array(self.sol.fuera(P[w], 0.92 * self.radio(w), self._vuela(w)))
            for w in raw:
                raw[w][0], raw[w][1] = float(P[w][0]), float(P[w][1])
            if len(self._tc) > 6000:
                self._tc.clear()
            self._tc[k] = {w: tuple(r) for w, r in raw.items()}
        return self._tc[k].get(who, (0.0, 0.0, 0.0, (0.0, 0.0), 0.0))

    def corre(self, who, tt):
        """¿Va corriendo (y no caminando)? Las caminatas con correr=True y la carrera."""
        if self.carrera and who in self.carrera["quien"]:
            return self._vel_carrera(tt) > 0.45 * self.carrera["vmax"]
        tr = self.tracks.get(who)
        for s in (tr["segs"] if tr else []):
            if s["t0"] <= tt < s["t1"]:
                return s.get("correr", False)
        return False

    def rumbo(self, who, V, tt):
        """Hacia dónde camina respecto de la cámara, en grados con signo (0 = hacia la cámara, + = a la derecha de la
        pantalla, 180 = se aleja); None si está quieto."""
        x, y, spd, (dx, dy), _ = self.track(who, tt)
        if spd < 0.12 or not (dx or dy):
            return None
        lat = dx * V.right[0] + dy * V.right[1]
        prof = dx * V.fwd[0] + dy * V.fwd[1]
        return math.degrees(math.atan2(lat, -prof))

    def hacia_deg(self, who, p, V, tt):
        """El mismo ángulo para mirar desde donde está who al punto p del piso."""
        x, y = self.track(who, tt)[:2]
        dx, dy = p[0] - x, p[1] - y
        return math.degrees(math.atan2(dx * V.right[0] + dy * V.right[1], -(dx * V.fwd[0] + dy * V.fwd[1])))

    def orientacion(self, who, V, tt):
        """Hacia dónde se lo ve según cómo se mueve respecto de la cámara de la vista V:
        ("frente" | "tres4" | "perfil", mira_a_la_derecha). De frente si está quieto o viene hacia la cámara; de
        perfil si se desplaza de costado; tres cuartos en diagonal y, al arrancar o frenar, como paso intermedio."""
        x, y, spd, (dx, dy), _ = self.track(who, tt)
        if spd < 0.12 or not (dx or dy):
            return "frente", True
        lat = dx * V.right[0] + dy * V.right[1]
        prof = dx * V.fwd[0] + dy * V.fwd[1]  # > 0: se aleja de la cámara
        ang = math.degrees(math.atan2(abs(lat), -prof))  # 0 = hacia la cámara, 90 = de costado, 180 = de espaldas
        der = lat >= 0
        if ang < 28:
            o = "frente"
        elif ang < 62:
            o = "tres4"
        elif ang < 125:
            o = "perfil"
        else:
            o = "espalda"  # se aleja de la cámara (la vista largada de la pista); sin esas capas, de perfil
        if who == "LULA" and o == "espalda":
            o = "perfil"  # de espaldas es una nube sin cara: se aleja de costado, mirando a cámara (1/1)
        if spd < 0.35 and o == "perfil":
            o = "tres4"  # arranca o frena: gira pasando por tres cuartos
        return o, der

    # ------------------------------------------------------------------ carrera en la pista 3D (race3d)
    def _carriles(self):
        """Carriles del JSON de las vistas (polilíneas de la largada a la meta, en el piso). Acepta una lista de
        listas de puntos, una lista de dicts con "puntos" (o "p0"/"p1") o un dict nombre → puntos."""
        raw = None
        for v in self.vistas.values():
            raw = v.cfg.get("carriles")
            if raw:
                break
        if not raw:
            return []
        if isinstance(raw, dict):
            raw = [raw[k] for k in sorted(raw)]
        out = []
        for c in raw:
            if isinstance(c, dict):
                pts = c.get("puntos") or c.get("pts") or [c.get("p0"), c.get("p1")]
            else:
                pts = c
            pts = [tuple(map(float, p[:2])) for p in pts if p is not None]
            if len(pts) >= 2:
                arr = np.array(pts)
                L = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(arr, axis=0).T))])
                out.append(dict(p=arr, L=L))
        return out

    def _armar_carrera(self, rc, items, cfg, evs, t0):
        """Prepara la carrera: quién corre en qué carril y la distancia recorrida en cada instante (integrando la
        velocidad de cada frase, en unidades del mundo por segundo, con arranques suaves). La escena recorre el
        tramo (desde, hasta) del carril (fracciones del largo): la distancia se reescala para terminar justo ahí."""
        car = self._carriles()
        if not car:
            msg = f"AVISO mundo: escena {self.label}: race3d sin «carriles» en las vistas de {self.theme}"
            self.avisos.append(msg)
            print(msg, flush=True)
            return
        fijos = {p["who"] for p in cfg.get("pos", [])}
        quien = rc.get("corredores") or [w for w in items if w not in fijos]
        asig = dict(rc.get("carril", {}))
        libres = [i for i in range(len(car)) if i not in asig.values()]
        for w in quien:
            if w not in asig:
                asig[w] = libres.pop(0) if libres else len(asig) % len(car)
        ev_t = [e["t"] for e in evs]
        t1 = (evs[-1]["t"] + evs[-1].get("dur", 1.0) + 1.0) if evs else t0 + 4.0
        dt = 1 / 60.0
        ts = np.arange(t0, t1 + dt, dt)
        vl = rc.get("v", [4.0])
        v, vs = rc.get("v0", 0.0), []
        for t in ts:
            if "stop_at" in rc:
                v = rc.get("v0", 4.0) * max(0.0, 1 - (t - t0) / rc["stop_at"])
            else:
                li = sum(1 for x in ev_t if x <= t) - 1
                tgt = rc.get("v0", 0.0) if li < 0 else vl[min(li, len(vl) - 1)]
                if "arranque" in rc:  # quietos en la largada hasta ese segundo de la escena (el «¡ya!»)
                    tgt = 0.0 if t - t0 < rc["arranque"] else vl[min(max(li, 0), len(vl) - 1)]
                v += (tgt - v) * min(1.0, dt / 0.35)
            vs.append(v)
        vs = np.array(vs)
        s = np.concatenate([[0.0], np.cumsum(vs[:-1] * dt)])
        L = min(c["L"][-1] for c in car)
        a, b = rc.get("tramo", (0.0, 1.0))
        if s[-1] > 1e-6:
            k = (b - a) * L / s[-1]
            s, vs = a * L + s * k, vs * k
        else:
            s = s + a * L
        self.carrera = dict(quien=quien, carril=asig, car=car, ts=ts, s=s, v=vs, vmax=max(1e-3, float(vs.max())),
                            lead=rc.get("lead", {}), ev_t=ev_t, t0=t0, cfg=rc)

    def _idx_carrera(self, tt):
        c = self.carrera
        return int(min(len(c["ts"]) - 1, max(0, round((tt - c["t0"]) * 60))))

    def _vel_carrera(self, tt):
        return float(self.carrera["v"][self._idx_carrera(tt)])

    def _lead(self, who, tt):
        """Corrimiento (unidades del mundo) del corredor según la frase: se adelanta o se queda atrás (suave)."""
        c = self.carrera
        vals = c["lead"].get(who)
        if not vals:
            return 0.0
        mine = [t for t in c["ev_t"] if t <= tt]
        li, since = len(mine) - 1, (tt - mine[-1]) if mine else 9.0
        cur = vals[min(max(li, 0), len(vals) - 1)]
        prev = vals[min(max(li - 1, 0), len(vals) - 1)]
        k = 1 - (1 - min(1.0, since / 0.8)) ** 3
        return prev + (cur - prev) * k

    def _en_carril(self, who, s):
        c = self.carrera
        car = c["car"][c["carril"][who] % len(c["car"])]
        s = max(0.0, min(float(car["L"][-1]), s))
        j = min(len(car["L"]) - 2, int(np.searchsorted(car["L"], s, side="right") - 1))
        seg = max(1e-9, car["L"][j + 1] - car["L"][j])
        q = car["p"][j] + (car["p"][j + 1] - car["p"][j]) * (s - car["L"][j]) / seg
        return float(q[0]), float(q[1])

    def _pos_carrera(self, who, tt):
        c = self.carrera
        i = self._idx_carrera(tt)
        s = float(c["s"][i]) + self._lead(who, tt)
        car = c["car"][c["carril"][who] % len(c["car"])]
        x, y = self._en_carril(who, s)
        j = min(len(car["L"]) - 2, int(np.searchsorted(car["L"], max(0.0, s), side="right") - 1))
        dv = car["p"][j + 1] - car["p"][j]
        dv = dv / max(1e-9, float(np.hypot(*dv)))
        spd = min(1.0, float(c["v"][i]) / c["vmax"])
        return x, y, spd, (float(dv[0]), float(dv[1])), s

    def _cams_carrera(self, evs, t0):
        """Cámaras automáticas de la carrera, frase por frase según por dónde van: largada al principio del carril,
        llegada al final, y en el medio se alterna la lateral cercana con la general y los costados."""
        c = self.carrera
        L = min(k["L"][-1] for k in c["car"])
        medio = [v for v in ("seguimiento", "lateral_cerca", "seguimiento", "izq", "general", "der")
                 if v in self.vistas]
        out, prev, n = [], None, 0
        for k, e in enumerate(evs):
            s = float(c["s"][self._idx_carrera(e["t"] + 0.5 * e.get("dur", 1.0))]) / max(1e-6, L)
            if s < 0.2 and "largada" in self.vistas:
                vn = "largada"
            elif s > 0.8 and "llegada" in self.vistas:
                vn = "llegada"
            else:
                vn = medio[n % len(medio)] if medio else "general"
                n += 1
            if vn != prev:
                out.append(dict(mode="cam", vista=vn, frm=k, trans="corte"))
                prev = vn
        return out

    def _track_raw(self, who, tt):
        """(x, y, velocidad 0..1, dirección (dx, dy) en el mundo, distancia recorrida). Quieto, la dirección es la
        de la última caminata (para que siga mirando hacia donde fue); (0, 0) si nunca caminó."""
        if self.carrera and who in self.carrera["quien"]:
            return self._pos_carrera(who, tt)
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
                if s.get("juego"):
                    last = (0.0, 0.0)
                continue
            if s.get("juego"):
                x, y = self.plaza.pose(s["juego"], tt)[:2]
                return float(x), float(y), 0.0, (0.0, 0.0), walked
            k = (tt - s["t0"]) / (s["t1"] - s["t0"])
            # arranca y frena suave (pero camina casi todo el tiempo a velocidad pareja)
            e = _ease(k)
            dist = e * L[-1]
            if s.get("salto"):  # camina hasta el borde y el último tramo va en el aire
                tw, hop = s["salto"]
                if tt - s["t0"] < tw:
                    k = (tt - s["t0"]) / tw
                    dist = _ease(k) * L[-2]
                else:
                    f = min(1.0, (tt - s["t0"] - tw) / hop)
                    dist = L[-2] + (L[-1] - L[-2]) * f
                    k = 0.5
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
            if W / H < v.Wv / v.Hv - 1e-3 and not v.tira:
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


def oclusion(alpha, D, x, y, depth, eps=None):
    """Multiplica el alfa (array uint8/float h×w de un recorte pegado en x, y) por la visibilidad: se tapa donde el
    escenario está más cerca de la cámara que el personaje (profundidad por píxel D)."""
    h, w = alpha.shape
    H, W = D.shape
    X0, Y0, X1, Y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if X1 <= X0 or Y1 <= Y0:
        return alpha
    d = D[Y0:Y1, X0:X1]
    m = np.clip((d - (depth - (EPS_OCL if eps is None else eps))) / SUAVE_OCL, 0.0, 1.0)
    out = alpha.astype(np.float32).copy()
    out[Y0 - y:Y1 - y, X0 - x:X1 - x] *= m
    return out
