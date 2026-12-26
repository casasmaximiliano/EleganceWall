"""Miniatura del día 29: Zumbi y Bombolín con la linterna descubren dos ojos en el tronco oscuro (mini_escena.py mini29 …)."""
from eps_26_nuevo import A, CAM, CARA, L, MU, ON, _cast, _vuela
from eps_29_nuevo import B, LUZ, OSC
OZ = 0.5
MINI = ("night", ["🔦"], "ZUMBI PIPO", [L("ZUMBI", "¡Zzzí! ¿Quién hace ruido?")])
MINI_STAGE = [MU, dict(mode="theme", name="noche_bosque"), CAM("boca", 0, fija=True, abierto=True), *_cast(("PIPO", B(3.75, -1.3)), ("ZUMBI", B(4.9, 1.45))),
              A("ZUMBI", "sentarse", 0), ON("flashlight", "PIPO", 0, w=0.34), CARA("ZUMBI", "miedo", 0), CARA("PIPO", "sorpresa", 0), OSC(LUZ(), dict(at=(0.5, 0.5), r=0.6), alpha=0.12), _vuela("ojos29", 0, [dict(obj=(-6.88, 1.80, OZ)), dict(obj=(-6.88, 1.80, OZ + 0.01))], 1, 0.066)]
ZOOM = (0.12, 0.16, 0.88, 0.92)
