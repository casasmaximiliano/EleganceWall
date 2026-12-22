"""Cuerpos sólidos (22/12/2026, pedido del usuario: que nadie se meta en las paredes ni atraviese los objetos).

Cada personaje es un círculo en el piso con SU radio (Papá Noel ocupa más que Zumbi). Contra él chocan:
- las paredes: el borde del piso caminable (el cuerpo entero queda adentro, no solo el centro);
- los muebles y adornos del escenario («obstaculos» del JSON de la vista, también los que están contra la pared);
- los objetos de la historia apoyados en el piso (G(...), CAJA(...)): pesan igual que un mueble.
Los que vuelan pasan por encima de lo que es más bajo que su vuelo (Lula sobre los regalos, no a través del árbol).

`Solidos.fuera(p, r, vuelo)` devuelve el lugar libre más cercano; `camino(a, b, r, vuelo)` rodea todo.
Se usa en mundo.py (lugares, caminatas, separación entre personajes y correcciones en pantalla) y en
revisar_choques.py, que mide lo que de verdad se ve en el episodio.
"""
import heapq
import math

PISABLES = ("escalon", "entrada")
PARED = 0.25   # el borde caminable ya está a esta distancia de la pared: el resto lo pone el radio del cuerpo
TOCA = 0.05    # aire entre el cuerpo y el mueble


def _seg_dist(p, a, b):
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    L2 = dx * dx + dy * dy or 1e-12
    t = max(0.0, min(1.0, ((p[0] - ax) * dx + (p[1] - ay) * dy) / L2))
    qx, qy = ax + dx * t, ay + dy * t
    return math.hypot(p[0] - qx, p[1] - qy), (qx, qy)


def dentro(p, poly):
    x, y = p
    ins = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            ins = not ins
    return ins


def hueco(p, o):
    """Distancia de p al borde del obstáculo o (negativa adentro) y la dirección para salir."""
    x, y = p
    if "c" in o:
        dx, dy = x - o["c"][0], y - o["c"][1]
        d = math.hypot(dx, dy)
        return d - o["r"], ((dx / d, dy / d) if d > 1e-6 else (0.0, -1.0))
    x0, y0, x1, y1 = o["rect"]
    cx, cy = max(x0, min(x1, x)), max(y0, min(y1, y))
    d = math.hypot(x - cx, y - cy)
    if d > 1e-9:
        return d, ((x - cx) / d, (y - cy) / d)
    lados = [(x - x0, (-1.0, 0.0)), (x1 - x, (1.0, 0.0)), (y - y0, (0.0, -1.0)), (y1 - y, (0.0, 1.0))]
    m, n = min(lados)
    return -m, n


class Solidos:
    def __init__(self, cfg, poly, extra=()):
        self.poly = [tuple(p) for p in (poly or [])]
        self.obs = [dict(o) for o in (cfg.get("obstaculos") or [])
                    if not any(k in str(o.get("nombre", "")).lower() for k in PISABLES)]
        self.obs += [dict(o) for o in extra]

    def _activos(self, vuelo, menos=()):
        return [o for o in self.obs if not (vuelo > 0 and o.get("alto") is not None and o["alto"] <= vuelo + 0.05)
                and o.get("nombre") not in menos]

    def borde(self, p):
        """Distancia al borde del piso caminable (negativa afuera) y el punto del borde."""
        if not self.poly:
            return 1e9, p
        n = len(self.poly)
        d, q = min((_seg_dist(p, self.poly[i], self.poly[(i + 1) % n]) for i in range(n)), key=lambda e: e[0])
        return (d if dentro(p, self.poly) else -d), q

    def choque(self, p, r, vuelo=0.0, menos=()):
        """(cuánto se mete el cuerpo, en qué) o (0, None)."""
        peor, quien = 0.0, None
        d, _ = self.borde(p)
        m = max(0.0, r - PARED)
        if d < m:
            peor, quien = m - d, "la pared (o el borde del piso)"
        for o in self._activos(vuelo, menos):
            h, _ = hueco(p, o)
            if r - h > peor:
                peor, quien = r - h, o.get("nombre", "un mueble")
        return peor, quien

    def fuera(self, p, r, vuelo=0.0, menos=(), vueltas=14):
        """El lugar libre más cercano a p para un cuerpo de radio r (p mismo si ya está libre)."""
        p0 = p = (float(p[0]), float(p[1]))
        obs = self._activos(vuelo, menos)
        m = max(0.0, r - PARED)
        for _ in range(vueltas):
            movio = False
            d, q = self.borde(p)
            if self.poly and d < m - 1e-6:
                k = math.hypot(p[0] - q[0], p[1] - q[1])
                if k > 1e-6:
                    s = 1.0 if d >= 0 else -1.0
                    n = (s * (p[0] - q[0]) / k, s * (p[1] - q[1]) / k)
                    p = (q[0] + n[0] * (m + 0.01), q[1] + n[1] * (m + 0.01))
                    movio = True
            for o in obs:
                h, n = hueco(p, o)
                if h < r - 1e-6:
                    e = r - h + 0.005
                    p = (p[0] + n[0] * e, p[1] + n[1] * e)
                    movio = True
            if not movio:
                return p
        if self.choque(p, r, vuelo, menos)[0] < 0.03:
            return p
        for k in range(1, 40):  # rincón: se busca en círculos cada vez más grandes
            for a in range(0, 360, 20):
                c = (p0[0] + 0.12 * k * math.cos(math.radians(a)), p0[1] + 0.12 * k * math.sin(math.radians(a)))
                if self.choque(c, r, vuelo, menos)[0] < 0.01:
                    return c
        return p

    # ------------------------------------------------------------ caminos
    def _libre_seg(self, a, b, r, obs):
        """¿Se puede ir derecho de a a b? (cuentas exactas contra círculos y rectángulos; el borde, por muestreo)"""
        ax, ay, dx, dy = a[0], a[1], b[0] - a[0], b[1] - a[1]
        R = r * 0.98
        for o in obs:
            if "c" in o:
                if _seg_dist(o["c"], a, b)[0] < o["r"] + R:
                    return False
                continue
            x0, y0, x1, y1 = o["rect"]
            t0, t1, corta = 0.0, 1.0, True
            for p_, q_ in ((-dx, ax - (x0 - R)), (dx, (x1 + R) - ax), (-dy, ay - (y0 - R)), (dy, (y1 + R) - ay)):
                if abs(p_) < 1e-12:
                    if q_ <= 0:
                        corta = False
                        break
                    continue
                if p_ < 0:
                    t0 = max(t0, q_ / p_)
                else:
                    t1 = min(t1, q_ / p_)
                if t0 >= t1:
                    corta = False
                    break
            if corta:
                return False
        if self.poly:
            m = max(0.0, r - PARED) * 0.98
            n = max(2, int(math.hypot(dx, dy) / 0.2))
            for k in range(n + 1):
                if self.borde((ax + dx * k / n, ay + dy * k / n))[0] < m:
                    return False
        return True

    def camino(self, a, b, r, vuelo=0.0, menos=()):
        """Recorrido de a a b rodeando paredes, muebles y objetos (grafo de visibilidad). Si con el cuerpo entero no
        se pasa (un pasillo angosto), se intenta de costado (radio más chico); None si no hay por dónde."""
        obs = self._activos(vuelo, menos)
        for k_r in (1.0, 0.8, 0.6):
            rr = r * k_r
            a_, b_ = self.fuera(a, rr, vuelo, menos), self.fuera(b, rr, vuelo, menos)
            if self._libre_seg(a_, b_, rr, obs):
                return self._puntas(a, a_, b_, [a_, b_])
            R = rr * 1.06 + 0.02
            nodos = [a_, b_]
            for o in obs:
                if "c" in o:
                    q = o["r"] + R
                    f = q / math.cos(math.pi / 8)  # polígono por fuera del círculo: los tramos no lo cortan
                    nodos += [(o["c"][0] + f * math.cos(math.pi * i / 4), o["c"][1] + f * math.sin(math.pi * i / 4))
                              for i in range(8)]
                else:
                    x0, y0, x1, y1 = o["rect"]
                    nodos += [(x, y) for x in (x0 - R, x1 + R) for y in (y0 - R, y1 + R)]
            n = len(self.poly)
            for i in range(n):
                nodos.append(self.fuera(self.poly[i], rr * 1.05, vuelo, menos))
            nodos = nodos[:2] + [q for q in nodos[2:] if self.choque(q, rr, vuelo, menos)[0] < 0.01]
            falta = lambda j: math.hypot(nodos[j][0] - b_[0], nodos[j][1] - b_[1])  # noqa: E731
            dist, prev, pq, hechos = {0: 0.0}, {}, [(falta(0), 0)], set()
            while pq:
                _, i = heapq.heappop(pq)
                d = dist[i]
                if i in hechos:
                    continue
                hechos.add(i)
                if i == 1:
                    break
                for j in range(1, len(nodos)):
                    if j in hechos:
                        continue
                    nd = d + math.hypot(nodos[j][0] - nodos[i][0], nodos[j][1] - nodos[i][1])
                    if nd < dist.get(j, 1e18) and self._libre_seg(nodos[i], nodos[j], rr, obs):
                        dist[j], prev[j] = nd, i
                        heapq.heappush(pq, (nd + falta(j), j))
            if 1 in prev:
                ruta, k = [nodos[1]], 1
                while k != 0:
                    k = prev[k]
                    ruta.append(nodos[k])
                return self._puntas(a, a_, b_, ruta[::-1])
        return None

    @staticmethod
    def _puntas(a, a_, b_, ruta):
        """Arranca exactamente donde estaba parado (si estaba en un escondite, sale de ahí)."""
        if math.hypot(a[0] - a_[0], a[1] - a_[1]) > 1e-3:
            return [(float(a[0]), float(a[1]))] + ruta
        return ruta
