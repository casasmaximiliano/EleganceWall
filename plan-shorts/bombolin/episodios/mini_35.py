"""Miniatura del martes 5/1 (el camello no quiere caminar): MINI35=a|b|c mini_escena.py mini_35 CACHE SALIDA.jpg MINUTOS
a: Bombolín tira de la soga y Camilo, echado, no se mueve. b: los Reyes lo llevan en brazos. c: Bombolín lo empuja en la plaza."""
import os

from eps_35_nuevo import A, CA, CARA, COR, ECHA, GA, L, ME, ON, VUELA, _cast
from eps_26_nuevo import CAM, MU

V = os.environ.get("MINI35", "a")
MINI = ("meadow", ["🐫"], {"a": f"PIPO {CA}", "b": f"{ME} {GA} {CA}", "c": f"PIPO {CA}"}[V], [L("PIPO", "¡Oooh!")])
BASE = [MU, dict(mode="theme", name="plaza" if V == "c" else "valle_dinos"), COR(0), ECHA(0, 0)]
C = lambda x, y, z, zo: CAM("general", 0, fija=True, abierto=True, punto=(x, y, z), zoom=zo)  # noqa: E731
MINI_STAGE = {
    "a": [*BASE, C(0.05, -1.6, 1.0, 2.0), *_cast(("PIPO", (-1.45, -1.7)), (CA, (1.25, -1.5))), CARA("PIPO", "enojo", 0), A("PIPO", "jalar", 0),
          ON("soga39_larga", "PIPO", 0, 0, at=(0.34, 0.60), une=(CA, (-0.12, 0.60)), mano=False, detras=False, fijo=True), CARA(CA, "risa", 0)],
    "b": [*BASE, C(0.0, -0.6, 1.7, 1.75), *_cast((GA, (-0.75, -0.6)), (ME, (0.75, -0.6)), (CA, (0.0, -0.5))),
          VUELA(CA, (0.0, -0.5), 0, 1.16, junto="alza", ya=True), A(GA, "brazos_arriba", 0), A(ME, "brazos_arriba", 0),
          CARA(GA, "sorpresa", 0), CARA(ME, "enojo", 0), CARA(CA, "risa", 0)],
    "c": [*BASE, C(0.6, -1.6, 1.15, 1.9), *_cast(("PIPO", (2.0, -1.7)), (CA, (-0.4, -1.5))), CARA("PIPO", "enojo", 0), A("PIPO", "empujar", 0), CARA(CA, "risa", 0)],
}[V]
