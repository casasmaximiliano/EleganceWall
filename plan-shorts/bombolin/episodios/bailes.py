"""Un baile propio para cada personaje (26/12). Todo sale del pulso de la canción: b = pulsos desde el principio.
Cada uno tiene dos pasos que se turnan cada 8 pulsos (con fundido, sin saltos). El corrimiento lateral va para el mismo
lado en todos, así nadie choca con el de al lado. BOMBOLIN_BAILES=0 vuelve al saltito de antes.
paso(quién, b) -> dx (en altos del cuerpo), dy (salto, en altos), tilt (grados), sq (estirar), ra, rb (brazos), head"""
import math
import os

ACTIVO = os.environ.get("BOMBOLIN_BAILES", "1") == "1"
_s = lambda x: math.sin(math.pi * x)  # noqa: E731
_a = lambda x: abs(math.sin(math.pi * x))  # noqa: E731


def _pipo(b):  # 1) pasito al costado con palmas  2) brazos arriba que saludan, saltando
    return ((0.07 * _s(b / 2), 0.035 * _a(b), 5 * _s(b / 2), 0.03 * math.cos(math.tau * b), 38 + 30 * _a(b), 38 + 30 * _a(b), 6 * _s(b / 2)),
            (0.0, 0.085 * _a(b), 3 * _s(b), 0.05 * math.cos(math.tau * b), 112 + 20 * _s(b), 112 - 20 * _s(b), 5 * _s(b)))


def _toto(b):  # 1) se hamaca como una pelota  2) rebota y se aplasta
    return ((0.10 * _s(b / 2), 0.0, 17 * _s(b / 2), 0.02 * math.cos(math.tau * b), 0, 0, 0),
            (0.0, 0.13 * _a(b), 4 * _s(b / 2), 0.10 * math.cos(math.tau * b), 0, 0, 0))


def _lula(b):  # 1) flota de lado a lado  2) se infla y se achica con el pulso
    return ((0.12 * _s(b / 4), 0.05 * _s(b / 2) + 0.05, 8 * _s(b / 4), 0.02 * _s(b), 0, 0, 0),
            (0.05 * _s(b / 4), 0.06 * _a(b / 2), 4 * _s(b / 2), 0.07 * math.cos(math.pi * b), 0, 0, 0))


def _zumbi(b):  # 1) dibuja un ocho en el aire  2) sube y baja rapidito
    return ((0.24 * _s(b / 4), 0.14 * _s(b / 2) + 0.14, 14 * math.cos(math.pi * b / 4), 0.0, 0, 0, 0),
            (0.05 * _s(b / 2), 0.16 * _a(b), 10 * _s(b), 0.04 * math.cos(math.tau * b), 0, 0, 0))


def _abu(b):  # 1) tranquila, a la mitad del ritmo, con la cabeza  2) dobla las rodillas y se hamaca
    return ((0.03 * _s(b / 4), 0.0, 2.5 * _s(b / 4), 0.025 * math.cos(math.pi * b), 0, 0, 9 * _s(b / 2)),
            (0.04 * _s(b / 2), 0.02 * _a(b / 2), 4 * _s(b / 2), 0.045 * math.cos(math.pi * b), 0, 0, 5 * _s(b)))


PASOS = dict(PIPO=_pipo, TOTO=_toto, LULA=_lula, ZUMBI=_zumbi, ABU=_abu)


def paso(quien, b):
    f = PASOS.get(quien)
    if f is None or not ACTIVO:
        return None
    u, v = f(b)
    n, r = int(b // 8), (b % 8)  # los últimos 0,8 pulsos de cada tanda pasan de un paso al otro
    k = max(0.0, min(1.0, (r - 7.2) / 0.8))
    k = k * k * (3 - 2 * k)
    w = k if n % 2 == 0 else 1 - k
    x = [p + (q - p) * w for p, q in zip(u, v)]
    return dict(dx=x[0], dy=x[1], tilt=x[2], sq=1 + x[3], ra=x[4], rb=x[5], head=x[6])
