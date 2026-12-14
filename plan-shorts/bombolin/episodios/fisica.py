"""Física de dibujo animado para los objetos del mundo 3D (fase 3 del plan de objetos, 14/12/2026).

Todo en coordenadas del mundo (metros del piso y altura), así sirve igual en todas las vistas y en los clips
verticales: gravedad, rebotes que pierden fuerza (con un aplastamiento al pegar), rodar girando sobre sí mismo,
roce hasta frenar y choques con las paredes (el borde del piso caminable) y con los muebles (los obstáculos de la
vista; un mueble con «alto» se puede pasar por arriba si el objeto va más alto).
"""
import math

G = 11.0  # gravedad un poquito más fuerte que la real: los saltos de dibujo animado se ven más ágiles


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


def _choca(p, h, r, obst):
    """El obstáculo con el que choca el objeto (centro en p, altura h de su base, radio r), o None."""
    for o in obst:
        if o.get("alto") is not None and h > o["alto"]:
            continue  # va por arriba del mueble
        if "c" in o:
            if math.hypot(p[0] - o["c"][0], p[1] - o["c"][1]) < o["r"] + r:
                return o
        else:
            x0, y0, x1, y1 = o["rect"]
            if x0 - r < p[0] < x1 + r and y0 - r < p[1] < y1 + r:
                return o
    return None


def trayectoria(x, y, h, vx, vy, vz, radio, poly=None, obst=(), e_piso=0.5, e_pared=0.55, roce=2.2,
                dt=1 / 240, tmax=6.0, paso=1 / 120):
    """Simula el objeto desde (x, y, h) con velocidad (vx, vy, vz) m/s. Devuelve (muestras, golpes):
    muestras = [(t, x, y, h, rodado)] cada `paso` s (rodado = metros que giró, para la vuelta del dibujo);
    golpes = [(t, tipo)] con tipo "piso" o "pared" (para el sonido y el aplastamiento)."""
    t, rod, out, golpes = 0.0, 0.0, [], []
    sig = 0.0
    while t < tmax:
        if t >= sig - 1e-9:
            out.append((round(t, 4), x, y, h, rod))
            sig += paso
        en_piso = h <= 1e-4 and abs(vz) < 1e-4
        if en_piso:
            sp = math.hypot(vx, vy)
            if sp < 0.04:
                break
            f = max(0.0, sp - roce * dt) / sp  # el roce frena de a poco
            vx, vy = vx * f, vy * f
        else:
            vz -= G * dt
        nx, ny, nh = x + vx * dt, y + vy * dt, max(0.0, h + vz * dt)
        if nh <= 0.0 and h > 0.0 or (nh <= 0.0 and vz < 0):
            if abs(vz) > 0.9:
                golpes.append((round(t, 4), "piso"))
                vz = -vz * e_piso
                vx, vy = vx * 0.85, vy * 0.85  # cada pique le saca un poco de envión
            else:
                vz = 0.0
            nh = 0.0
        ob = _choca((nx, ny), nh, radio, obst)
        if ob is not None or not _inside((nx, ny), poly):
            if ob is not None and "c" in ob:  # mueble redondo: rebota según la normal
                cx, cy = ob["c"]
                nx_, ny_ = x - cx, y - cy
                d = math.hypot(nx_, ny_) or 1.0
                nx_, ny_ = nx_ / d, ny_ / d
                dot = vx * nx_ + vy * ny_
                if dot < 0:
                    vx, vy = vx - (1 + e_pared) * dot * nx_, vy - (1 + e_pared) * dot * ny_
            else:  # pared o mueble cuadrado: invierte la componente que lo hace salir
                if ob is not None:
                    fuera_x = _choca((x + vx * dt, y), nh, radio, [ob]) is not None
                    fuera_y = _choca((x, y + vy * dt), nh, radio, [ob]) is not None
                else:
                    fuera_x = not _inside((x + vx * dt, y), poly)
                    fuera_y = not _inside((x, y + vy * dt), poly)
                if fuera_x or not fuera_y:
                    vx = -vx * e_pared
                if fuera_y:
                    vy = -vy * e_pared
            golpes.append((round(t, 4), "pared"))
            nx, ny = x, y
        rod += math.hypot(nx - x, ny - y)
        x, y, h = nx, ny, nh
        t += dt
    out.append((round(t, 4), x, y, 0.0, rod))
    return out, golpes


def en(muestras, t):
    """(x, y, h, rodado) en el instante t (interpolado)."""
    if t <= muestras[0][0]:
        return muestras[0][1:]
    for a, b in zip(muestras, muestras[1:]):
        if a[0] <= t <= b[0]:
            k = (t - a[0]) / max(1e-9, b[0] - a[0])
            return tuple(a[i] + (b[i] - a[i]) * k for i in range(1, 5))
    return muestras[-1][1:]


def lanzar(x, y, hx, hy, fuerza=4.5, alto=0.35, radio=0.2, poly=None, obst=()):
    """Patada (o tiro) desde (x, y) hacia (hx, hy): fuerza en m/s; alto = cuánto de la fuerza va hacia arriba."""
    dx, dy = hx - x, hy - y
    d = math.hypot(dx, dy) or 1.0
    return trayectoria(x, y, 0.0, fuerza * dx / d, fuerza * dy / d, fuerza * alto, radio, poly, obst)
