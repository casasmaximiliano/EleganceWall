"""Juegos de la plaza (26/12): medidas de cada juego y dónde está (y cómo) el personaje que juega, en 3D de verdad.

Las usan 3d/plaza.py (el escenario: postes, tobogán, base del subibaja) y el motor (mundo.py mueve al personaje; episode.py
dibuja lo que se mueve: las hamacas y la tabla, siempre presentes aunque nadie juegue).

En la puesta en escena (tema «plaza»):
    JUEGO("tobogan", "TOTO", 2)               camina a la escalera, trepa, se sienta arriba, se desliza y se para al final
    JUEGO("tobogan", "TOTO", 2, para=5)       igual, pero se queda sentado arriba (dudando) y se tira en la frase 5
    JUEGO("tobogan", "TOTO", 0, ya=True, queda=True)  ya está sentado arriba al empezar la escena y ahí se queda
    JUEGO("tobogan", "TOTO", 2, para=5, vuelve=True)  en la frase 5 se arrepiente y baja por la escalera
    JUEGO("tobogan", "TOTO", 1, sube=8)       trepa despacio (8 segundos)     trepa=True: ya está al pie de la escalera
    JUEGO("columpio_izq", "PIPO", 1, hasta=6) se sube, se hamaca hasta que termina la frase 6 y se baja
    JUEGO("subibaja_izq", "TOTO", 1, hasta=6) lo mismo; si hay dos, sube y baja; si está solo, su lado queda abajo
En el bosque: JUEGO("casa_arbol", "TOTO", 1, hasta=6, lugar="escalera" (sin baranda adelante: para hablar) | "balcon") sube por la escalera, camina por la plataforma,
queda arriba (habla, señala) y baja al terminar la frase 6.
Opción fuerza=0..1 (hamaca). Lugares: columpio_izq, columpio_der, subibaja_izq, subibaja_der, tobogan, arenero."""
import math

# --- tobogán: baja en diagonal hacia la cámara
TOB_ARRIBA, TOB_DIR, TOB_Z = (-6.0, 6.6), (0.56, -0.83), 2.0   # borde de la plataforma, hacia dónde baja, alto
TOB_LARGO, TOB_FIN, TOB_ANCHO = 3.3, 0.75, 0.78               # tramo inclinado, tramo final chato, medio ancho
TOB_PLAT = 1.35                                               # largo de la plataforma (detrás del borde)
TOB_BAJO = 0.32
# --- hamacas: viga a lo largo de x; se hamacan hacia la cámara
HAM_Y, HAM_Z, HAM_L, HAM_X = 5.6, 3.05, 2.45, (-0.25, 2.05)
HAM_T, HAM_A = 2.7, 30.0
# --- subibaja: la tabla va a lo largo de x
SUB_C, SUB_Z, SUB_L, SUB_A, SUB_T = (6.3, 3.0), 0.72, 1.75, 14.0, 2.4
ARENERO = (-5.0, -0.2, 1.75)

DESPLIEGUE = {"plaza", "noche_plaza", "bosque", "noche_bosque"}
# --- casa del árbol (3d/bosque.py, CASA): escalera en ESC_X, plataforma a ARB_Z
ESC_X, ESC_Y, ARB_Z, ARB_Y = -2.95, 4.85, 2.05, 6.65
ARB_LUGAR = {"escalera": (-2.95, 6.75), "balcon": (-5.0, 6.55), "derecha": (-2.75, 7.6)}
ARB_VEL = 1.7


def JUEGO(nombre, who, frm, hasta=None, para=None, fuerza=1.0, **kw):
    return dict(mode="juego", nombre=nombre, who=who, frm=frm, hasta=frm if hasta is None else hasta, para=para, fuerza=fuerza, **kw)


def _s(k):
    k = max(0.0, min(1.0, k))
    return k * k * (3 - 2 * k)


def tob_perfil(d):
    """Alto de la canaleta a la distancia d del borde de arriba (0 … TOB_LARGO + TOB_FIN): baja curva, sin quiebres."""
    if d <= 0:
        return TOB_Z
    return TOB_BAJO + (TOB_Z - TOB_BAJO) * (1 - _s(0.06 + 0.94 * min(1.0, d / TOB_LARGO))) / (1 - _s(0.06))


def tob_pt(d, lado=0.0):
    ux, uy = TOB_DIR
    return TOB_ARRIBA[0] + ux * d - uy * lado, TOB_ARRIBA[1] + uy * d + ux * lado


def acceso(nombre):
    """(dónde se para para subir, dónde queda al bajar)."""
    if nombre == "casa_arbol":
        return (ESC_X, ESC_Y), (ESC_X, ESC_Y)
    if nombre == "tobogan":
        return tob_pt(-TOB_PLAT - 1.15), tob_pt(TOB_LARGO + TOB_FIN + 0.55)
    if nombre.startswith("columpio"):
        x = HAM_X[0 if nombre.endswith("izq") else 1]
        return (x, HAM_Y - 1.25), (x, HAM_Y - 1.35)
    x = SUB_C[0] + (-1 if nombre.endswith("izq") else 1) * SUB_L
    return (x, SUB_C[1] - 1.05), (x, SUB_C[1] - 1.05)


SUBE, ASOMA, BAJA = 2.6, 0.9, 1.7  # tobogán: trepar, sentarse arriba, deslizarse
HOP = 0.45


def dura(nombre, t0, tfin, tpara=None, vuelve=False, sube=SUBE):
    if nombre == "casa_arbol":
        return max(t0 + SUBE + 2.6, tfin) + SUBE + 1.7
    if nombre == "tobogan":
        tira = max(t0 + sube + ASOMA, tpara or 0.0)
        return tira + (ASOMA + SUBE if vuelve else BAJA + 0.5)
    return max(t0 + 2.5, tfin) + HOP


def ang_hamaca(t, desde, hasta, fuerza=1.0):
    """Grados de la hamaca: arranca de a poco, se frena al final; vacía, apenas se mece con el viento."""
    viento = 1.6 * math.sin(2 * math.pi * t / 3.4)
    if desde is None or t < desde:
        return viento
    cola = math.exp(-max(0.0, t - hasta) / 0.9)
    r = _s((t - desde) / 2.2) * (1.0 if t <= hasta else cola)
    # el último medio segundo se frena para bajarse
    fr = 1.0 - 0.75 * _s((t - (hasta - 1.1)) / 1.1)
    return viento * (1 - r) + HAM_A * fuerza * r * fr * math.sin(2 * math.pi * (t - desde) / HAM_T)


def ham_pt(x, a):
    a = math.radians(a)
    return x, HAM_Y - HAM_L * math.sin(a), HAM_Z - HAM_L * math.cos(a)


def ang_subibaja(t, izq, der):
    """Inclinación de la tabla (grados, + = sube la derecha). izq y der: (desde, hasta) de quien está sentado, o None."""
    def pesa(v):
        return 0.0 if v is None else _s((t - v[0]) / 0.5) * (1 - _s((t - v[1]) / 0.6))
    a, b = pesa(izq), pesa(der)
    dos = a * b
    t0 = max((v[0] for v in (izq, der) if v), default=0.0)
    return SUB_A * ((1 - dos) * (a - b + (0.0 if a + b > 0.02 else 1.0) * 0.0 + (1 - a) * (1 - b)) + dos * math.cos(2 * math.pi * (t - t0) / SUB_T))


def _trepa_d(q):
    """Cuánto avanza al trepar el tobogán: pegado por fuera a la escalera y recién arriba pasa a la plataforma (1/1/2027: antes avanzaba
    parejo y a mitad de camino la tabla le cruzaba la cara)."""
    return -TOB_PLAT - 1.15 + 0.38 * q + 1.12 * _s((q - 0.84) / 0.16)


class Plaza:
    """Los juegos de una escena: quién está en cada uno y en qué momento (lo arma mundo.py con las caminatas)."""

    def __init__(self):
        self.turnos = []  # dict(nombre, who, t0, t1, fin, tira, fuerza)

    def turno(self, nombre, t):
        v = [s for s in self.turnos if s["nombre"] == nombre and s["t0"] - 0.01 <= t]
        return v[-1] if v else None

    def hamaca(self, nombre, t):
        s = self.turno(nombre, t)
        return ang_hamaca(t, s["t0"] + HOP, s["fin"], s["fuerza"]) if s else ang_hamaca(t, None, None)

    def tabla(self, t):
        v = [self.turno("subibaja_" + k, t) for k in ("izq", "der")]
        return ang_subibaja(t, *[(s["t0"] + 0.3, s["fin"]) if s else None for s in v])

    def pose(self, s, t):
        """(x, y, z, giro en pantalla, sentado 0..1, fase) de quien juega en el turno s."""
        n, (ax, ay), (bx, by) = s["nombre"], *acceso(s["nombre"])
        if n == "casa_arbol":
            lx, ly = ARB_LUGAR.get(s.get("lugar") or "escalera", ARB_LUGAR["escalera"])
            ca = math.hypot(lx - ESC_X, ly - ARB_Y) / ARB_VEL + 0.05
            baja0 = s["t1"] - SUBE
            if t < s["t0"] + SUBE or t >= baja0:  # escalera, peldaño por peldaño
                k = (t - s["t0"]) / SUBE if t < baja0 else 1 - (t - baja0) / SUBE
                n_ = 6
                k = max(0.0, min(1.0, k))
                q = min(1.0, (math.floor(k * n_) + _s((k * n_ % 1.0) * 1.35)) / n_)
                y = ESC_Y + 0.45 * _s(q) + (ARB_Y - ESC_Y - 0.45) * _s((q - 0.8) / 0.2)
                return (ESC_X, y, ARB_Z * q, 3.0 * math.sin(math.pi * k * n_), 0.0, "trepa")
            k = _s((t - s["t0"] - SUBE) / ca) * _s((baja0 - t) / ca)
            return (ESC_X + (lx - ESC_X) * k, ARB_Y + (ly - ARB_Y) * k, ARB_Z, 0.0, 0.0, "parado")
        if n == "tobogan":
            sub = s.get("sube") or SUBE
            u = t - s["t0"]
            if u < sub:  # trepa la escalera (peldaño por peldaño) y pasa a la plataforma
                k = u / sub
                n_ = 6
                q = (math.floor(k * n_) + _s((k * n_ % 1.0) * 1.35)) / n_ if k < 1 else 1.0
                d = _trepa_d(q)
                return (*tob_pt(d), TOB_Z * q, 3.5 * math.sin(math.pi * k * n_), 0.0, "trepa")
            u -= sub
            tira = s["tira"] - s["t0"] - sub
            if u < tira:
                k = _s(u / min(ASOMA, tira))
                return (*tob_pt(-0.8 + 0.72 * k), TOB_Z, 0.0, k, "arriba")
            u = t - s["tira"]
            if s.get("vuelve"):  # se levanta, retrocede y baja por la escalera mirando los peldaños
                if u < ASOMA:
                    k = 1 - _s(u / ASOMA)
                    return (*tob_pt(-0.8 + 0.72 * k), TOB_Z, 0.0, k, "arriba")
                k = max(0.0, 1 - (u - ASOMA) / SUBE)
                q = (math.floor(k * 6) + _s((k * 6 % 1.0) * 1.35)) / 6 if k < 1 else 1.0
                return (*tob_pt(_trepa_d(q)), TOB_Z * q, 3.5 * math.sin(math.pi * k * 6), 0.0, "trepa")
            if u < BAJA:
                k = u / BAJA
                q = k * k * (1.9 - 0.9 * k)  # acelera y llega frenando
                d = -0.08 + (TOB_LARGO + TOB_FIN - 0.25 + 0.08) * q
                return (*tob_pt(d), tob_perfil(d), 0.0, 1.0, "baja")
            k = _s((u - BAJA) / 0.5)
            p, q = tob_pt(TOB_LARGO + TOB_FIN - 0.25), (bx, by)
            return (p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k, TOB_BAJO * (1 - k) + 0.25 * 4 * k * (1 - k), 0.0, 1 - k, "sale")
        if n.startswith("columpio"):
            x, y, z = ham_pt(HAM_X[0 if n.endswith("izq") else 1], self.hamaca(n, t))
            rot = 0.0
        else:
            sg = -1 if n.endswith("izq") else 1
            a = self.tabla(t)
            r = math.radians(a)
            x, y, z = SUB_C[0] + sg * SUB_L * math.cos(r), SUB_C[1], SUB_Z + sg * SUB_L * math.sin(r) + 0.1
            rot = 0.7 * a
        k = _s((t - s["t0"]) / HOP)
        if t > s["fin"]:
            k = 1 - _s((t - s["fin"]) / HOP)
            ax, ay = bx, by
        arco = 0.3 * 4 * k * (1 - k)
        return (ax + (x - ax) * k, ay + (y - ay) * k, z * k + arco, rot * k, k, "juega")
