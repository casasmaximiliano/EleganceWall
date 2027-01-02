"""Miniatura del lunes 4/1 (los Reyes Magos perdieron un regalo): MINI34=a|b|c mini_escena.py mini_34 CACHE SALIDA.jpg MINUTOS
a: Melchor y Bombolín ante el regalo gigante. b: Camilo espía detrás del regalo y Gaspar se sorprende. c: de noche, Baltasar y Camilo.
d (noche) y e (día): Gaspar lo busca y Camilo lo lleva en la espalda."""
import os

from eps_34_nuevo import A, CARA, G, L, ON, _cast
from eps_26_nuevo import CAM, MU

V = os.environ.get("MINI34", "a")
ME, GA, BA, CA = "G:Melchor", "G:Gaspar", "G:Baltasar", "G:Camilo"
MINI = ("meadow", ["🎁"], {"a": f"PIPO {ME}", "b": f"{GA} {CA}", "c": f"{BA} {CA} PIPO", "d": f"{GA} {CA}", "e": f"{GA} {CA}"}[V], [L("PIPO", "¡Oooh!")])
REG_ = lambda x, a: G("regalo39", (x, -2.5), a, 0, None, mostrar=False, solido=False)  # noqa: E731
BASE = [MU, dict(mode="theme", name="noche_desierto" if V in "cd" else "desierto")]
C = lambda x, y, z, zo: CAM("general", 0, fija=True, abierto=True, punto=(x, y, z), zoom=zo)  # noqa: E731
MINI_STAGE = {
    "a": [*BASE, C(0.0, -2.0, 1.15, 2.0), *_cast((ME, (-1.75, -1.9)), ("PIPO", (1.75, -1.9))), REG_(0.0, 1.25),
          CARA(ME, "sorpresa", 0), A(ME, "brazos_arriba", 0), CARA("PIPO", "sorpresa", 0), A("PIPO", "senalar", 0, hacia="regalo39")],
    "b": [*BASE, C(0.2, -2.0, 1.15, 1.95), *_cast((GA, (-1.6, -2.0)), (CA, (1.5, -1.6))), REG_(0.0, 0.95),
          CARA(GA, "sorpresa", 0), A(GA, "senalar", 0, hacia="regalo39"), CARA(CA, "risa", 0)],
    "c": [*BASE, C(0.1, -2.0, 1.15, 1.95), *_cast((BA, (-1.6, -2.0)), (CA, (1.6, -1.6))), REG_(0.0, 0.95),
          CARA(BA, "sorpresa", 0), A(BA, "brazos_arriba", 0), CARA(CA, "sorpresa", 0)],
}
MINI_STAGE["d"] = MINI_STAGE["e"] = [*BASE, C(0.05, -1.8, 1.12, 2.1), *_cast((GA, (-1.5, -1.9)), (CA, (1.05, -1.7))),
                                     ON("regalo39", CA, 0, 0, at=(0.17, 0.20), w=0.50, mano=False, detras=False, fijo=True),
                                     CARA(GA, "sorpresa", 0), A(GA, "pensar", 0), CARA(CA, "risa", 0)]
MINI_STAGE = MINI_STAGE[V]
