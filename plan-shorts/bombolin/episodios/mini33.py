"""Miniatura de la canción de la curita (2/1), tres versiones: MINI33=a|b|c mini_escena.py mini33 CACHE SALIDA.jpg 3 1.6
a: Bombolín asustado con una curita enorme en la panza y Rorro al lado. b: Rorro con un pie lastimado y Bombolín que le trae
una curita gigante. c: la curita gigante en el caparazón de Abu y Bombolín que la mira."""
import os

from cancion_curita import CUR, GIGA, RR
from eps_26_nuevo import CAM, CARA, G, GIRO, MU, _cast
from eps_26_nuevo import L

V = os.environ.get("MINI33", "a")
TEMA = {"a": "plaza", "b": "valle_dinos", "c": "playa"}[V]
ELENCO = {"a": "PIPO G:Rorro", "b": "G:Rorro PIPO", "c": "ABU PIPO"}[V]
MINI = ("meadow", ["🩹"], ELENCO, [L("PIPO", "¡Ay, ay, ay!")])
BASE = [MU, dict(mode="theme", name=TEMA)]
MINI_STAGE = {
    "a": [*BASE, CAM("general", 0, fija=True, abierto=True, punto=(0.35, -2.0, 0.93), zoom=2.65), *_cast(("PIPO", (-0.35, -2.0)), (RR, (1.15, -2.3))),
          CUR("gigante", "PIPO", (0.0, 0.70), 0.78, 10), CARA("PIPO", "triste", 0), CARA(RR, "sorpresa", 0)],
    "b": [*BASE, CAM("general", 0, fija=True, abierto=True, punto=(0.2, -2.0, 0.85), zoom=2.9), *_cast((RR, (1.1, -2.3)), ("PIPO", (-0.9, -2.0))),
          CUR("roja", RR, (0.20, 0.93), 0.34, 0), CARA(RR, "triste", 0), CARA("PIPO", "sorpresa", 0), G("curita37_gigante", (0.1, -2.6), 0.55, 0, solido=False)],
    "c": [*BASE, CAM("general", 0, fija=True, abierto=True, punto=(-0.1, -2.0, 0.8), zoom=2.5), *_cast(("ABU", (-0.9, -2.0)), ("PIPO", (1.4, -2.0))),
          GIGA, CARA("PIPO", "miedo", 0), CARA("ABU", "sorpresa", 0)],
}[V]
