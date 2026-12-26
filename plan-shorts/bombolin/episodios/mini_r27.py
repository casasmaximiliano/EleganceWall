"""Miniatura de la recopilación del 27/12: en el cuarto oscuro, Toto y Bombolín con miedo junto al farol con una sola estrellita."""
from eps_26_nuevo import A, CAM, CARA, L, G, MU, _cast

MINI = ("room", ["🏮"], "TOTO PIPO", [L("ALL", "Mmm…")])
MINI_STAGE = [MU, dict(mode="theme", name="cuarto_noche"), CAM("general", 0, fija=True, abierto=True),
              *_cast(("TOTO", (-1.5, -3.6)), ("PIPO", (1.45, -3.6))), CARA("TOTO", "miedo", 0), CARA("PIPO", "sorpresa", 0),
              A("PIPO", "senalar", 0, hacia="farol30_1"),
              G("farol30_1", (0.02, -3.8), 1.72, 0, mostrar=False, brillo=(255, 206, 110, 230))]
ZOOM = (0.16, 0.30, 0.86, 1.0)
