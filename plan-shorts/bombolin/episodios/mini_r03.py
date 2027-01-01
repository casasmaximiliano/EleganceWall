"""Miniatura de la recopilación del domingo 3/1 (el cofre de los tres candados): MINIR03=a|b|c mini_escena.py mini_r03 CACHE SALIDA.jpg MINUTOS
a: Bombolín y Lula miran el cofre cerrado. b: Toto empuja el cofre y Bombolín se asusta. c: el cofre abierto con la corona, Bombolín y Lula."""
import os

from eps_26_nuevo import A, CAM, CARA, G, L, MU, _cast

V = os.environ.get("MINIR03", "a")
MINI = ("meadow", ["🧰"], {"a": "PIPO LULA:happy", "b": "TOTO PIPO", "c": "PIPO LULA:happy"}[V], [L("PIPO", "¡Oooh!")])
BASE = [MU, dict(mode="theme", name="plaza")]


def COF(n, x, alto):
    return G(f"cofre38_{n}", (x, -2.3), alto * (1.374 if n == 3 else 1), 0, None, mostrar=False, solido=False)


MINI_STAGE = {
    "a": [*BASE, CAM("general", 0, fija=True, abierto=True, punto=(-0.1, -2.0, 1.08), zoom=2.08), *_cast(("PIPO", (-1.15, -2.0)), ("LULA", (0.95, -1.9))),
          COF(0, 0.35, 1.05), CARA("PIPO", "sorpresa", 0), CARA("LULA", "miedo", 0), A("PIPO", "senalar", 0, hacia="cofre38_0")],
    "b": [*BASE, CAM("general", 0, fija=True, abierto=True, punto=(0.0, -2.0, 0.95), zoom=2.05), *_cast(("TOTO", (-1.05, -2.2)), ("PIPO", (1.55, -1.9))),
          COF(0, 0.15, 1.05), CARA("TOTO", "sorpresa", 0), CARA("PIPO", "miedo", 0), A("PIPO", "senalar", 0, hacia="cofre38_0")],
    "c": [*BASE, CAM("general", 0, fija=True, abierto=True, punto=(-0.1, -2.0, 1.12), zoom=2.1), *_cast(("PIPO", (-1.15, -2.0)), ("LULA", (1.45, -1.7))),
          COF(3, 0.25, 1.05), CARA("PIPO", "sorpresa", 0), A("PIPO", "senalar", 0, hacia="cofre38_3")],
}[V]
